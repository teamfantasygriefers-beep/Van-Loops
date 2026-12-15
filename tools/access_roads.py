"""Can a 2WD van get there? Flag nationwide campgrounds whose access road needs high clearance or 4x4.

Runs in GitHub Actions (.github/workflows/access-roads.yml), before tools/score_camps.py, which copies the code into r[19].
Three signals, strongest last:
  1. OpenStreetMap road tags, read from Geofabrik's per-state extracts (no Overpass): roads within 150 m of each
     campground (300 m from the centre of area-mapped ones; if none is known, the nearest known road within 400 m).
       "2WD"  a paved/graded road (or an ordinary public road)   "HC"  only rough tracks (grade3-4, bad, dirt/sand)
       "4x4"  only 4x4 roads (4wd_only=yes, grade5, horrible+)    unknown campgrounds are left out
  2. US Forest Service road maintenance levels (EDW road layer, public ArcGIS REST) for Forest Service and western
     federal/dispersed campgrounds: level 2 = high clearance -> "HC", levels 3-5 = passenger cars -> "2WD".
     USFS wins over OSM for its own roads; OSM still wins when its easy road is an ordinary public road or paved.
  3. Forum evidence overrides both: data/kb_bullets.json bullets tagged [2WD]/[HC]/[4x4]/[hard 4x4] (or a plain road
     phrase such as "high clearance" in the same sentence) that name the campground's distinctive name.
Outputs: data/access/<ST>.json  {osm_ref (or name): [code, source]}  source: osm / usfs / osm+usfs / forum / <x>+forum
         data/access/roads/<ST>.json  OSM-only codes {key: [code, "pub"|"trk"]} (forum/USFS passes rerun without refetching)
         data/access/usfs/<ST>.json   USFS cache {key: [code|null, level|null, date]} (re-asked after 180 days)
         data/access/index.json  {ST: {"at": date, "v": 2, "2WD": n, "HC": n, "4x4": n, "forum": n, "usfs": n}}
Data: OpenStreetMap contributors (ODbL), via Geofabrik; USDA Forest Service EDW roads (public domain).
Test: python tools/access_roads.py --test   (needs: pip install osmium)"""
import concurrent.futures, json, math, os, re, shutil, subprocess, sys, threading, time, urllib.parse, urllib.request

sys.dont_write_bytecode = True                           # importing score_camps must not touch the tracked __pycache__
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_camps import core, specific, REGION, EXTRA   # same name logic as the ranking

STATES = "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
SLUG = {"AL": "alabama", "AK": "alaska", "AZ": "arizona", "AR": "arkansas", "CA": "california", "CO": "colorado", "CT": "connecticut",
        "DE": "delaware", "DC": "district-of-columbia", "FL": "florida", "GA": "georgia", "HI": "hawaii", "ID": "idaho", "IL": "illinois",
        "IN": "indiana", "IA": "iowa", "KS": "kansas", "KY": "kentucky", "LA": "louisiana", "ME": "maine", "MD": "maryland",
        "MA": "massachusetts", "MI": "michigan", "MN": "minnesota", "MS": "mississippi", "MO": "missouri", "MT": "montana",
        "NE": "nebraska", "NV": "nevada", "NH": "new-hampshire", "NJ": "new-jersey", "NM": "new-mexico", "NY": "new-york",
        "NC": "north-carolina", "ND": "north-dakota", "OH": "ohio", "OK": "oklahoma", "OR": "oregon", "PA": "pennsylvania",
        "RI": "rhode-island", "SC": "south-carolina", "SD": "south-dakota", "TN": "tennessee", "TX": "texas", "UT": "utah",
        "VT": "vermont", "VA": "virginia", "WA": "washington", "WV": "west-virginia", "WI": "wisconsin", "WY": "wyoming"}
WEST = set("WA OR CA NV ID MT WY UT CO AZ NM AK SD".split())
GEOFABRIK = "https://download.geofabrik.de/north-america/us/{}-latest.osm.pbf"
UA = "Loops-road-trip-planner/1.0 (https://teamfantasygriefers-beep.github.io/Van-Loops/)"
DATA = "data"
OUT = f"{DATA}/access"
RANK = {"2WD": 0, "HC": 1, "4x4": 2}
VERSION = 2                                              # states built with an older pipeline are redone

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
PUBLIC = {"motorway", "motorway_link", "trunk", "trunk_link", "primary", "primary_link", "secondary", "secondary_link",
          "tertiary", "tertiary_link", "residential", "living_street"}
DRIVE = sorted(MAJOR | {"track"})                       # highway values worth reading from the extracts

def seg_m(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    t = 0 if dx == dy == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)

def dist_m(lat, lon, geom):
    """Metres from a point to a polyline [(lat, lon), ...] (local flat projection)."""
    kx = 111320 * math.cos(math.radians(lat)); ky = 110540
    pts = [((b - lon) * kx, (a - lat) * ky) for a, b in geom]
    if len(pts) == 1: return math.hypot(*pts[0])
    return min(seg_m(0, 0, *pts[i], *pts[i + 1]) for i in range(len(pts) - 1))

def cell(lat, lon): return (int(round(lat * 100)), int(round(lon * 100)))          # ~1.1 km cells

def way_cells(g):
    """Cells a polyline passes through: its nodes plus points every ~1 km along long straight segments."""
    out = {cell(a, b) for a, b in g}
    for (a0, b0), (a1, b1) in zip(g, g[1:]):
        span = abs(a1 - a0) + abs(b1 - b0)
        if span > 0.015:
            k = int(span / 0.008) + 1
            out.update(cell(a0 + (a1 - a0) * i / k, b0 + (b1 - b0) * i / k) for i in range(1, k))
    return out

def radius(r): return 300 if str(r[8] or "")[:1] in ("w", "r") else 150
FAR = 400                                                # fallback: nearest known road this close

def classify(camps, ways):
    """camps: rows [name, lat, lon, ..., osm_ref(8)]; ways: [(tags, [(lat, lon), ...]), ...].
    Returns {key: [code, "pub"|"trk"]}: "pub" when the easy road is an ordinary public road or explicitly paved."""
    cells = {}
    for w in ways:
        tags, g = w
        if not g: continue
        c = road_code(tags)
        if not c: continue
        pub = tags.get("highway") in PUBLIC or tags.get("surface") in PAVED
        la, lo = [p[0] for p in g], [p[1] for p in g]
        item = (c, pub, g, min(la), max(la), min(lo), max(lo))
        for k in way_cells(g): cells.setdefault(k, []).append(item)
    out = {}
    for r in camps:
        lat, lon = r[1], r[2]
        cy, cx = cell(lat, lon)
        near = {id(w): w for dy in (-1, 0, 1) for dx in (-1, 0, 1) for w in cells.get((cy + dy, cx + dx), [])}
        dl, dn = 0.0037, 0.0037 / max(0.2, math.cos(math.radians(lat)))      # ~410 m box around the campground
        scored = [(dist_m(lat, lon, g), c, pub) for c, pub, g, a0, a1, b0, b1 in near.values()
                  if a0 - dl <= lat <= a1 + dl and b0 - dn <= lon <= b1 + dn]
        close = [x for x in scored if x[0] <= radius(r)]
        if not close:
            far = [x for x in scored if x[0] <= FAR]
            if not far: continue
            close = [min(far)]                              # nothing right at camp: the nearest road decides
        best = min(close, key=lambda x: (RANK[x[1]], not x[2], x[0]))   # one easy way in is enough
        out[key(r)] = [best[1], "pub" if best[2] else "trk"]
    return out

def key(r): return str(r[8]) if r[8] else r[0]

# ---------- OpenStreetMap from Geofabrik extracts ----------
def camp_cells(rows):
    """Cells next to any campground: only ways passing through these are kept (classify looks one cell around)."""
    out = set()
    for r in rows:
        cy, cx = cell(r[1], r[2])
        out.update((cy + dy, cx + dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1))
    return out

def read_ways(path, cells):
    """Drivable ways from an .osm/.pbf file that pass near a campground cell, as [(tags, [(lat, lon), ...])]."""
    import osmium
    keep = ("highway", "tracktype", "smoothness", "surface", "4wd_only", "access", "motor_vehicle")
    want = set(DRIVE)
    out = []

    class H(osmium.SimpleHandler):
        def way(self, w):
            hw = w.tags.get("highway")
            if hw not in want: return
            if w.tags.get("access") in ("private", "no") or w.tags.get("motor_vehicle") in ("private", "no"): return
            g = []
            for n in w.nodes:
                loc = n.location
                if loc.valid(): g.append((loc.lat, loc.lon))
            if g and not way_cells(g).isdisjoint(cells): out.append(({k: w.tags.get(k) for k in keep if w.tags.get(k)}, g))

    H().apply_file(path, locations=True, idx="flex_mem")
    return out

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(f"{cmd[0]} failed: {(r.stderr or r.stdout)[-300:]}")

def download(st, tmp):
    """The state's Geofabrik extract (Geofabrik serves ~1 MB/s per connection; long transfers can drop, so resume)."""
    os.makedirs(tmp, exist_ok=True)
    pbf = f"{tmp}/{st}.osm.pbf"; t0 = time.time()
    run(["curl", "-fsSL", "--retry", "6", "--retry-all-errors", "--retry-delay", "15", "-C", "-", "--connect-timeout", "30",
         "-A", UA, "-o", pbf, GEOFABRIK.format(SLUG[st])])
    return pbf, os.path.getsize(pbf) / 1e6, time.time() - t0

def process_state(st, rows, pbf, tmp):
    """Keep drivable highways (osmium), then read the ways near campgrounds (pyosmium)."""
    hw = f"{tmp}/{st}-hw.osm.pbf"; t1 = time.time()
    try:
        run(["osmium", "tags-filter", pbf, "w/highway=" + ",".join(DRIVE), "-o", hw, "--overwrite"])
        os.remove(pbf); t2 = time.time()
        ways = read_ways(hw, camp_cells(rows))
        print(f"  {st}: filter {t2 - t1:.0f}s, read {time.time() - t2:.0f}s, {len(ways)} ways near camps", flush=True)
        return ways
    finally:
        for f in (pbf, hw):
            if os.path.exists(f): os.remove(f)

# ---------- US Forest Service road maintenance levels ----------
USFS_ROOT = "https://apps.fs.usda.gov/arcx/rest/services/EDW"
USFS_GUESS = ["EDW_RoadBasic_01/MapServer"]

def http_json(url, params=None, timeout=40):
    if params: url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r: return json.load(r)

def find_usfs_layer():
    """The EDW road layer that carries OPER_MAINT_LEVEL (logged so the URL can be checked)."""
    if os.environ.get("USFS_LAYER"): return os.environ["USFS_LAYER"]
    names = list(USFS_GUESS)
    try:
        cat = http_json(USFS_ROOT, {"f": "json"})
        names += [f"{s['name'].split('/')[-1]}/{s['type']}" for s in cat.get("services", []) if "road" in s["name"].lower() and s["type"] in ("MapServer", "FeatureServer")]
        print("  USFS road services:", [n for n in names[len(USFS_GUESS):]], flush=True)
    except Exception as ex: print("  USFS catalog failed:", str(ex)[:120], flush=True)
    seen = set()
    for n in names:
        if n in seen: continue
        seen.add(n)
        try:
            meta = http_json(f"{USFS_ROOT}/{n}", {"f": "json"})
            if "error" in meta: print(f"  USFS {n}: {str(meta['error'])[:200]}", flush=True)
            for lyr in meta.get("layers", []):
                info = http_json(f"{USFS_ROOT}/{n}/{lyr['id']}", {"f": "json"})
                fields = [(f.get("name") or "") + ("|" + f["alias"] if f.get("alias") and f.get("alias") != f.get("name") else "") for f in info.get("fields") or []]
                print(f"  USFS {n}/{lyr['id']} {lyr.get('name')!r} ({info.get('type')}): {', '.join(fields[:40])}", flush=True)
                if any("OPER_MAINT_LEVEL" in f.upper() for f in fields) and info.get("type") != "Group Layer":
                    print(f"  USFS layer chosen: {n}/{lyr['id']}", flush=True)
                    return f"{USFS_ROOT}/{n}/{lyr['id']}"
        except Exception as ex: print(f"  USFS {n}: {str(ex)[:120]}", flush=True)
    return None

def level_code(level):
    """'2 - HIGH CLEARANCE VEHICLES' -> 'HC'; '3 - SUITABLE FOR PASSENGER CARS' (or 4, 5) -> '2WD'; closed/unknown -> None."""
    m = re.match(r"\s*(\d)", str(level or ""))
    if not m: return None
    n = int(m.group(1))
    return "HC" if n == 2 else "2WD" if n >= 3 else None

def usfs_pick(features):
    """Easiest Forest Service road within reach of a campground -> (code, level) or (None, None)."""
    best = None
    for f in features or []:
        at = f.get("attributes") or {}
        lvl = next((v for k, v in at.items() if k.upper().endswith("OPER_MAINT_LEVEL")), None)
        c = level_code(lvl)
        if c and (best is None or RANK[c] < RANK[best[0]]): best = (c, str(lvl)[:1])
    return best or (None, None)

class Pace:
    def __init__(self, per_s): self.gap, self.next, self.lock = 1 / per_s, 0, threading.Lock()
    def wait(self):
        with self.lock:
            now = time.time(); t = max(now, self.next); self.next = t + self.gap
        time.sleep(max(0, t - now))

def usfs_query(layer, lat, lon, pace):
    params = {"geometry": f"{lon},{lat}", "geometryType": "esriGeometryPoint", "inSR": 4326, "spatialRel": "esriSpatialRelIntersects",
              "distance": 300, "units": "esriSRUnit_Meter", "outFields": "*",
              "returnGeometry": "false", "f": "json"}
    for i in range(4):
        pace.wait()
        try:
            d = http_json(layer + "/query", params, timeout=30)
            if "error" in d: raise RuntimeError(str(d["error"])[:120])
            return usfs_pick(d.get("features"))
        except Exception as ex:
            if i == 3: raise
            time.sleep(3 * (i + 1))

FS_OP = re.compile(r"forest service|usfs|national forest|\bn\.?f\.?\b|usda", re.I)

def usfs_tier(st, r):
    """0: run by the Forest Service; 1: other federal land in the West; 2: dispersed/unknown in the West; None: skip."""
    if FS_OP.search(str(r[9] or "")): return 0
    if st in WEST and r[3] == "F": return 1
    if st in WEST and r[3] == "U": return 2
    return None

def usfs_pass(have, deadline, cap):
    stale = time.strftime("%Y-%m-%d", time.gmtime(time.time() - 180 * 86400)); today = time.strftime("%Y-%m-%d")
    todo, caches = [], {}
    for st in have:
        cache = caches[st] = load(f"{OUT}/usfs/{st}.json", {})
        for r in json.load(open(f"{DATA}/camps/{st}.json")):
            t = usfs_tier(st, r)
            if t is None: continue
            got = cache.get(key(r))
            if got and got[2] >= stale: continue
            todo.append((t, st, r))
    todo.sort(key=lambda x: (x[0], x[1]))
    print(f"USFS: {len(todo)} campgrounds to ask (cap {cap} this run)", flush=True)
    if not todo: return
    layer = find_usfs_layer()
    if not layer: print("USFS: road layer not found; skipping", flush=True); return
    pace, done, fails, dirty = Pace(5), 0, 0, set()
    def ask(item):
        _, st, r = item
        return item, usfs_query(layer, r[1], r[2], pace)
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        it = iter(todo[:cap]); futs = set()
        while True:
            while len(futs) < 8 and time.time() < deadline:
                nxt = next(it, None)
                if nxt is None: break
                futs.add(ex.submit(ask, nxt))
            if not futs: break
            fin, futs = concurrent.futures.wait(futs, return_when=concurrent.futures.FIRST_COMPLETED)
            for f in fin:
                try:
                    (t, st, r), (c, lvl) = f.result()
                    caches[st][key(r)] = [c, lvl, today]; dirty.add(st); done += 1
                except Exception as e:
                    fails += 1
                    if fails <= 5: print("  USFS query failed:", str(e)[:120], flush=True)
            if fails > 50 and fails > done: print("USFS: too many failures; stopping", flush=True); break
            if done and done % 500 == 0: print(f"  USFS {done} asked, {fails} failed", flush=True)
    os.makedirs(f"{OUT}/usfs", exist_ok=True)
    for st in dirty: dump(caches[st], f"{OUT}/usfs/{st}.json")
    print(f"USFS: asked {done}, failed {fails}", flush=True)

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

# ---------- combining ----------
def combine(roads, usfs, forum):
    """roads {k: [code, pub|trk]} (old caches may hold a bare code), usfs {k: code}, forum {k: code} -> {k: [code, source]}."""
    res = {}
    for k in set(roads) | set(usfs) | set(forum):
        o = roads.get(k); o = [o, "trk"] if isinstance(o, str) else o
        u, f = usfs.get(k), forum.get(k)
        code = src = None
        if u and o and o[0] == "2WD" and o[1] == "pub" and u != "2WD": code, src = "2WD", "osm"   # sits on a public/paved road
        elif u: code, src = u, "osm+usfs" if o and o[0] == u else "usfs"
        elif o: code, src = o[0], "osm"
        if f: code, src = f, (src + "+forum") if src and code == f else "forum"
        if code: res[k] = [code, src]
    return res

def load(p, d): return json.load(open(p)) if os.path.exists(p) else d
def dump(o, p): json.dump(o, open(p, "w"), ensure_ascii=False, separators=(",", ":"), sort_keys=True)

def main():
    os.makedirs(f"{OUT}/roads", exist_ok=True)
    ip = f"{OUT}/index.json"; idx = load(ip, {})
    kb = load(f"{DATA}/kb_bullets.json", [])
    start = time.time(); today = time.strftime("%Y-%m-%d"); stale = time.strftime("%Y-%m-%d", time.gmtime(start - 30 * 86400))
    have = [st for st in STATES if os.path.exists(f"{DATA}/camps/{st}.json")]
    todo = [st for st in have if idx.get(st, {}).get("at", "") < stale or idx.get(st, {}).get("v", 1) < VERSION]
    todo.sort(key=lambda s: (idx.get(s, {}).get("v", 0) >= VERSION, idx.get(s, {}).get("at", "")))   # never-done first
    only = os.environ.get("ACCESS_STATES", "").split()
    if only: todo = [s for s in todo if s in only]
    total = float(os.environ.get("ACCESS_BUDGET_MIN", "100")) * 60
    osm_until = start + float(os.environ.get("ACCESS_OSM_MIN", str(total / 60 * 0.75))) * 60
    print("roads to fetch:", " ".join(todo) or "nothing", flush=True)
    tmp = os.environ.get("ACCESS_TMP", "/tmp/loops-osm")
    if todo and not shutil.which("osmium"): raise SystemExit("osmium-tool is not installed")
    # downloads run ahead (3 at a time); each state is processed in order as soon as its file is in
    dl = concurrent.futures.ThreadPoolExecutor(int(os.environ.get("ACCESS_DL", "3")))
    futs, queue = {}, list(todo)
    def top_up():
        while queue and len(futs) < 3 and time.time() < osm_until - 300:
            st = queue.pop(0); futs[st] = dl.submit(download, st, tmp)
    top_up()
    for st in todo:
        if st not in futs: break
        try:
            pbf, mb, secs = futs[st].result()
            print(f"  {st}: {mb:.0f} MB in {secs:.0f}s", flush=True)
        except Exception as ex:
            print("SKIP", st, str(ex)[:300], flush=True); futs.pop(st); top_up(); continue
        futs.pop(st)
        if time.time() > osm_until:
            os.remove(pbf); print("OSM time budget used; the rest next run", flush=True); break
        top_up()
        rows = json.load(open(f"{DATA}/camps/{st}.json"))
        try: ways = process_state(st, rows, pbf, tmp)
        except Exception as ex: print("SKIP", st, str(ex)[:300], flush=True); continue
        roads = classify(rows, ways); dump(roads, f"{OUT}/roads/{st}.json")
        idx.setdefault(st, {}).update(at=today, v=VERSION)
        print(st, len(rows), "camps ->", {c: sum(v[0] == c for v in roads.values()) for c in RANK}, flush=True)
        dump(idx, ip)
    for f in futs.values(): f.cancel()
    dl.shutdown(wait=False, cancel_futures=True)
    if os.environ.get("ACCESS_USFS", "1") != "0":
        usfs_pass(have, start + total, int(os.environ.get("ACCESS_USFS_CAP", "7000")))
    for st in have:                                    # combine for every state, every run (no network)
        rows = json.load(open(f"{DATA}/camps/{st}.json"))
        usfs = {k: v[0] for k, v in load(f"{OUT}/usfs/{st}.json", {}).items() if v and v[0]}
        res = combine(load(f"{OUT}/roads/{st}.json", {}), usfs, forum_codes(st, rows, kb))
        if not res and st not in idx: continue
        dump(res, f"{OUT}/{st}.json")
        idx.setdefault(st, {}).update({c: sum(v[0] == c for v in res.values()) for c in RANK},
                                      forum=sum("forum" in v[1] for v in res.values()), usfs=sum("usfs" in v[1] for v in res.values()))
    idx["_meta"] = {"source": "OpenStreetMap contributors (ODbL) via Geofabrik + USDA Forest Service road maintenance levels + Loops forum notes",
                    "updated": today, **{c: sum(v.get(c, 0) for k, v in idx.items() if k in STATES) for c in RANK},
                    "usfs": sum(v.get("usfs", 0) for k, v in idx.items() if k in STATES),
                    "states": sum(1 for k, v in idx.items() if k in STATES and v.get("v", 1) >= VERSION)}
    dump(idx, ip)
    print("access codes:", idx["_meta"])

# ---------- local tests (fixtures; no network) ----------
OSM_FIXTURE = """<?xml version='1.0' encoding='UTF-8'?>
<osm version="0.6">
 <node id="1" lat="39.999" lon="-120.0005"/><node id="2" lat="40.001" lon="-120.0005"/>
 <node id="3" lat="40.1005" lon="-120.101"/><node id="4" lat="40.1005" lon="-120.099"/>
 <node id="5" lat="45.0" lon="-110.0"/><node id="6" lat="45.001" lon="-110.0"/>
 <node id="7" lat="40.0003" lon="-120.001"/><node id="8" lat="40.0003" lon="-119.999"/>
 <node id="9" lat="41.0" lon="-121.05"/><node id="10" lat="41.0003" lon="-120.95"/>
 <way id="11"><nd ref="1"/><nd ref="2"/><tag k="highway" v="tertiary"/></way>
 <way id="12"><nd ref="3"/><nd ref="4"/><tag k="highway" v="track"/><tag k="tracktype" v="grade3"/></way>
 <way id="13"><nd ref="5"/><nd ref="6"/><tag k="highway" v="primary"/></way>
 <way id="14"><nd ref="7"/><nd ref="8"/><tag k="highway" v="footway"/></way>
 <way id="15"><nd ref="9"/><nd ref="10"/><tag k="highway" v="track"/><tag k="4wd_only" v="yes"/></way>
 <way id="16"><nd ref="7"/><nd ref="8"/><tag k="highway" v="service"/><tag k="access" v="private"/></way>
</osm>"""

def test():
    def way(tags, *pts): return (tags, list(pts))
    camps = [["Paved Lake Campground", 40.0, -120.0, "F", "", "", None, "", "n1", ""],
             ["Rough Mesa Camp", 40.1, -120.1, "F", "", "", None, "", "n2", ""],
             ["Rubicon Springs Campground", 40.2, -120.2, "F", "", "", None, "", "w3", ""],
             ["Nowhere Flat", 40.3, -120.3, "U", "", "", None, "", "n4", ""],
             ["Untagged Track Camp", 40.4, -120.4, "U", "", "", None, "", "n5", ""],
             ["Ridge Both Camp", 40.5, -120.5, "U", "", "", None, "", "n6", ""],
             ["Bodie Hills Campground", 40.6, -120.6, "F", "", "", None, "", "n7", ""],
             ["Far Track Camp", 40.7, -120.7, "U", "", "", None, "", "n8", ""]]
    ways = [way({"highway": "tertiary"}, (39.999, -120.0005), (40.001, -120.0005)),                     # ~40 m away
            way({"highway": "track", "tracktype": "grade3"}, (40.1005, -120.101), (40.1005, -120.099)),  # ~55 m
            way({"highway": "track", "4wd_only": "yes"}, (40.2015, -120.201), (40.2015, -120.199)),       # ~165 m (area: 300 m ok)
            way({"highway": "secondary"}, (40.31, -120.31), (40.31, -120.29)),                            # ~1.1 km: too far
            way({"highway": "track"}, (40.4005, -120.401), (40.4005, -120.399)),                          # untagged track
            way({"highway": "track", "smoothness": "very_horrible"}, (40.5005, -120.501), (40.5005, -120.499)),
            way({"highway": "service", "surface": "gravel"}, (40.5009, -120.501), (40.5009, -120.499)),   # both near: easiest wins
            way({"highway": "track", "tracktype": "grade2"}, (40.6005, -120.601), (40.6005, -120.599)),
            way({"highway": "track", "surface": "sand"}, (40.703, -120.701), (40.703, -120.699))]          # ~330 m: fallback
    roads = classify(camps, ways)
    assert roads == {"n1": ["2WD", "pub"], "n2": ["HC", "trk"], "w3": ["4x4", "trk"], "n6": ["2WD", "trk"],
                     "n7": ["2WD", "trk"], "n8": ["HC", "trk"]}, roads
    kb = [["California – Sierra", "[hard 4x4] Rubicon Springs campground: a full day of rock crawling.", 2024, "x", "u"],
          ["California – Eastern Sierra", "Bodie Hills campground road turned to high clearance only after the storms.", 2025, "x", "u"],
          ["California – Desert", "Rough Mesa camp: paved all the way now, any car is fine.", 2025, "x", "u"],
          ["Oregon", "[HC] Paved Lake campground", 2025, "x", "u"],          # wrong region: ignored
          ["California", "[HC] Steens loop road: rough; Ridge Both camp is the base.", 2025, "x", "u"]]   # not the subject: ignored
    forum = forum_codes("CA", camps, kb)
    assert forum == {"w3": "4x4", "n7": "HC", "n2": "2WD"}, forum
    usfs = {"n1": "HC", "n6": "HC", "n8": "2WD", "n9": "HC"}
    res = combine(roads, usfs, forum)
    assert res == {"n1": ["2WD", "osm"],            # on a public tertiary road: OSM stands
                   "n2": ["2WD", "forum"], "w3": ["4x4", "osm+forum"],
                   "n6": ["HC", "usfs"],            # only an unpaved service road per OSM: the Forest Service level wins
                   "n7": ["HC", "forum"], "n8": ["2WD", "usfs"], "n9": ["HC", "usfs"]}, res
    assert combine({"a": "HC"}, {}, {}) == {"a": ["HC", "osm"]}                                  # old cache format
    assert road_code({"highway": "track", "surface": "sand"}) == "HC" and road_code({"highway": "track", "tracktype": "grade5"}) == "4x4"
    assert road_code({"highway": "track", "smoothness": "bad", "surface": "asphalt"}) == "HC" and road_code({"highway": "track"}) is None
    # USFS response parsing
    assert level_code("2 - HIGH CLEARANCE VEHICLES") == "HC" and level_code("3 - SUITABLE FOR PASSENGER CARS") == "2WD"
    assert level_code("5 - HIGH DEGREE OF USER COMFORT") == "2WD" and level_code("1 - BASIC CUSTODIAL CARE (CLOSED)") is None and level_code(None) is None
    feats = [{"attributes": {"OPER_MAINT_LEVEL": "2 - HIGH CLEARANCE VEHICLES"}}, {"attributes": {"OPER_MAINT_LEVEL": "3 - SUITABLE FOR PASSENGER CARS"}},
             {"attributes": {"OPER_MAINT_LEVEL": "1 - BASIC CUSTODIAL CARE (CLOSED)"}}]
    assert usfs_pick([{"attributes": {"S_USA.RoadCore_FS.OPER_MAINT_LEVEL": "2 - HIGH CLEARANCE VEHICLES"}}]) == ("HC", "2")
    assert usfs_pick(feats) == ("2WD", "3") and usfs_pick(feats[:1]) == ("HC", "2") and usfs_pick([]) == (None, None)
    assert usfs_tier("CA", ["x", 0, 0, "U", "", "", None, "", "n1", "USDA Forest Service"]) == 0
    assert usfs_tier("CA", ["x", 0, 0, "F", "", "", None, "", "n1", "National Park Service"]) == 1
    assert usfs_tier("OH", ["x", 0, 0, "F", "", "", None, "", "n1", "Corps of Engineers"]) is None
    # reading an OSM file with pyosmium (XML fixture; the workflow reads .pbf the same way)
    try:
        import osmium  # noqa: F401
    except ImportError:
        print("access_roads test OK (pyosmium not installed: file reading not tested)"); return
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        fx = f"{d}/fx.osm"; open(fx, "w").write(OSM_FIXTURE)
        rows = [["A", 40.0, -120.0, "F", "", "", None, "", "n1", ""], ["B", 40.1, -120.1, "U", "", "", None, "", "n2", ""],
                ["C", 41.0, -121.0, "U", "", "", None, "", "n3", ""]]
        ws = read_ways(fx, camp_cells(rows))
        hws = sorted(t["highway"] for t, g in ws)
        assert hws == ["tertiary", "track", "track"], hws        # far primary, footway and private service dropped
        got = classify(rows, ws)
        assert got == {"n1": ["2WD", "pub"], "n2": ["HC", "trk"], "n3": ["4x4", "trk"]}, got   # n3: long segment sampled
    print("access_roads test OK:", res)

if __name__ == "__main__":
    test() if "--test" in sys.argv else main()
