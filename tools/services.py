"""Van-life services near every trip stop, from OpenStreetMap (Overpass API), for the site's Today card,
trip legs and Packing tab.

Reads  data/service_stops.json   {stop name: [lon, lat]}  (written by build_page.py)
Writes data/services.json        {stop name: {type: [[name, lat, lon, miles, note], ...up to 2 nearest]}}
Types: d dump station, w water fill, p propane, l laundry, s showers, g groceries (supermarket).
Runs in GitHub Actions (.github/workflows/services.yml): python tools/services.py
"""
import json, math, os, sys, time, urllib.parse, urllib.request

DATA = "data"
R_M = 25000          # search radius around each stop, meters
API = "https://overpass-api.de/api/interpreter"
Q = """[out:json][timeout:90];(
nwr[amenity=sanitary_dump_station](around:{r},{la},{lo});
nwr[amenity=water_point](around:{r},{la},{lo});
nwr[shop=gas](around:{r},{la},{lo});
nwr[amenity=fuel]["fuel:lpg"=yes](around:{r},{la},{lo});
nwr[amenity=fuel]["fuel:propane"=yes](around:{r},{la},{lo});
nwr[shop=laundry](around:{r},{la},{lo});
nwr[amenity=shower](around:{r},{la},{lo});
nwr[shop=supermarket](around:{r},{la},{lo});
);out center tags;"""


def kind(t):
    if t.get("amenity") == "sanitary_dump_station": return "d"
    if t.get("amenity") == "water_point": return "w"
    if t.get("shop") == "gas" or t.get("fuel:lpg") == "yes" or t.get("fuel:propane") == "yes": return "p"
    if t.get("shop") == "laundry": return "l"
    if t.get("amenity") == "shower": return "s"
    if t.get("shop") == "supermarket": return "g"
    return None


def miles(a, b):
    return math.hypot((a[0] - b[0]) * 69.17 * math.cos(math.radians(a[1])), (a[1] - b[1]) * 69.0)


def fetch(lo, la):
    body = urllib.parse.urlencode({"data": Q.format(r=R_M, la=la, lo=lo)}).encode()
    for attempt in range(4):
        try:
            req = urllib.request.Request(API, data=body, headers={"User-Agent": "Loops trip planner (github.com/teamfantasygriefers-beep/van-loops)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)["elements"]
        except Exception as e:
            print("  retry", attempt + 1, e, file=sys.stderr); time.sleep(10 * (attempt + 1))
    return None


def main():
    stops = json.load(open(f"{DATA}/service_stops.json"))
    path = f"{DATA}/services.json"
    out = json.load(open(path)) if os.path.exists(path) else {}
    for n, (name, (lo, la)) in enumerate(stops.items()):
        els = fetch(lo, la)
        if els is None: print("skip", name); continue
        by = {}
        for e in els:
            t = e.get("tags", {}); k = kind(t)
            if not k: continue
            ela, elo = (e.get("lat"), e.get("lon")) if "lat" in e else (e.get("center", {}).get("lat"), e.get("center", {}).get("lon"))
            if ela is None: continue
            nm = t.get("name") or t.get("brand") or t.get("operator") or ""
            note = "free" if t.get("fee") == "no" else ("fee" if t.get("fee") == "yes" else "")
            if k == "l" and t.get("self_service") == "yes": note = "self-service"
            by.setdefault(k, []).append([nm[:60], round(ela, 5), round(elo, 5), round(miles((lo, la), (elo, ela)), 1), note])
        out[name] = {k: sorted(v, key=lambda x: x[3])[:2] for k, v in by.items()}
        print(n + 1, name, {k: len(v) for k, v in by.items()})
        time.sleep(2)
    out = {k: v for k, v in out.items() if k in stops}
    json.dump(out, open(path, "w"), ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main()
