"""The full-screen map's data (../van-loops/data.json) and the Google Earth download (../van-loops/van-loops.kml),
made from the same trips as the site so they never fall behind. Run after build_page.py (ship.sh does)."""
import json, html, os, re
from repo_path import REPO as R
plans = json.load(open("plans_final.json"))
old = json.load(open(os.path.join(R, "data.json")))
HOME = old.get("home") or [-121.90, 37.43]
E = html.escape

def route(p):
    return p.get("route") or []

def stops(p):
    out = []
    xy, ll = p.get("stopsXY") or [], p.get("stopsLL") or []
    for i, c in enumerate(ll):
        L = p["legs"][i] if i < len(p["legs"]) else {}
        out.append({"n": (xy[i]["name"] if i < len(xy) else L.get("to", "")), "c": c, "days": L.get("days", ""), "camp": L.get("camp", ""),
                    "drive": L.get("drive", ""), "frm": L.get("frm", ""), "book": [[b.get("l", ""), b.get("u", "")] for b in (L.get("book") or [])]})
    return out

# hikes keep their map points from the old file; which trips they belong to is worked out again from the trips
names = {}
for p in plans:
    for L in p["legs"]:
        for h in ((L.get("hk") or {}).get("list") or []):
            names.setdefault(h.get("n"), set()).add(p["key"])
hikes = []
for h in old.get("hikes") or []:
    ks = sorted(names.get(h["n"], set()))
    if ks: hikes.append(dict(h, plans=ks))

data = {"plans": [{"k": p["key"], "name": p["name"], "tag": p.get("tag", ""), "color": p.get("color", "#c2502e"), "nights": p.get("nights", ""),
                   "month": p.get("month", ""), "route": route(p), "stops": stops(p), "season": p.get("season") or {}} for p in plans],
        "hikes": hikes, "home": HOME}
json.dump(data, open(os.path.join(R, "data.json"), "w"), ensure_ascii=False, separators=(",", ":"))

# KML for Google Earth / Google My Maps
def kcol(hexc, a="ff"):
    h = hexc.lstrip("#"); return a + h[4:6] + h[2:4] + h[0:2]
def coords(pts): return " ".join(f"{x:.5f},{y:.5f},0" for x, y in pts)
k = ['<?xml version="1.0" encoding="UTF-8"?>', '<kml xmlns="http://www.opengis.net/kml/2.2"><Document>', "<name>Loops road trips</name>",
     f"<description>{E(str(len(plans)))} road trips from the Loops planner, with every overnight stop, its campground and booking links, and kid-friendly hikes. https://teamfantasygriefers-beep.github.io/Van-Loops/</description>",
     '<Style id="home"><IconStyle><scale>1.3</scale><Icon><href>https://maps.google.com/mapfiles/kml/shapes/homegardenbusiness.png</href></Icon></IconStyle></Style>',
     '<Style id="hike"><IconStyle><color>ff3cb371</color><scale>0.8</scale><Icon><href>https://maps.google.com/mapfiles/kml/shapes/hiker.png</href></Icon></IconStyle><LabelStyle><scale>0.7</scale></LabelStyle></Style>']
for p in plans:
    c = kcol(p.get("color", "#c2502e"))
    k.append(f'<Style id="r{E(p["key"])}"><LineStyle><color>{c}</color><width>4</width></LineStyle></Style><Style id="s{E(p["key"])}"><IconStyle><color>{c}</color><Icon><href>https://maps.google.com/mapfiles/kml/paddle/wht-blank.png</href></Icon></IconStyle></Style>')
k.append(f'<Placemark><name>Home</name><styleUrl>#home</styleUrl><Point><coordinates>{HOME[0]},{HOME[1]},0</coordinates></Point></Placemark>')
hk_by_plan = {}
for h in hikes:
    for key in h["plans"]: hk_by_plan.setdefault(key, []).append(h)
for p, d in zip(plans, data["plans"]):
    k.append(f'<Folder><name>{E(p["name"])}</name><description>{E(p.get("nights", ""))} · {E(p.get("month", ""))} · {E(p.get("tag", ""))}</description>')
    if len(d["route"]) > 1:
        k.append(f'<Placemark><name>Route · {E(p["name"])}</name><styleUrl>#r{E(p["key"])}</styleUrl><LineString><tessellate>1</tessellate><coordinates>{coords(d["route"])}</coordinates></LineString></Placemark>')
    for i, st in enumerate(d["stops"]):
        links = "".join(f'<br><a href="{E(u)}">{E(l)}</a>' for l, u in st["book"] if u.startswith(("https://", "tel:")))
        desc = f'{E(st["days"])}<br>{E(st["camp"])}<br>Drive from {E(st["frm"])}: {E(st["drive"])}{links}'
        k.append(f'<Placemark><name>{i + 1}. {E(st["n"])}</name><description><![CDATA[{desc}]]></description><styleUrl>#s{E(p["key"])}</styleUrl><Point><coordinates>{st["c"][0]},{st["c"][1]},0</coordinates></Point></Placemark>')
    for h in hk_by_plan.get(p["key"], []):
        if h.get("pt"):
            k.append(f'<Placemark><name>{E(h["n"])}</name><description>{E(str(h.get("mi") or ""))} mi · {E(h.get("d") or "")} · {E(h.get("note") or "")}</description><styleUrl>#hike</styleUrl><Point><coordinates>{h["pt"][0]},{h["pt"][1]},0</coordinates></Point></Placemark>')
    k.append("</Folder>")
k.append("</Document></kml>")
open(os.path.join(R, "van-loops.kml"), "w").write("\n".join(k))
print(f"maps: {len(data['plans'])} trips, {len(hikes)} hikes, {sum(len(x['stops']) for x in data['plans'])} stops")
