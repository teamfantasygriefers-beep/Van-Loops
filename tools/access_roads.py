"""Can a 2WD van get there? Flag nationwide campgrounds whose access road needs high clearance or 4x4.

Runs in GitHub Actions (.github/workflows/access-roads.yml), before tools/score_camps.py, which copies the code into r[19].
Per state (incremental: missing or older than 30 days; failures skipped; time budget), small Overpass requests (60
campgrounds each) return every road within 150 m of each campground (300 m from the centre of area-mapped ones), with geometry. Each campground then gets:
  "2WD"  a paved/graded road (or an ordinary public road) within ~150 m of the campground
  "HC"   only tracks/rough roads nearby, the easiest of them tracktype grade3-4, smoothness bad/very_bad, dirt/sand/rock
  "4x4"  only 4x4 roads nearby: 4wd_only=yes, tracktype grade5, smoothness horrible or worse
  (unknown campgrounds are left out)
Forum evidence then overrides or confirms: data/kb_bullets.json bullets tagged [2WD]/[HC]/[4x4]/[hard 4x4] (or using a
plain road phrase such as "high clearance" in the same sentence) that name the campground's distinctive name.
Outputs: data/access/<ST>.json  {osm_ref (or name): [code, source]}   source: "osm", "forum" or "osm+forum"
         data/access/roads/<ST>.json  road-only codes (so the forum pass reruns every time without refetching)
         data/access/index.json  {ST: {"at": date, "2WD": n, "HC": n, "4x4": n}}
Data © OpenStreetMap contributors, ODbL.
Test: python tools/access_roads.py --test"""
import json, math, os, re, sys, time, urllib.parse, urllib.request

sys.dont_write_bytecode = True                           # importing score_camps must not touch the tracked __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_camps import core, specific, REGION, EXTRA   # same name logic as the ranking

STATES = "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
EPS = ["https://overpass.private.coffee/api/interpreter", "https://overpass-api.de/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter", "https://overpass.kumi.systems/api/interpreter"]
UA = "Loops-road-trip-planner/1.0 (https://teamfantasygriefers-beep.github.io/Van-Loops/)"
DATA = "data"
OUT = f"{DATA}/access"
RANK = {"2WD": 0, "HC": 1, "4x4": 2}

# ---------- road classification ----------
MAJOR = {"motorway", "motorway_link", "trunk", "trunk_link", "primary", "primary_link", "secondary", "secondary_link",
         "tertiary", "tertiary_link", "residential", "living_street", "unclassified", "service", "road"}
PAVED = {"paved", "asphalt", "concrete", "concrete:plates", "concrete:lanes", "paving_stones", "sett", "chipseal", "metal", "bricks"}
GRADED = {"compacted", "fine_gravel", "gravel", "pebblestone", "unpaved"}
SOFT = {"dirt", "ground", "earth", "mud", "sand", "rock", "rocks", "grass", "stone", "clay"}
ROUGH = {"bad", "very_bad"}
OFFROAD = {"horrible", "very_horrible", "impassable"}

def road_code(t):
    """One way's tags -> '2WD' / 'HC' / '4x4' / None (unknown)."""
    hw, tt, sm, sf = t.get("highway", ""), t.get("tracktype", ""), t.get("smoothness", ""), t.get("surface", "")
    if t.get("4wd_only") == "yes" or tt == "grade5" or sm in OFFROAD: return "4x4"
    if tt in ("grade3", "grade4") or sm in ROUGH or t.get("4wd_only") == "recommended": return "HC"
    if sf in SOFT and hw in ("track", "unclassified", "service", "road"): return "HC"
    if sf in PAVED or tt in ("grade1", "grade2") or sm in ("excellent", "good", "intermediate"): return "2WD"
    if sf in GRADED: return "2WD"
    if hw in MAJOR: return "2WD"         # ordinary public/service road with no warning tags
    return None                           # untagged track

# ---------- geometry ----------
def seg_m(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    t = 0 if dx == dy == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)

def dist_m(lat, lon, geom):
    """Metres from a point to a way's polyline (local flat projection)."""
    kx = 111320 * math.cos(math.radians(lat)); ky = 110540
    pts = [((g["lon"] - lon) * kx, (g["lat"] - lat) * ky) for g in geom]
    if len(pts) == 1: return math.hypot(*pts[0])
    return min(seg_m(0, 0, *pts[i], *pts[i + 1]) for i in range(len(pts) - 1))

def classify(camps, ways):
    """camps: rows [name, lat, lon, ..., osm_ref(8)]; ways: Overpass way elements with tags+geometry.
    Returns {key: code} for campgrounds with a known code."""
    cells = {}
    for w in ways:                                         # grid index on ~1 km cells
        c = road_code(w.get("tags", {})); g = w.get("geometry") or []
        if not g: continue
        w["_c"] = c
        for cell in {(round(p["lat"] * 100), round(p["lon"] * 100)) for p in g}: cells.setdefault(cell, []).append(w)
    out = {}
    for r in camps:
        lat, lon, ref = r[1], r[2], str(r[8] or "")
        radius = 300 if ref[:1] in ("w", "r") else 150      # area campgrounds: distance is measured from their centre
        near = {id(w): w for dy in (-1, 0, 1) for dx in (-1, 0, 1) for w in cells.get((round(lat * 100) + dy, round(lon * 100) + dx), [])}
        codes = [w["_c"] for w in near.values() if dist_m(lat, lon, w["geometry"]) <= radius]
        known = [c for c in codes if c]
        if not known: continue
        out[key(r)] = min(known, key=RANK.get)               # one easy way in is enough
    return out

def key(r): return str(r[8]) if r[8] else r[0]

# ---------- forum evidence ----------
TAG = re.compile(r"^\s*\[(2WD|HC|4x4|hard 4x4)\]", re.I)
CUES = [("4x4", re.compile(r"\b(?:4x4|4wd|four[- ]wheel[- ]drive) (?:only|required|needed|mandatory)|\brequires? (?:a )?(?:4x4|4wd)|\bhard 4x4\b", re.I)),
        ("HC", re.compile(r"\bhigh[- ]clearance\b|\brough (?:dirt|gravel) road\b|\bwashboard(?:ed)? (?:and rutted|ruts)\b", re.I)),
        ("2WD", re.compile(r"\bpaved (?:all the way|road (?:in|to)|access)|\b(?:2wd|passenger cars?|any car|sedans?) (?:is |are )?(?:fine|ok|okay|can make it)|\bgraded (?:gravel|dirt) road\b", re.I))]
CAMPWORD = r"(?:'s)?\s+(?:campgrounds?|camp\b|cg\b|campsites?|rv park|state park|sp\b|state beach|recreation area|sra\b|county park)"

def forum_codes(st, rows, kb):
    """Tagged bullet ([HC] etc.): counts when the campground is its subject (named before the first ':' or dash).
    Untagged bullet: counts when a road phrase sits within ~80 characters of the campground's name."""
    regs = [REGION.get(st, "")] + EXTRA.get(st, [])
    pool = []
    for b in kb:
        if any(r and b[0].startswith(r) for r in regs):
            m = TAG.match(b[1]); text = b[1].lower()
            tag = ("4x4" if "4x4" in m.group(1).lower() else m.group(1).upper()) if m else None
            subj = re.split(r":|\s[–—-]\s", text[m.end():], maxsplit=1)[0] if m else ""
            pool.append((tag, subj, text))
    out = {}
    for r in rows:
        c = core(r[0])
        if not specific(c): continue
        alts = [re.escape(c) + CAMPWORD]                       # "<name> campground", "<name> camp", ...
        if re.search(r"camp|rv park|recreation area", r[0], re.I): alts.append(re.escape(r[0].lower()))   # or its full name, when that already says campground
        rx = re.compile(r"(?<![a-z])(?:" + "|".join(alts) + r")(?![a-z])")
        hits = []
        for tag, subj, text in pool:
            if tag:
                if rx.search(subj): hits.append(tag)
                continue
            for mm in rx.finditer(text):
                win = text[max(0, mm.start() - 80): mm.end() + 80]
                code = next((cd for cd, cx in CUES if cx.search(win)), None)
                if code: hits.append(code); break
        if hits: out[key(r)] = max(set(hits), key=lambda h: (hits.count(h), RANK[h]))   # most-cited; ties go to the harder road
    return out

def combine(roads, forum):
    res = {}
    for k in set(roads) | set(forum):
        o, f = roads.get(k), forum.get(k)
        res[k] = [f, "osm+forum" if o == f else "forum"] if f else [o, "osm"]
    return res

# ---------- Overpass ----------
HW = "track|unclassified|service|residential|living_street|road|tertiary|tertiary_link|secondary|secondary_link|primary|primary_link|trunk|trunk_link|motorway_link"
BATCH = 60
_ep = [0]                                                  # endpoint that answered last time goes first

def radius(r): return 300 if str(r[8] or "")[:1] in ("w", "r") else 150

def fetch_batch(rows, deadline):
    """Roads within each campground's radius, for up to BATCH campgrounds, in one small Overpass request."""
    q = "[out:json][timeout:180];(" + "".join(f'way(around:{radius(r)},{r[1]},{r[2]})["highway"~"^({HW})$"];' for r in rows) + ");out tags geom qt;"
    for i in range(6):
        ep = EPS[(_ep[0] + i) % len(EPS)]
        left = deadline - time.time()
        if left < 90: break                                # never run past the hard deadline (job would be killed, nothing committed)
        try:
            req = urllib.request.Request(ep, data=urllib.parse.urlencode({"data": q}).encode(), headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=min(240, left - 30)) as r: els = json.load(r)["elements"]
            _ep[0] = (_ep[0] + i) % len(EPS)
            for e in els:                                  # keep only the tags we use
                e["tags"] = {k: v for k, v in e.get("tags", {}).items() if k in ("highway", "tracktype", "smoothness", "surface", "4wd_only")}
            return [e for e in els if e.get("type") == "way"]
        except Exception as ex:
            print(f"    try {i + 1} on {ep.split('/')[2]}: {str(ex)[:80]}", flush=True)
            time.sleep(min(15 * (i + 1), max(0, deadline - time.time() - 90)))
    raise RuntimeError("Overpass failed")

def fetch(st, rows, deadline):
    """All roads near a state's campgrounds (OSM and Recreation.gov rows), batch by batch, nearby camps together."""
    rows = sorted(rows, key=lambda r: (round(r[1]), r[2]))
    ways, bad = {}, 0
    for i in range(0, len(rows), BATCH):
        try:
            for w in fetch_batch(rows[i:i + BATCH], deadline): ways[w["id"]] = w
        except Exception:
            bad += 1
            if bad > 2 or time.time() > deadline - 90: raise RuntimeError(f"Overpass failed for {st} ({bad} batches)")
            continue
        time.sleep(1)
    if bad: raise RuntimeError(f"{st}: {bad} batch(es) failed")   # retry the whole state next run rather than store gaps
    return list(ways.values())

def load(p, d): return json.load(open(p)) if os.path.exists(p) else d
def dump(o, p): json.dump(o, open(p, "w"), ensure_ascii=False, separators=(",", ":"), sort_keys=True)

def main():
    os.makedirs(f"{OUT}/roads", exist_ok=True)
    ip = f"{OUT}/index.json"; idx = load(ip, {})
    kb = load(f"{DATA}/kb_bullets.json", [])
    today = time.strftime("%Y-%m-%d"); stale = time.strftime("%Y-%m-%d", time.gmtime(time.time() - 30 * 86400))
    have = [st for st in STATES if os.path.exists(f"{DATA}/camps/{st}.json")]
    todo = [st for st in have if idx.get(st, {}).get("at", "") < stale]
    only = os.environ.get("ACCESS_STATES", "").split()
    if only: todo = [s for s in todo if s in only]
    print("roads to fetch:", " ".join(todo) or "nothing", flush=True)
    budget = time.time() + float(os.environ.get("ACCESS_BUDGET_MIN", "75")) * 60   # no new state after this
    hard = budget + 20 * 60                                                            # no request after this
    for st in todo:
        if time.time() > budget: print("time budget used; the rest next run"); break
        rows = json.load(open(f"{DATA}/camps/{st}.json"))
        try: ways = fetch(st, rows, hard)
        except Exception as ex: print("SKIP", st, ex, flush=True); continue
        roads = classify(rows, ways); dump(roads, f"{OUT}/roads/{st}.json")
        idx.setdefault(st, {})["at"] = today
        print(st, len(rows), "camps,", len(ways), "roads ->", {c: sum(v == c for v in roads.values()) for c in RANK}, flush=True)
        dump(idx, ip); time.sleep(4)
    for st in have:                                    # forum pass for every state, every run (no network)
        rows = json.load(open(f"{DATA}/camps/{st}.json"))
        res = combine(load(f"{OUT}/roads/{st}.json", {}), forum_codes(st, rows, kb))
        if not res and st not in idx: continue
        dump(res, f"{OUT}/{st}.json")
        idx.setdefault(st, {}).update({c: sum(v[0] == c for v in res.values()) for c in RANK}, forum=sum("forum" in v[1] for v in res.values()))
    idx["_meta"] = {"source": "OpenStreetMap contributors (ODbL) road tags + Loops forum notes", "updated": today,
                    **{c: sum(v.get(c, 0) for k, v in idx.items() if k in STATES) for c in RANK}}
    dump(idx, ip)
    print("access codes:", idx["_meta"])

# ---------- local test on a fake Overpass response ----------
def test():
    def way(tags, *pts): return {"type": "way", "tags": tags, "geometry": [{"lat": a, "lon": b} for a, b in pts]}
    camps = [["Paved Lake Campground", 40.0, -120.0, "F", "", "", None, "", "n1", ""],
             ["Rough Mesa Camp", 40.1, -120.1, "F", "", "", None, "", "n2", ""],
             ["Rubicon Springs Campground", 40.2, -120.2, "F", "", "", None, "", "w3", ""],
             ["Nowhere Flat", 40.3, -120.3, "U", "", "", None, "", "n4", ""],
             ["Untagged Track Camp", 40.4, -120.4, "U", "", "", None, "", "n5", ""],
             ["Ridge Both Camp", 40.5, -120.5, "U", "", "", None, "", "n6", ""],
             ["Bodie Hills Campground", 40.6, -120.6, "F", "", "", None, "", "n7", ""]]
    ways = [way({"highway": "tertiary"}, (39.999, -120.0005), (40.001, -120.0005)),                     # ~40 m away
            way({"highway": "track", "tracktype": "grade3"}, (40.1005, -120.101), (40.1005, -120.099)),  # ~55 m
            way({"highway": "track", "4wd_only": "yes"}, (40.2015, -120.201), (40.2015, -120.199)),       # ~165 m (area: 300 m ok)
            way({"highway": "secondary"}, (40.31, -120.31), (40.31, -120.29)),                            # ~1.1 km: too far
            way({"highway": "track"}, (40.4005, -120.401), (40.4005, -120.399)),                          # untagged track
            way({"highway": "track", "smoothness": "very_horrible"}, (40.5005, -120.501), (40.5005, -120.499)),
            way({"highway": "service", "surface": "gravel"}, (40.5009, -120.501), (40.5009, -120.499)),   # both near: easiest wins
            way({"highway": "track", "tracktype": "grade2"}, (40.6005, -120.601), (40.6005, -120.599))]
    roads = classify(camps, ways)
    assert roads == {"n1": "2WD", "n2": "HC", "w3": "4x4", "n6": "2WD", "n7": "2WD"}, roads
    kb = [["California – Sierra", "[hard 4x4] Rubicon Springs campground: a full day of rock crawling.", 2024, "x", "u"],
          ["California – Eastern Sierra", "Bodie Hills campground road turned to high clearance only after the storms.", 2025, "x", "u"],
          ["California – Desert", "Rough Mesa camp: paved all the way now, any car is fine.", 2025, "x", "u"],
          ["Oregon", "[HC] Paved Lake campground", 2025, "x", "u"],          # wrong region: ignored
          ["California", "[HC] Steens loop road: rough; Ridge Both camp is the base.", 2025, "x", "u"]]   # not the subject: ignored
    forum = forum_codes("CA", camps, kb)
    assert forum == {"w3": "4x4", "n7": "HC", "n2": "2WD"}, forum
    res = combine(roads, forum)
    assert res == {"n1": ["2WD", "osm"], "n2": ["2WD", "forum"], "w3": ["4x4", "osm+forum"], "n6": ["2WD", "osm"], "n7": ["HC", "forum"]}, res
    assert road_code({"highway": "track", "surface": "sand"}) == "HC" and road_code({"highway": "track", "tracktype": "grade5"}) == "4x4"
    assert road_code({"highway": "track", "smoothness": "bad", "surface": "asphalt"}) == "HC" and road_code({"highway": "track"}) is None
    print("access_roads test OK:", res)

if __name__ == "__main__":
    test() if "--test" in sys.argv else main()
