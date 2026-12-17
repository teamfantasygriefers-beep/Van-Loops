"""Fetch every US campground and RV park from OpenStreetMap (Overpass API), one state at a time, and write compact
per-state files for Loops: data/camps/<ST>.json plus data/camps/index.json.
Runs in GitHub Actions (see .github/workflows/osm-camps.yml). Data © OpenStreetMap contributors, ODbL.

Each record: [name, lat, lon, kind, flags, url, maxlen_ft, sites, osm_ref, operator]
  kind: F federal, S state, L local (county/city/regional), P private, U unknown
  flags: w water, t toilets, s showers, d dump station, e electric hookups, r reservations, $ fee, 0 free,
         v RV park, b backcountry/hike-in, g group only, x tents only (no RVs), y RVs allowed
"""
import json, os, re, sys, time, urllib.parse, urllib.request

STATES = "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
EPS = ["https://overpass.private.coffee/api/interpreter", "https://overpass-api.de/api/interpreter", "https://maps.mail.ru/osm/tools/overpass/api/interpreter", "https://overpass.kumi.systems/api/interpreter"]
UA = "Loops-road-trip-planner/1.0 (https://teamfantasygriefers-beep.github.io/Van-Loops/)"
OUT = sys.argv[1] if len(sys.argv) > 1 else "data/camps"

FED = re.compile(r"national park service|\bnps\b|forest service|usfs|u\.s\. forest|bureau of land management|\bblm\b|army corps|corps of engineers|usace|bureau of reclamation|fish and wildlife|tennessee valley authority|\btva\b|national recreation area|united states department", re.I)
STATE = re.compile(r"state park|state forest|state recreation|state beach|department of natural resources|\bdnr\b|parks and wildlife|state parks|fish and game|department of conservation|wildlife management area|state of ", re.I)
LOCAL = re.compile(r"county|city of|\bcity\b|town of|township|regional park|municipal|borough|parish|village of|metro park|park district", re.I)
PRIV = re.compile(r"\bkoa\b|kampgrounds of america|thousand trails|encore|sun rv|yogi bear|jellystone|good sam|rv resort|resort", re.I)

def clean_url(u):
    """OpenStreetMap website tags, tidied: Forest Service links sometimes carry a literal '/null/'
    segment (https://www.fs.usda.gov/recarea/boise/null/recarea/?recid=5172), and some lack https://."""
    u = (u or "").strip().split(";")[0].strip()
    if not u:
        return ""
    if not re.match(r"https?://", u, re.I):
        u = "https://" + u.lstrip("/")
    u = re.sub(r"/(?:null|undefined|None)(?=/)", "", u)
    return u if re.match(r"https?://[^/\s]+\.[^/\s]+", u) else ""


def kind(t):
    op = " ".join(t.get(k, "") for k in ("operator", "owner", "operator:type", "ownership", "name", "brand"))
    ot = (t.get("operator:type", "") + " " + t.get("ownership", "")).lower()
    if FED.search(op) or "national" in ot or "federal" in ot: return "F"
    if STATE.search(op) or "state" in ot: return "S"
    if LOCAL.search(op) or "municipal" in ot or "county" in ot: return "L"
    if PRIV.search(op) or "private" in ot or t.get("tourism") == "caravan_site": return "P"
    return "U"

def yes(t, *ks): return any(t.get(k, "").lower() not in ("", "no", "none", "0") for k in ks)

def rec(e):
    t = e.get("tags", {})
    if t.get("access") in ("private", "no") or t.get("disused") == "yes" or "abandoned" in " ".join(t.keys()): return None
    name = (t.get("name") or "").strip()
    k = kind(t)
    if not name:
        if not t.get("operator"): return None
        name = "Campsite (" + t["operator"] + ")"
    lat = e.get("lat") or e.get("center", {}).get("lat"); lon = e.get("lon") or e.get("center", {}).get("lon")
    if lat is None: return None
    f = ""
    if yes(t, "drinking_water", "water_point"): f += "w"
    if yes(t, "toilets"): f += "t"
    if yes(t, "shower"): f += "s"
    if yes(t, "sanitary_dump_station"): f += "d"
    if yes(t, "power_supply", "electricity"): f += "e"
    if t.get("reservation") in ("yes", "required", "recommended"): f += "r"
    if t.get("fee") == "yes": f += "$"
    if t.get("fee") == "no": f += "0"
    if t.get("tourism") == "caravan_site": f += "v"
    if t.get("backcountry") == "yes" or t.get("camp_site") in ("backcountry", "basic") and t.get("motor_vehicle") == "no": f += "b"
    if t.get("group_only") == "yes": f += "g"
    if t.get("caravans") == "no" and t.get("motorhome") == "no": f += "x"
    if t.get("caravans") == "yes" or t.get("motorhome") == "yes": f += "y"
    ml = re.match(r"\s*([\d.]+)\s*(ft|')?", t.get("maxlength", ""))
    mlf = None
    if ml:
        v = float(ml.group(1)); mlf = round(v if ml.group(2) or v > 20 else v * 3.281)
    sites = t.get("capacity") or t.get("capacity:pitches") or ""
    url = clean_url(t.get("website") or t.get("contact:website") or t.get("url") or "")
    return [name[:80], round(lat, 5), round(lon, 5), k, f, url[:160], mlf, sites[:6], e["type"][0] + str(e["id"]), (t.get("operator") or "")[:60]]


JUNK = re.compile(r"^(?:[a-z]?\d+[a-z]?|[a-z]|[a-z]{1,2}\s*circle|(?:camp\s*)?(?:site|pitch|space|spot|pad|loop|lot)s?\s*#?\s*[\w-]*\d[\w-]*|rv\s+spaces?.*\d.*|group\s+(?:camp\w*\s+)?#?\d+|\d+[-\s]*\d*\s*tents?|\d+\s*-?\s*(?:rv|tent|site|camp)s?)$", re.I)
DROPW = re.compile(r"abandon|closed|former |mobile home|manufactured home|community room|house\b|apartment|hike[- ]and[- ]bike|bike[- ]in|boat[- ]in only|backpack", re.I)
NSTATE = re.compile(r"state park|state beach|state recreation|\bSRA\b|state forest|state campground|state historic|state natural|state site|department of parks|parks and recreation department|state of ", re.I)
NFED = re.compile(r"national forest|national park|\bNRA\b|\bLTVA\b|\bBLM\b|forest camp|recreation\.gov|army corps|\bCOE\b|corps of engineers", re.I)
NLOCAL = re.compile(r"county|regional park|city park|municipal|town park|metro ?park", re.I)
NPRIV = re.compile(r"\bRV\b|\bKOA\b|resort|jellystone|thousand trails|campground (?:&|and) rv|cabins|\bLLC\b|\bInc\b", re.I)

def clean(rows):
    """Drop single sites, junk and non-campgrounds; re-derive who runs it from the name when OSM tags don't say."""
    out = []
    for r in rows:
        n = r[0].strip()
        if len(n) < 3 or JUNK.match(n) or DROPW.search(n) or n.lower() in {"tent", "tents", "camp", "camping", "campsite", "campground", "rv", "rv parking", "parking"}: continue
        txt = n + " " + (r[9] or "")
        if r[3] == "U":
            r[3] = "S" if NSTATE.search(txt) else "F" if NFED.search(txt) else "L" if NLOCAL.search(txt) else "P" if NPRIV.search(txt) else "U"
        out.append(r)
    return out

def fetch(st):
    q = f'[out:json][timeout:240];area["ISO3166-2"="US-{st}"]["admin_level"="4"]->.a;(nwr["tourism"="camp_site"](area.a);nwr["tourism"="caravan_site"](area.a););out center tags;'
    for i in range(4):
        ep = EPS[i % len(EPS)]
        try:
            req = urllib.request.Request(ep, data=urllib.parse.urlencode({"data": q}).encode(), headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r: return json.load(r)["elements"]
        except Exception as ex:
            print(f"  {st} try {i + 1} on {ep}: {ex}", flush=True); time.sleep(45 * (i + 1))
    raise RuntimeError("Overpass failed for " + st)

def main():
    """Fetch only states that are missing or older than 30 days; a failed state is skipped and retried next run."""
    os.makedirs(OUT, exist_ok=True)
    ip = f"{OUT}/index.json"
    idx = json.load(open(ip)) if os.path.exists(ip) else {}
    today = time.strftime("%Y-%m-%d"); stale = time.strftime("%Y-%m-%d", time.gmtime(time.time() - 30 * 86400))
    todo = [st for st in STATES if st not in idx or idx[st].get("at", "") < stale]
    print("to fetch:", " ".join(todo) or "nothing", flush=True)
    budget = time.time() + 45 * 60
    for st in todo:
        if time.time() > budget: print("time budget used; the rest next run"); break
        try: els = fetch(st)
        except Exception as ex: print("SKIP", st, ex, flush=True); continue
        rows = clean([r for r in (rec(e) for e in els) if r and not ("b" in r[4])])
        seen, out = set(), []
        for r in sorted(rows, key=lambda r: (r[0], r[1])):          # drop duplicates (same name within ~1 km)
            key = (r[0].lower(), round(r[1], 2), round(r[2], 2))
            if key in seen: continue
            seen.add(key); out.append(r)
        json.dump(out, open(f"{OUT}/{st}.json", "w"), ensure_ascii=False, separators=(",", ":"))
        idx[st] = {"n": len(out), "at": today, "kinds": {k: sum(1 for r in out if r[3] == k) for k in "FSLPU"},
                   "bb": [min(r[2] for r in out), min(r[1] for r in out), max(r[2] for r in out), max(r[1] for r in out)] if out else None}
        print(st, len(els), "->", len(out), idx[st]["kinds"], flush=True)
        idx["_meta"] = {"source": "OpenStreetMap contributors (ODbL), via Overpass API", "fetched": today, "states": sum(1 for k in idx if k in STATES),
                        "total": sum(v["n"] for k, v in idx.items() if k in STATES)}
        json.dump(idx, open(ip, "w"), indent=1)
        time.sleep(4)
    for st in STATES:                                     # apply the latest cleanup rules to every stored state
        p = f"{OUT}/{st}.json"
        if st in idx and os.path.exists(p):
            out = clean(json.load(open(p))); json.dump(out, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
            idx[st].update(n=len(out), kinds={k: sum(1 for r in out if r[3] == k) for k in "FSLPU"})
    if "_meta" in idx: idx["_meta"]["total"] = sum(v["n"] for k, v in idx.items() if k in STATES)
    json.dump(idx, open(ip, "w"), indent=1)
    print("states done:", sum(1 for k in idx if k in STATES), "of", len(STATES))

if __name__ == "__main__":
    main()
