"""Add well-known historic places just off the road (≤3 km, ≤5 km for very famous ones) to every drive leg.
Input drive_hist.json: Wikidata heritage-designated places with an English Wikipedia article and 4+ sitelinks,
matched to each leg's road route in the browser (Dec 13 2026)."""
import json, shutil
DROP = {"Q977529","Q49136","Q5698663","Q30625724","Q11208","Q5911706","Q5912096","Q5694305","Q4890264","Q5430600",
        "Q5471918","Q2261401","Q1453357","Q7313369","Q3095753","Q14680925","Q5084094","Q5265956","Q7971779",
        "Q7788678","Q3078036","Q6276990","Q4689671","Q3016749","Q30625724"}
NAME = {"Q2364733": "USS Massachusetts", "Q3095753": "Eugene station", "Q267874": "San Francisco Civic Center"}
CAP = 8
d = json.load(open("drive_hist.json"))
shutil.copy("history.json", "history.pre_drive.json")
H = json.load(open("history.json"))
byname = {t[0]: i for i, t in enumerate(H["T"])}
idx = {}
for q, (n, desc, wiki, code, lon, lat) in d["T"].items():
    if q in DROP: continue
    n = NAME.get(q, n)
    if len(desc) >= 79: desc = desc[:desc.rfind(" ")].rstrip(",;") + "…"
    if n in byname: idx[q] = byname[n]; continue
    H["T"].append([n, desc, wiki.replace("_", " "), code, lon, lat]); idx[q] = byname[n] = len(H["T"]) - 1
before = sum(map(len, H["W"].values())); nb = len(H["W"])
for k, qs in d["W"].items():
    cur = H["W"].get(k, [])
    for q in qs:
        i = idx.get(q)
        if i is not None and i not in cur and len(cur) < CAP: cur.append(i)
    if cur: H["W"][k] = cur
json.dump(H, open("history.json", "w"), ensure_ascii=False, separators=(",", ":"))
print("places", len(H["T"]), "legs with drive history", nb, "->", len(H["W"]), "entries", before, "->", sum(map(len, H["W"].values())))
