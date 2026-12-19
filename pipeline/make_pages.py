"""Static, indexable pages for Loops: one per campground and per trip, index pages, about/privacy/terms/credits,
sitemap.xml and robots.txt. Reads the built site's data block so pages always match the planner.
Run after build_page.py:  python3 make_pages.py [out_dir]"""
import json, re, sys, os, html, datetime, unicodedata

from repo_path import REPO as _REPO
OUT = sys.argv[1] if len(sys.argv) > 1 else _REPO
BASE = "https://teamfantasygriefers-beep.github.io/Van-Loops/"   # change when the custom domain is live
NAME = "Loops"
TODAY = datetime.date.today().isoformat()
CONTACT = "https://github.com/teamfantasygriefers-beep/van-loops/issues"

h = open("site_index.html").read()
a = h.index('<script id="data" type="application/json">') + 42
D = json.loads(h[a:h.index("</script>", a)].replace("<\\/", "</"))
# the site loads part of its data after the first screen (data/more-*.json): merge it back in
if os.path.exists("site_more.json"):
    D.update({k: v for k, v in json.load(open("site_more.json")).items() if k not in D or not D[k]})
PH = json.load(open("photos.json"))
E = lambda s: html.escape(str(s or ""), quote=True)

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:70]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link href="https://fonts.googleapis.com/css2?family=Overpass:wght@400;600;800&family=Zilla+Slab:wght@600;700&display=swap" rel="stylesheet">')

def page(path, title, desc, body, depth, ld=None):
    up = "../" * depth
    nav = (f'<header class="top"><a class="brand" href="{up}">{NAME}</a><nav aria-label="Main"><a href="{up}">Planner</a>'
           f'<a href="{up}trips/">Trips</a><a href="{up}camps/">Campgrounds</a><a href="{up}help/">Help</a><a href="{up}about/">About</a></nav></header>')
    foot = (f'<footer><nav aria-label="Site"><a href="{up}help/">Help</a> · <a href="{up}about/">About</a> · <a href="{up}privacy/">Privacy</a> · '
            f'<a href="{up}terms/">Terms</a> · <a href="{up}credits/">Credits</a></nav>'
            f'<p>Campground details change. Check the official booking site before you go.</p></footer>')
    doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{BASE}{path}">'
           f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website">'
           f'<link rel="icon" href="{up}icon-192.png"><link rel="manifest" href="{up}manifest.webmanifest">{FONTS}'
           f'<link rel="stylesheet" href="{up}assets/pages.css">'
           + (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else "")
           + f'</head><body>{nav}<main>{body}</main>{foot}</body></html>')
    p = os.path.join(OUT, path)
    os.makedirs(p, exist_ok=True)
    open(os.path.join(p, "index.html"), "w").write(doc)
    SITEMAP.append(path)

SITEMAP = [""]
CSS = """:root{--bg:#211810;--card:#32251a;--ink:#f3e6c0;--soft:#cdb98c;--amb:#eab04a;--line:#5d4630;--pine:#2c4733}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Overpass,system-ui,sans-serif}
a{color:var(--amb)}h1,h2,h3,.brand{font-family:"Zilla Slab",Georgia,serif}
.top{display:flex;align-items:center;gap:18px;flex-wrap:wrap;padding:12px 20px;background:var(--pine);border-bottom:3px solid var(--amb)}
.brand{font-size:28px;font-weight:700;color:var(--ink);text-decoration:none}.top nav{display:flex;gap:16px;flex-wrap:wrap}.top nav a{color:var(--ink);text-decoration:none;font-weight:600}
main{max-width:920px;margin:0 auto;padding:20px}h1{font-size:34px;line-height:1.15;margin:12px 0 6px}h2{margin:28px 0 8px;font-size:24px;border-bottom:1px solid var(--line);padding-bottom:4px}
.lead{font-size:18px;color:var(--soft)}.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:12px 0}
.best{border-left:5px solid var(--amb)}.cta{display:inline-block;background:var(--amb);color:#211810;font-weight:800;padding:9px 16px;border-radius:8px;text-decoration:none;margin:6px 8px 6px 0}
.cta.alt{background:transparent;color:var(--amb);border:2px solid var(--amb)}ul{padding-left:20px}li{margin:4px 0}.soft{color:var(--soft);font-size:14px}
figure{margin:12px 0}figure img{width:100%;max-height:420px;object-fit:cover;border-radius:10px}figcaption{font-size:12px;color:var(--soft)}
table{border-collapse:collapse;width:100%;font-size:15px}td,th{overflow-wrap:anywhere}@media(max-width:600px){table{display:block;overflow-x:auto}}td,th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}.grid .card{margin:0}
footer{max-width:920px;margin:30px auto;padding:16px 20px;border-top:1px solid var(--line);color:var(--soft);font-size:14px;text-align:center}
details.card summary{cursor:pointer}details.card p{margin:8px 0 0}
@media(max-width:600px){h1{font-size:28px}main{padding:14px}.top{gap:10px;padding:10px 14px}.brand{font-size:24px}.top nav{gap:11px;font-size:14.5px}}"""
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
open(os.path.join(OUT, "assets", "pages.css"), "w").write(CSS)

# ---------- lookups
plans = D["plans"]
pslug = {p["key"]: slug(p["name"]) for p in plans}
leg_to = {}
for p in plans:
    for i, g in enumerate(p["legs"]):
        if g["to"] != "Home" and g.get("camp"):
            leg_to.setdefault(g["to"], (p, i, g))
stop_ll = {}
for p in plans:
    for n, ll in zip(p.get("stops") or [], p.get("stopsLL") or []):
        if isinstance(n, str): stop_ll.setdefault(n, ll)
for p in plans:
    for g, ll in zip(p["legs"], (p.get("stopsLL") or [])[1:]):
        stop_ll.setdefault(g["to"], ll)
TT, HI, FI, FT = D["TT"], D["HI"], D["FI"], D["FT"]
used = set()
def camp_slug(c):
    s = slug(c["name"]); s = s if s not in used else slug(c["name"] + " " + c["area"]); used.add(s); return s
camps = sorted(D["camps"], key=lambda c: (c["area"], c["name"]))
CS = {c["id"]: camp_slug(c) for c in camps}

def photo(key, up):
    v = PH.get(key)
    if not v or not v.get("thumb"): return ""
    return (f'<figure><img src="{E(v["thumb"])}" alt="{E(v.get("title",""))}" loading="lazy"><figcaption>{E(v.get("title",""))}. Photo: '
            f'{E(v.get("by") or "unknown")}, {E(v.get("lic",""))}, <a href="{E(v.get("page",""))}">Wikimedia Commons</a></figcaption></figure>')

def kind_name(k):
    return {"rg": "Recreation.gov", "rc": "ReserveCalifornia", "x": "Official booking site"}.get(k, "Booking site")

# ---------- campground pages
for c in camps:
    s = CS[c["id"]]; stop = c.get("stop") or ""; up = "../../"
    pl = [p for p in plans if p["key"] in (c.get("plans") or [])]
    leg = leg_to.get(stop)
    body = [f'<p class="soft"><a href="../../camps/">Campgrounds</a> › {E(c["area"])}</p><h1>{E(c["name"])}</h1>',
            f'<p class="lead">{E(c["area"])}{" · near " + E(stop) if stop and stop != c["name"] else ""}</p>', photo("s|" + stop, up)]
    if leg: body.append(f'<p>{E(leg[2]["camp"])}</p>')
    body.append(f'<p><a class="cta" href="{E(c["url"])}" rel="nofollow">Check availability on {kind_name(c["kind"])}</a>'
                + (f'<a class="cta alt" href="{up}#plan-{pl[0]["key"].lower()}">Open in the planner</a>' if pl else "") + "</p>")
    if c.get("best"):
        body.append('<h2>Best sites to book</h2>' + "".join(f'<div class="card best"><b>★ {E(b["sites"])}</b><br>{E(b["why"])}</div>' for b in c["best"]))
        body.append('<p class="soft">Picked from camper reviews and site photos. Set an alert in the planner to hear when one of these opens up.</p>')
    if leg and leg[2].get("hk"):
        L = leg[2]["hk"]["list"]
        body.append("<h2>Hikes and walks nearby</h2><ul>" + "".join(
            f'<li><b>{E(x["n"])}</b>{f" · {x[chr(109)+chr(105)]} mi" if x.get("mi") else ""}{f" · {x[chr(102)+chr(116)]} ft gain" if x.get("ft") else ""}{" · good with kids" if x.get("kid") else ""}<br><span class="soft">{E(x.get("note"))}</span></li>' for x in L) + "</ul>")
    tt = [TT["T"][i] + [mi] for i, mi in (TT["S"].get(stop) or [])][:14]
    if tt:
        body.append("<h2>Things to do</h2><ul>" + "".join(
            f'<li><b>{f"<a href={chr(34)}{E(t[4])}{chr(34)}>{E(t[0])}</a>" if t[4] else E(t[0])}</b> <span class="soft">· {t[8]} mi</span><br><span class="soft">{E(t[2][:220])}</span></li>' for t in tt) + "</ul>")
    hi = (HI["S"].get(stop) or [])[:8]
    if hi:
        body.append("<h2>History nearby</h2><ul>" + "".join(
            f'<li><a href="https://en.wikipedia.org/wiki/{E(HI["T"][i][2].replace(" ", "_"))}">{E(HI["T"][i][0])}</a> <span class="soft">· {round(km * 0.62)} mi</span></li>' for i, km in hi) + "</ul>")
    sp = FI["S"].get(stop) or []
    if sp:
        body.append("<h2>Fishing</h2><p>" + ", ".join(E(x[0]) for x in sp) + '.</p><p class="soft">From iNaturalist sightings nearby. Check state fishing rules and licenses.</p>')
    ft = [FT["T"][i] for i in (FT["S"].get(stop) or [])][:5]
    if ft:
        body.append("<h2>What campers say</h2><ul>" + "".join(f'<li>{E(t[0])} <span class="soft">(<a href="{E(t[3])}" rel="nofollow">{E(t[2])}</a>, {t[1]})</span></li>' for t in ft) + "</ul>")
    if pl:
        body.append("<h2>Trips that stay here</h2><ul>" + "".join(f'<li><a href="{up}trip/{pslug[p["key"]]}/">{E(p["name"])}</a> · {E(p["nights"])}</li>' for p in pl) + "</ul>")
    ld = {"@context": "https://schema.org", "@type": "Campground", "name": c["name"], "url": BASE + f"camp/{s}/",
          "containedInPlace": {"@type": "Place", "name": c["area"]}, "sameAs": c["url"]}
    if stop in stop_ll: ld["geo"] = {"@type": "GeoCoordinates", "longitude": stop_ll[stop][0], "latitude": stop_ll[stop][1]}
    best = f' Best sites: {c["best"][0]["sites"]}.' if c.get("best") else ""
    desc = f'{c["name"]} in {c["area"]}: booking link,{best} nearby hikes, things to do, history and fishing.'
    page(f"camp/{s}/", f'{c["name"]}: best campsites and things to do | {NAME}', desc[:300], "".join(body), 2, ld)

# ---------- trip pages
for p in plans:
    s = pslug[p["key"]]; up = "../../"
    rows = "".join(f'<tr><td>{E(g.get("days"))}</td><td><b>{E(g["frm"])} → {E(g["to"])}</b><br><span class="soft">{E(g.get("route"))}</span></td><td>{E(g.get("drive"))}</td></tr>' for g in p["legs"])
    stays = []
    for g in p["legs"]:
        if g["to"] == "Home" or not g.get("camp"): continue
        cs = [c for c in camps if c.get("stop") == g["to"]]
        links = " · ".join(f'<a href="{up}camp/{CS[c["id"]]}/">{E(c["name"])}</a>' for c in cs)
        hk = ", ".join(E(x["n"]) for x in (g.get("hk") or {}).get("list", [])[:4])
        stays.append(f'<div class="card"><h3>{E(g["to"])} <span class="soft">· {E(g.get("days"))}</span></h3><p>{E(g["camp"])}</p>'
                     + (f"<p>Campgrounds: {links}</p>" if links else "") + (f'<p class="soft">Easy hikes: {hk}</p>' if hk else "") + "</div>")
    season = p.get("season") or {}
    seas = "".join(f'<li><b>{E(k.capitalize())}:</b> {"★" * v[0]} {E(v[1])}</li>' for k, v in season.items() if isinstance(v, list)) if isinstance(season, dict) else ""
    body = (f'<p class="soft"><a href="../../trips/">Trips</a></p><h1>{E(p["name"])}</h1><p class="lead">{E(p.get("tag"))}</p>'
            f'<p><b>{E(p["nights"])}</b> · Best: {E(p.get("month"))}</p><p>{E(p.get("why"))}</p>'
            f'<p><a class="cta" href="{up}#plan-{p["key"].lower()}">Plan this trip day by day</a></p>'
            f'<h2>Route</h2><table><thead><tr><th>When</th><th>Drive</th><th>Time</th></tr></thead><tbody>{rows}</tbody></table>'
            + ("<h2>Where you'll stay</h2>" + "".join(stays) if stays else "")
            + (f"<h2>When to go</h2><ul>{seas}</ul>" if seas else "")
            + (f"<h2>{E(p.get('forumTitle') or 'Good to know')}</h2><ul>" + "".join(f"<li>{E(x)}</li>" for x in (p.get("forum") or [])) + "</ul>" if p.get("forum") else ""))
    ld = {"@context": "https://schema.org", "@type": "TouristTrip", "name": p["name"], "description": p.get("why", "")[:300],
          "itinerary": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["to"]} for i, g in enumerate(p["legs"])]}}
    page(f"trip/{s}/", f'{p["name"]}: {p["nights"]} road trip | {NAME}', f'{p["name"]} ({p["nights"]}): {p.get("tag","")}. Route, campgrounds to book, best sites and easy hikes.'[:300], body, 2, ld)

# ---------- indexes
areas = {}
for c in camps: areas.setdefault(c["area"], []).append(c)
body = f'<h1>Campgrounds</h1><p class="lead">{len(camps)} campgrounds on {NAME} trips, with booking links, the best sites to ask for, and what to do nearby.</p>'
for ar in sorted(areas):
    body += f'<h2>{E(ar)}</h2><ul>' + "".join(f'<li><a href="{CS[c["id"]]}/">{E(c["name"])}</a>{" ★" if c.get("best") else ""}</li>' for c in areas[ar]) + "</ul>"
body = body.replace('href="', 'href="../camp/').replace('href="../camp/../', 'href="../')
page("camps/", f"Campgrounds and the best sites to book | {NAME}", "Campgrounds across the US and Canada with booking links, best-site picks, hikes and things to do.", body, 1)
groups = {}
for p in plans: groups.setdefault(p.get("group") or "other", []).append(p)
GN = {"weekend": "Weekend getaways", "scrapes": "From the forums", "sierra": "Sierra Nevada", "east": "East Coast"}
body = f'<h1>Road trips</h1><p class="lead">{len(plans)} campground road trips, from Friday-to-Sunday escapes to every state.</p>'
for gk, ps in groups.items():
    body += f'<h2>{E(GN.get(gk, gk.capitalize()))}</h2><div class="grid">' + "".join(
        f'<div class="card"><h3><a href="../trip/{pslug[p["key"]]}/">{E(p["name"])}</a></h3><p class="soft">{E(p["nights"])}</p><p>{E(p.get("tag"))}</p></div>' for p in ps) + "</div>"
page("trips/", f"Campground road trips | {NAME}", "Campground road trips with routes, the best sites to book, kid-friendly hikes and day-by-day plans.", body, 1)

# ---------- about / privacy / terms / credits
page("about/", f"About {NAME}", f"{NAME} plans road trips around campsites: which sites to book, alerts when sold-out campgrounds open, and day-by-day plans.",
     f"""<h1>About {NAME}</h1><p class="lead">Road trip apps get you to the campground. {NAME} helps with what comes next: getting a site, picking the right one, and planning the days.</p>
<h2>What it does</h2><ul><li><b>Which site to book.</b> Best-site picks at each campground, drawn from camper reviews and forums.</li>
<li><b>Getting a site.</b> Favorite a trip and get an email when a sold-out campground has an opening for your dates.</li>
<li><b>The days, not just the drive.</b> Arrival times from real drive times, kid-friendly hikes, meals (cook or eat out), history and food along the way.</li>
<li><b>Built for small rigs and families.</b> Drives kept to about 7 hours, two-night minimum stops, toddler-friendly picks.</li></ul>
<h2>Free</h2><p>Planning, saved trips and unlimited stops are free.</p>
<h2>Contact</h2><p>Found something wrong, or a campground we should add? <a href="{CONTACT}">Tell us here</a>.</p>""", 1)

# one-click unsubscribe from alert emails (not in the sitemap)
UNSUB_JS = """<script>(function(){var C={url:'https://fjkhizwixkxrczdmjltn.supabase.co',key:'sb_publishable_pLFxCYhM5xBmDQ2zy7tkMw_qn1_uVgq'};
var out=document.getElementById('us'),t=new URLSearchParams(location.search).get('t')||'';
function say(h){out.innerHTML=h;}
if(!/^[0-9a-f-]{36}$/i.test(t)){say('This link is missing its code. Open the link from your alert email again, or pause the watch in <a href="../#favs">Favorites and alerts</a>.');return;}
fetch(C.url+'/rest/v1/rpc/unsubscribe',{method:'POST',headers:{apikey:C.key,'Content-Type':'application/json'},body:JSON.stringify({token:t})})
.then(function(r){return r.json();}).then(function(v){
 if(v==='stopped')say('<b>Done.</b> You won\u2019t get more emails for that watch. Your other watches are unchanged. To start it again, sign in and resume it in <a href="../#favs">Favorites and alerts</a>.');
 else if(v==='already_stopped')say('Alerts for that watch were already stopped. Nothing else to do.');
 else say('We couldn\u2019t find that watch. It may have been removed already. You can manage your watches in <a href="../#favs">Favorites and alerts</a>.');
}).catch(function(){say('Something went wrong reaching the server. Try the link again in a minute, or pause the watch in <a href="../#favs">Favorites and alerts</a>.');});
})();</script>"""
page("unsubscribe/", f"Stop alerts | {NAME}", "Stop availability alert emails for one watch.",
     '<h1>Stop alerts</h1><p id="us" role="status">Stopping alerts for this watch…</p>' + UNSUB_JS, 1)
SITEMAP.remove("unsubscribe/")

page("privacy/", f"Privacy | {NAME}", f"How {NAME} handles your information.",
     f"""<h1>Privacy</h1><p class="soft">Last updated {TODAY}</p>
<p>{NAME} is built to work without an account. This page explains what is stored and where.</p>
<h2>Stored on your device</h2><p>Your trip settings, saved trips, itinerary edits, food and hike preferences and starting point are kept in your browser's local storage. They stay on your device. Clearing your browser data removes them.</p>
<h2>Optional account</h2><p>You can sign in with Google, GitHub or an emailed link to sync your trips across devices. Signing in stores your email address, your saved trips, favorite campgrounds, campsite watches and a few settings (rig length, starting point, food and hike preferences) in our database, hosted by Supabase in the United States. Each account can only read its own data; a trip is visible to others only if you share its link. To delete your account and everything in it, <a href="{CONTACT}">contact us</a>.</p>
<h2>Availability alerts</h2><p>If you watch a campground or a trip while signed in, we store the watch with your account: the campgrounds, the dates, the site numbers to prefer and whether to email you. About once an hour an automated check reads public availability from Recreation.gov for those campgrounds (it never books or signs in anywhere) and keeps a short record of which sites were open, so it only emails you about sites that newly open, at most once every 6 hours per watch. Alert emails go to your account email address and are sent through our email provider (Resend). Every alert email has a one-click link to stop alerts for that watch, and you can pause or remove watches in Favorites and alerts at any time. On the claude.ai version of Loops, watches are kept in that page's own storage and alert emails are sent from the page owner's Gmail. You can ask us to delete your information at any time.</p>
<h2>Services the page connects to</h2><p>To draw maps, photos and routes, your browser loads content from other services, which see your IP address the way any website does:</p>
<ul><li>Map imagery and topo maps: Esri (ArcGIS)</li><li>Map library: jsDelivr</li><li>Fonts: Google Fonts</li><li>Photos: Wikimedia Commons</li>
<li>Sign-in, sync and alert storage, only if you create an account: Supabase</li><li>Alert emails: Resend</li><li>Routes and place search when you build a route or set a starting point: OSRM (project-osrm.org) and Nominatim (OpenStreetMap)</li></ul>
<p>Links to booking sites, forums, Wikipedia and restaurants take you to those sites, under their own privacy policies.</p>
<h2>No selling, no ad tracking</h2><p>We don't sell personal information and don't use advertising trackers. If we add analytics, we'll use a privacy-friendly tool without cross-site tracking and update this page.</p>
<h2>Children</h2><p>{NAME} is meant for adults planning trips and doesn't knowingly collect information from children under 13.</p>
<h2>Changes and contact</h2><p>We'll post changes here with a new date. Questions or deletion requests: <a href="{CONTACT}">contact us</a>.</p>""", 1)

page("terms/", f"Terms of use | {NAME}", f"Terms for using {NAME}.",
     f"""<h1>Terms of use</h1><p class="soft">Last updated {TODAY}</p>
<p>By using {NAME} you agree to these terms.</p>
<h2>Planning help, not a guarantee</h2><p>Campground details, booking windows, prices, hours, road conditions, closures, fire restrictions and site picks change and can be wrong. Always confirm with the campground or the official booking site, and check current conditions and closures before you travel. Drive times are estimates.</p>
<h2>Bookings happen elsewhere</h2><p>{NAME} doesn't take reservations or payments. Bookings are made on the parks' own sites (such as Recreation.gov or state park systems) under their terms. Availability alerts are best effort: we can't promise a site will still be free when you get the email, or that every opening will be caught.</p>
<h2>Your safety</h2><p>Outdoor travel has risks. Hike difficulty, kid-friendliness and fishing notes are general guidance. You're responsible for your own judgment, your group's safety, permits and following park rules.</p>
<h2>Fair use of the service</h2><p>Don't misuse {NAME}: no scraping it at scale, no automated alert sign-ups, and no attempts to disrupt it.</p>
<h2>Content from others</h2><p>Some text, photos and data come from other people and projects, credited on the <a href="../credits/">Credits</a> page under their licenses. Forum tips are short summaries with links to the original threads.</p>
<h2>No warranty</h2><p>{NAME} is provided as is. To the extent the law allows, we aren't liable for losses from using it, including missed or lost reservations.</p>
<h2>Affiliate links</h2><p>We don't use affiliate links today. If we add them, we'll label them and say so here.</p>
<h2>Changes and contact</h2><p>We may update these terms and will post the new date here. <a href="{CONTACT}">Contact us</a>.</p>""", 1)

# credits: list every photo with its author and license
seen = set(); rows = []
for k, v in sorted(PH.items(), key=lambda kv: kv[1].get("title", "")):
    if not v.get("page") or v["page"] in seen: continue
    seen.add(v["page"])
    rows.append(f'<tr><td>{E(v.get("title"))}</td><td>{E(v.get("by") or "unknown")}</td><td>{E(v.get("lic"))}</td><td><a href="{E(v["page"])}">file</a></td></tr>')
page("credits/", f"Credits and sources | {NAME}", f"Data, maps and photo credits for {NAME}.",
     f"""<h1>Credits and sources</h1><p>{NAME} is built on open data and the work of many people. Thank you.</p>
<h2>Maps and routes</h2><ul><li>Road and trail data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>, available under the Open Database License (ODbL).</li>
<li>Routes and drive times: <a href="https://project-osrm.org/">OSRM</a>, using OpenStreetMap data. Place search: <a href="https://nominatim.org/">Nominatim</a>.</li>
<li>Satellite imagery and topo maps: Esri, Maxar, Earthstar Geographics and the GIS user community.</li>
<li>Terrain: Mapzen terrain tiles via AWS Open Data. Map rendering: <a href="https://maplibre.org/">MapLibre GL JS</a> (BSD license).</li></ul>
<h2>Places and facts</h2><ul><li>Place facts and heritage listings: <a href="https://www.wikidata.org/">Wikidata</a> (CC0).</li>
<li>Short descriptions from <a href="https://en.wikipedia.org/">Wikipedia</a> articles, used under <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>; each one links to its article.</li>
<li>Park activities: U.S. National Park Service (public domain).</li>
<li>Fish sightings: <a href="https://www.inaturalist.org/">iNaturalist</a> research-grade observations.</li>
<li>Campground and booking details: Recreation.gov, ReserveCalifornia, state and provincial park systems, and Parks Canada, linked on each campground.</li>
<li>Camper tips: short summaries of threads on van and RV forums (iRV2, ProMaster Forum, Expedition Portal, Van Living Forum and others), each linked to its source.</li>
<li>Restaurant picks: our own research plus MICHELIN Guide and critics' lists, linked to the original pages. Restaurant names and guide marks belong to their owners.</li></ul>
<h2>Photos</h2><p>Photos come from Wikimedia Commons, used under the license listed for each one.</p>
<table><thead><tr><th>Subject</th><th>Author</th><th>License</th><th>Source</th></tr></thead><tbody>{''.join(rows)}</tbody></table>""", 1)


# ---------- getting-started help / FAQ
from help_faq import FAQ
hb = f'<h1>Getting started on the road</h1><p class="lead">Answers to the questions people ask before their first long trip, drawn from thousands of van, RV and overland travelers\' reports.</p><nav class="card" aria-label="Topics">' + " · ".join(f'<a href="#{slug(t)}">{E(t)}</a>' for t, _ in FAQ) + "</nav>"
ldq = []
for t, qs in FAQ:
    hb += f'<h2 id="{slug(t)}">{E(t)}</h2>' + "".join(f'<details class="card"><summary><b>{E(q)}</b></summary><p>{E(a)}</p></details>' for q, a in qs)
    ldq += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]
hb += f'<p class="soft">Still stuck? <a href="{CONTACT}">Ask us</a>.</p>'
page("help/", f"Getting started: road trip and camping FAQ | {NAME}", "How far to drive each day, booking sold-out campgrounds, free camping, water and dumps, safety, kids and more.", hb, 1, {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ldq})

# ---------- sitemap + robots
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
     + "".join(f"<url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in SITEMAP) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
print("pages", len(SITEMAP), "camps", len(camps), "trips", len(plans), "photo credits", len(rows))
