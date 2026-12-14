"""Federal campgrounds and their campsites from Recreation.gov's open data (RIDB), written per state to
data/ridb/<ST>.json for score_camps.py to merge into the nationwide list.

Tries the full bulk download first (one zip, no per-request limits); if that isn't available, pages through the
RIDB API with the key in the RIDB_API_KEY environment variable (a GitHub Actions secret), staying under the
published 50 requests per minute.

Each record: [facility_id, name, lat, lon, agency, reservable(0/1), n_sites, max_vehicle_ft, fit_hist, url, season]
  fit_hist: counts of sites whose longest allowed vehicle is <=20, <=25, <=30, <=35, <=40, >40 ft (tent-only sites excluded)
"""
import csv, io, json, os, re, sys, time, urllib.request, zipfile

OUT = "data/ridb"
UA = "Loops-road-trip-planner/1.0 (https://teamfantasygriefers-beep.github.io/Van-Loops/)"
EXPORTS = ["https://ridb.recreation.gov/downloads/RIDBFullExport_V1_CSV.zip", "https://ridb.recreation.gov/downloads/RIDBFullExport_v1_CSV.zip"]
API = "https://ridb.recreation.gov/api/v1"
KEY = os.environ.get("RIDB_API_KEY", "").strip()
STATES = set("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split())
BUCKETS = [20, 25, 30, 35, 40]

def get(url, headers=None, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
            with urllib.request.urlopen(req, timeout=300) as r: return r.read()
        except Exception as ex:
            print("  retry", i + 1, url.split("?")[0], ex, flush=True); time.sleep(15 * (i + 1))
    return None

def num(x):
    try: return float(x)
    except Exception: return None

def bucket(ft):
    for i, b in enumerate(BUCKETS):
        if ft <= b: return i
    return len(BUCKETS)

def from_export():
    for u in EXPORTS:
        raw = get(u, tries=2)
        if not raw: continue
        z = zipfile.ZipFile(io.BytesIO(raw)); names = {n.lower().split("/")[-1]: n for n in z.namelist()}
        def rows(fn):
            stem = fn.lower().replace(".csv", "")
            n = names.get(fn.lower()) or next((names[k] for k in names if k.startswith(stem + "_") or k.startswith(stem + ".")), None)
            if not n: print("missing", fn, flush=True); return []
            data = list(csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig", errors="replace")))
            print(n, len(data), "rows; columns:", list(data[0].keys())[:24] if data else [], flush=True)
            return data
        print("export files:", sorted(names)[:30], flush=True)
        return rows("Facilities.csv"), rows("Campsites.csv"), rows("PermittedEquipment.csv"), rows("FacilityAddresses.csv"), rows("Organizations.csv"), rows("OrgEntities.csv")
    return None

def from_api():
    if not KEY: print("No RIDB_API_KEY secret yet; nothing to do."); return None
    H = {"apikey": KEY, "accept": "application/json"}
    def pages(path):
        out, off = [], 0
        while True:
            raw = get(f"{API}/{path}{'&' if '?' in path else '?'}limit=50&offset={off}", H)
            if raw is None: break
            d = json.loads(raw); rec = d.get("RECDATA", []); out += rec
            tot = d.get("METADATA", {}).get("RESULTS", {}).get("TOTAL_COUNT", 0)
            off += 50; time.sleep(1.3)
            if off >= tot or not rec: break
            if off % 2500 == 0: print(" ", path, off, "/", tot, flush=True)
        return out
    fac = pages("facilities?full=true&activity=9")              # activity 9 = camping
    sites = pages("campsites")
    fac_rows = [{"FacilityID": f["FacilityID"], "FacilityName": f["FacilityName"], "FacilityTypeDescription": f.get("FacilityTypeDescription", ""),
                 "FacilityLatitude": f.get("FacilityLatitude"), "FacilityLongitude": f.get("FacilityLongitude"), "Reservable": f.get("Reservable"),
                 "FacilityUseFeeDescription": f.get("FacilityUseFeeDescription", ""), "State": next((a.get("AddressStateCode", "") for a in f.get("FACILITYADDRESS", [])), ""),
                 "Org": next((o.get("OrgName", "") for o in f.get("ORGANIZATION", [])), "")} for f in fac]
    site_rows, eq_rows = [], []
    for s in sites:
        site_rows.append({"CampsiteID": s["CampsiteID"], "FacilityID": s["FacilityID"], "TypeOfUse": s.get("TypeOfUse", ""), "CampsiteType": s.get("CampsiteType", "")})
        for e in s.get("PERMITTEDEQUIPMENT", []): eq_rows.append({"CampsiteID": s["CampsiteID"], "EquipmentName": e.get("EquipmentName", ""), "MaxLength": e.get("MaxLength")})
    return fac_rows, site_rows, eq_rows, [], [], []

def main():
    got = from_export() or from_api()
    if not got: return
    fac, sites, eq, addr, orgs, orgent = got
    state = {a.get("FacilityID"): a.get("AddressStateCode", "") for a in addr if a.get("AddressStateCode")}
    orgname = {o.get("OrgID"): o.get("OrgName", "") for o in orgs}
    orgname.update({o.get("OrgID", "").strip(): (o.get("OrgName") or o.get("OrgAbbrevName") or "").strip() for o in orgs})
    agency = {f.get("FacilityID"): orgname.get((f.get("ParentOrgID") or "").strip(), "") for f in fac if f.get("ParentOrgID")}
    print("orgs:", list(orgname.items())[:8], "sample ParentOrgIDs:", [f.get("ParentOrgID") for f in fac[:8]], flush=True)
    recorg = {e.get("EntityID"): orgname.get(e.get("OrgID", "").strip(), "") for e in orgent if "rec" in e.get("EntityType", "").lower()}
    for f in fac:
        if not agency.get(f.get("FacilityID")) and recorg.get(f.get("ParentRecAreaID")): agency[f["FacilityID"]] = recorg[f["ParentRecAreaID"]]
    print("entity types:", sorted({e.get("EntityType") for e in orgent}), "agencies found:", sum(1 for v in agency.values() if v), flush=True)
    for e in orgent:
        if e.get("EntityType", "").lower().startswith("facility") and e.get("OrgID") in orgname: agency.setdefault(e.get("EntityID"), orgname[e["OrgID"]])
    maxlen = {}
    for e in eq:
        ml = num(e.get("MaxLength"))
        if ml and 0 < ml < 99 and not re.search(r"tent", e.get("EquipmentName", ""), re.I): maxlen[e["CampsiteID"]] = max(maxlen.get(e["CampsiteID"], 0), ml)
    per = {}
    for s in sites:
        if s.get("TypeOfUse", "Overnight") not in ("Overnight", "") or re.search(r"day use|management|boat|horse|walk", s.get("CampsiteType", ""), re.I): continue
        per.setdefault(s["FacilityID"], []).append(maxlen.get(s["CampsiteID"]))
    out = {}
    for f in fac:
        if "campground" not in f.get("FacilityTypeDescription", "").lower() and not (f.get("FacilityID") in per and "camp" in f.get("FacilityName", "").lower()): continue
        if re.search(r"ranger station|visitor cent|day use|picnic|trailhead|boat (?:ramp|launch)|cabin|lookout|guard station|yurt|shelter|work center|office", f.get("FacilityName", ""), re.I): continue
        lat, lon = num(f.get("FacilityLatitude")), num(f.get("FacilityLongitude"))
        st = (f.get("State") or state.get(f["FacilityID"], "")).upper()
        if not lat or not lon or st not in STATES: continue
        ls = per.get(f["FacilityID"], [])
        hist = [0] * (len(BUCKETS) + 1)
        for v in ls:
            if v: hist[bucket(v)] += 1
        mx = max([v for v in ls if v] or [0])
        name = re.sub(r"\s+", " ", f["FacilityName"]).strip().title().replace("Cg", "Campground").replace("'S ", "'s ")
        out.setdefault(st, []).append([f["FacilityID"], name, round(lat, 5), round(lon, 5), f.get("Org") or agency.get(f["FacilityID"], ""),
                                       1 if str(f.get("Reservable", "")).lower() in ("true", "1") else 0, len(ls), round(mx) or None, hist,
                                       f"https://www.recreation.gov/camping/campgrounds/{f['FacilityID']}", ""])
    os.makedirs(OUT, exist_ok=True)
    for st, rows in out.items(): json.dump(rows, open(f"{OUT}/{st}.json", "w"), ensure_ascii=False, separators=(",", ":"))
    json.dump({st: len(v) for st, v in sorted(out.items())} | {"_fetched": time.strftime("%Y-%m-%d")}, open(f"{OUT}/index.json", "w"), indent=1)
    print("federal campgrounds by state:", {st: len(v) for st, v in sorted(out.items())}, "total", sum(map(len, out.values())))

if __name__ == "__main__":
    main()
