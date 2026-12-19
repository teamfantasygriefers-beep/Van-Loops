import json, html, zipfile, urllib.parse
import hikes as HK, hike_desc as HD

raw = json.load(open("plans_raw.json"))
osm = {r["n"]: r for r in json.load(open("osm_res.json"))} if __import__("os").path.exists("osm_res.json") else {}
HOME = (-121.90, 37.43)
E = html.escape

def kcolor(hexc, a="ff"):
    h = hexc.lstrip("#"); return a + h[4:6] + h[2:4] + h[0:2]

def dec(s):
    pts, i, lat, lon = [], 0, 0, 0
    while i < len(s):
        for k in (0, 1):
            sh = res = 0
            while True:
                b = ord(s[i]) - 63; i += 1; res |= (b & 0x1f) << sh; sh += 5
                if b < 0x20: break
            d = ~(res >> 1) if res & 1 else res >> 1
            if k == 0: lat += d
            else: lon += d
        pts.append((lon / 1e5, lat / 1e5))
    return pts

def coords(pts): return " ".join(f"{x:.5f},{y:.5f},0" for x, y in pts)

def li(items): return "<ul>" + "".join(f"<li>{E(x)}</li>" for x in items) + "</ul>" if items else ""

out = ['<?xml version="1.0" encoding="UTF-8"?>', '<kml xmlns="http://www.opengis.net/kml/2.2"><Document>',
       '<name>Van loops from Milpitas</name>',
       '<description><![CDATA[Nine van loops (Plans A–I) with every overnight stop and the best-loved hikes near each stop. Trail lines come from OpenStreetMap where it had them; trailheads are approximate. Built December 2026; check closures before you go.]]></description>']
# styles
for p in raw:
    c = kcolor(p["color"])
    out.append(f'<Style id="route{p["key"]}"><LineStyle><color>{c}</color><width>5</width></LineStyle></Style>')
    out.append(f'<Style id="stop{p["key"]}"><IconStyle><color>{c}</color><scale>1.2</scale><Icon><href>http://maps.google.com/mapfiles/kml/paddle/wht-blank.png</href></Icon></IconStyle><LabelStyle><scale>0.9</scale></LabelStyle></Style>')
out.append('<Style id="hikeKid"><IconStyle><color>ff3cb371</color><Icon><href>http://maps.google.com/mapfiles/kml/shapes/hiker.png</href></Icon></IconStyle><LabelStyle><scale>0.7</scale></LabelStyle><LineStyle><color>ff00ffff</color><width>3</width></LineStyle></Style>')
out.append('<Style id="hikeAdult"><IconStyle><color>ff3c3cdc</color><Icon><href>http://maps.google.com/mapfiles/kml/shapes/hiker.png</href></Icon></IconStyle><LabelStyle><scale>0.7</scale></LabelStyle><LineStyle><color>ff0080ff</color><width>3</width></LineStyle></Style>')
out.append('<Style id="home"><IconStyle><scale>1.4</scale><Icon><href>http://maps.google.com/mapfiles/kml/shapes/homegardenbusiness.png</href></Icon></IconStyle></Style>')
out.append(f'<Placemark><name>Home (North Berryessa)</name><styleUrl>#home</styleUrl><Point><coordinates>{HOME[0]},{HOME[1]},0</coordinates></Point></Placemark>')

# plans
for p in raw:
    out.append(f'<Folder><name>Plan {p["key"]} · {E(p["name"])}</name><visibility>{1 if p["key"] == "A" else 0}</visibility>')
    out.append(f'<description><![CDATA[{E(p["tag"])}<br>{E(p["nights"])} · best {E(p["month"])}]]></description>')
    out.append(f'<Placemark><name>Route · Plan {p["key"]}</name><styleUrl>#route{p["key"]}</styleUrl><LineString><tessellate>1</tessellate><coordinates>{coords(p["route"])}</coordinates></LineString></Placemark>')
    for i, (sn, sc) in enumerate(p["stops"]):
        g = p["legs"][i]
        d = (f'<b>{E(g["days"])}: {E(g["frm"])} → {E(g["to"])}</b><br>Drive: {E(g["drive"])}<br>Route: {E(g["route"])}'
             + (f'<br>On the way: {E(g["way"])}' if g.get("way") else "")
             + f'<br><b>Camp:</b> {E(g["camp"])}'
             + (f'<br><b>Eat, break, stroll:</b>{li(g.get("eat", []))}' if g.get("eat") else "")
             + (f'<b>With the kid:</b>{li(g["todo"])}' if g.get("todo") else "")
             + (f'<div style="margin-top:6px">{E(g["note"])}</div>' if g.get("note") else ""))
        out.append(f'<Placemark><name>{i + 1}. {E(sn)}</name><visibility>{1 if p["key"] == "A" else 0}</visibility><styleUrl>#stop{p["key"]}</styleUrl>'
                   f'<description><![CDATA[{d}]]></description><Point><coordinates>{sc[0]},{sc[1]},0</coordinates></Point></Placemark>')
    out.append('</Folder>')

# hikes by area
HAVE_LINES = any(r.get('l') for r in osm.values())
found = lines = 0
out.append('<Folder><name>Hikes by area</name><description>Green hiker = fine with the kid (≤8 mi, ≤1,500 ft). Red = adults only.</description>')
cent = {}
for p in raw:
    for sn, sc in p["stops"]:
        cent.setdefault(HK.area_for(sn), sc)
for ak, (title, lst) in HK.HIKES.items():
    allh = [(h[0], h[1], h[2], h[3], h[4]) for h in lst] + [(h[0], h[1], h[2], h[3], h[4]) for h in HK.EXTRA.get(ak, []) if h[1]]
    seen = set()
    out.append(f'<Folder><name>{E(title)}</name>')
    for n, mi, ft, diff, note in allh:
        if n in seen: continue
        seen.add(n)
        kid = mi <= 8 and (ft or 0) <= 1500
        r = osm.get(n, {})
        pt = r.get("d"); ls = [dec(s) for s in r.get("l", [])]
        if not pt and ls: pt = ls[0][0]
        if not pt: continue
        found += 1; lines += bool(ls)
        de, say = HD.D.get(n, ("", ""))
        gm = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{n} {title}")
        desc = (f'<b>{mi} mi round trip' + (f' · {ft:,} ft gain' if ft else '') + f' · {diff}</b> · {"good with the kid" if kid else "adults only"}<br>'
                f'{E(note)}<br><br>{E(de)}' + (f'<br><br><i>What hikers say:</i> {E(say)}' if say else '')
                + ('' if ls or not HAVE_LINES else '<br><br>(No trail line in OpenStreetMap under this name; the pin marks the destination.)')
                + f'<br><br><a href="{gm}">Open in Google Maps</a>')
        geom = f'<Point><coordinates>{pt[0]},{pt[1]},0</coordinates></Point>'
        if ls:
            geom = '<MultiGeometry>' + geom + ''.join(f'<LineString><tessellate>1</tessellate><coordinates>{coords(l)}</coordinates></LineString>' for l in ls) + '</MultiGeometry>'
        out.append(f'<Placemark><name>{E(n)}</name><styleUrl>#{"hikeKid" if kid else "hikeAdult"}</styleUrl>'
                   f'<description><![CDATA[{desc}]]></description>{geom}</Placemark>')
    out.append('</Folder>')
out.append('</Folder></Document></kml>')
kml = "\n".join(out)
open("Van loops from Milpitas.kml", "w").write(kml)
with zipfile.ZipFile("Van loops from Milpitas.kmz", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("doc.kml", kml)
print("hikes placed", found, "with lines", lines, "size", len(kml))
