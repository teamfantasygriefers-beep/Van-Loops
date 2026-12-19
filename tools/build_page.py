import re
import json, math, html
import make_maps2 as M  # reuses route geometry (re-renders PNGs as a side effect)
import plans_jk as JK
JK.install()
import plans_sierra as SI
SI.install()
import plans_weekend as WK
WK.install()
import plans_scrapes as SC
SC.install()
import plans_teton as TZ
TZ.install()
import plans_rockies as RK
RK.install()
import plans_east as EA
EA.install()
import plans_local as PL
PL.install()
import plans_falls as WFP
WFP.install()
import plans_oregon as ORP
ORP.install()
import book as BK
import os
ROAD = json.load(open('road.json')) if os.path.exists('road.json') else {}
def _dec(t):
    i=la=lo=0; o=[]
    while i<len(t):
        v=[]
        for _ in (0,1):
            r=sh=0
            while True:
                b=ord(t[i])-63; i+=1; r|=(b&31)<<sh; sh+=5
                if b<32: break
            v.append(~(r>>1) if r&1 else r>>1)
        la+=v[0]; lo+=v[1]; o.append((lo/1e5,la/1e5))
    return o
def road_route(p):
    legs = ROAD.get(p['key'])
    if not legs or len(legs) != len(p['stops']) + 1: return p['route']
    H0 = tuple(p.get('home') or M.HOME)
    ends = [tuple(s[1]) for s in p['stops']] + [H0]
    out = [H0]
    for t, e in zip(legs, ends): out += despur(_dec(t))[1:-1] + [e]
    return out
def despur(p):
    # remove out-and-back detours caused by via points snapping to side roads
    def dk(a, b): return math.hypot((a[0]-b[0])*math.cos(math.radians(a[1]))*111.2, (a[1]-b[1])*111.2)
    changed = True
    while changed:
        changed = False
        cum = [0]
        for a, b in zip(p, p[1:]): cum.append(cum[-1] + dk(a, b))
        for i in range(len(p)):
            for j in range(len(p) - 1, i + 4, -1):
                if 2 < cum[j] - cum[i] < 60 and dk(p[i], p[j]) < 0.15:
                    p = p[:i + 1] + p[j + 1:]; changed = True; break
            if changed: break
    return p

K = math.cos(math.radians(38.5))
LON0, LAT1, S = -124.7, 42.2, 100.0
def xy(lon, lat): return [round((lon - LON0) * K * S, 1), round((LAT1 - lat) * S, 1)]

# state outlines -> svg paths
paths = []
for f in M.states["features"]:
    g = f["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    d = ""
    for poly in polys:
        pts = [xy(x, y) for x, y in poly[0]]
        d += "M" + "L".join(f"{a},{b}" for a, b in pts) + "Z"
    paths.append({"name": f["properties"]["name"], "d": d})

NPATHS = []
for f in json.load(open("states_simple.json")):
    d = "".join("M" + "L".join(f"{a},{b}" for a, b in (xy(x, y) for x, y in ring)) + "Z" for ring in f["rings"])
    NPATHS.append({"name": f["name"], "d": d})

def split(route, stops):
    legs, start = [], 0
    for s in stops:
        i = next(j for j in range(start + 1, len(route)) if abs(route[j][0] - s[0]) < 1e-6 and abs(route[j][1] - s[1]) < 1e-6)
        legs.append(route[start:i + 1]); start = i
    legs.append(route[start:])
    out = []
    for leg in legs:
        pts = [xy(*p) for p in leg]; ded = [pts[0]]
        for q in pts[1:]:
            if abs(q[0] - ded[-1][0]) + abs(q[1] - ded[-1][1]) >= 0.6: ded.append(q)
        if ded[-1] != pts[-1]: ded.append(pts[-1])
        out.append(ded)
    return out

HOME = M.HOME
HOPE = (-119.92, 38.73); JUNE = (-119.05, 37.80); MAMMOTH = (-118.90, 37.65); LONE = (-118.06, 36.61)
LODGE = (-118.73, 36.60); CEDAR = (-118.67, 36.79); TUOL = (-119.36, 37.87)

def leg(days, frm, to, drive, route, way, camp, todo, hikes, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo, hikes=hikes, note=note)

PLANS = [
 dict(key="A", name="North loop", tag="Redwoods · Shasta · Lassen · Hope Valley", nights="8–10 nights", month="Late June",
      tioga=False, color="#c2502e", route=M.PLAN_A,
      stops=[("Burlington", (-123.91, 40.31)), ("Gold Bluffs / Elk Prairie", (-124.02, 41.36)), ("Fowlers", (-122.02, 41.24)),
             ("Butte Lake", (-121.30, 40.56)), ("Hope Valley", HOPE)],
      why="The safest bet for late June: no stop depends on Tioga, the coast is cool, and every campground is on pavement or graded gravel.",
      forum=["Good Sam forum: skip Hwy 36 (Fortuna–Red Bluff) in an RV; it's narrow and curvy. Use 299.",
             "Sportsmobile forum: Butte Lake Road is about 6 miles of washboard dirt and gravel. Slow, but fine in a 2WD van.",
             "Airstream forum: a member found a free, quiet creekside dispersed site near Butte Lake.",
             "Good Sam forum: stop at Subway Cave in Old Station on the way to Butte Lake.",
             "Sprinter-Source (VikingTdi, family trip): Burlington was fantastic; a high-roof van took only one minor branch scrape on the road to Gold Bluffs, but Gold Bluffs parking spurs are tight.",
             "Sprinter-Source (aksotar): Jedediah Smith SP has spread-out sites and hot showers, and Howland Hill Road is a must-drive. Castle Crags SP is a good I-5 stop on day 5."],
      legs=[
        leg("Days 1–2", "Home", "Burlington", "4.5 hr · ~255 mi", "680 → I-80 → 37 → 101 north → Avenue of the Giants",
            "Breakfast at Costeaux in Healdsburg (from your saved places)", "Burlington, Humboldt Redwoods SP · ReserveCalifornia, 6 months ahead · water, pay showers",
            ["Visitor center next door", "Eel River gravel bars"], ["Founders Grove 0.5 mi", "Rockefeller Loop 0.6 mi", "Drury-Chaney 2.3 mi"],
            "Backup: Van Duzen County Park (Swimmers Delight) on Hwy 36, also from your saved places."),
        leg("Days 3–4", "Burlington", "Gold Bluffs / Elk Prairie", "1.5–2 hr · ~85 mi", "101 north through Eureka and Arcata",
            "Trinidad for lunch", "Gold Bluffs Beach (6 mi unpaved road, vehicles ≤24 ft long, 8 ft wide) or Elk Prairie (paved, showers)",
            ["Elk in the meadow", "Beach time at Gold Bluffs"], ["Fern Canyon 1.2 mi (carrier only, wet feet)", "Prairie Creek & Foothill loop 2.4 mi", "Big Tree via Cathedral Trees 2.9 mi"],
            "Camping at Gold Bluffs gets you to Fern Canyon without the summer day-use permit."),
        leg("Days 5–6", "Gold Bluffs / Elk Prairie", "Fowlers", "5 hr · ~250 mi", "101 south → Hwy 299 east → Redding → I-5 north → Hwy 89 to McCloud",
            "Lunch in Redding; Shasta views from I-5", "Fowlers Campground, McCloud River · Recreation.gov · water, vault toilets",
            ["Lake Siskiyou beach", "Drive toward Bunny Flat for Mt. Shasta views"], ["Lower → Middle McCloud Falls (approx. 3 mi round trip)", "Castle Lake → Heart Lake (approx. 2.5 mi)"],
            "Longest day of the loop. 299 is curvy; plan a midday stop."),
        leg("Days 7–8", "Fowlers", "Butte Lake", "2 hr · ~90 mi", "Hwy 89 south → Burney Falls → Hwy 44 → 6 mi gravel Butte Lake Rd",
            "Burney Falls overlook (Mon–Thu avoids summer day-use reservations); Subway Cave", "Butte Lake, Lassen NP · Recreation.gov · water, toilets, no showers",
            ["Butte Lake shore", "Day trip to Manzanita Lake (store, flat loop)"], ["Manzanita Lake loop 1.8 mi", "Cinder Cone approx. 4 mi, steep loose finish", "Kings Creek Falls approx. 2.5 mi"],
            "Butte Lake is reached from Hwy 44, so it works even if Lassen's main park road opens late."),
        leg("Days 9–10", "Butte Lake", "Hope Valley", "4–4.5 hr · ~210 mi", "Hwy 44 → Susanville → US 395 → Reno → Carson City → Hwy 88",
            "Lunch in Susanville or Reno", "Hope Valley, Carson Pass · Recreation.gov, about 28 sites · water, vault toilets",
            ["West Fork Carson River", "Grover Hot Springs", "A South Lake Tahoe beach day"], ["Carson Pass → Frog Lake / Winnemucca Lake (about 5 mi round trip to Winnemucca)", "Meiss Meadows approx. 2.5 mi"]),
        leg("Day 11", "Hope Valley", "Home", "4 hr · ~190 mi", "Hwy 88 west over Carson Pass → Jackson → Stockton → 205/680",
            "Kirkwood, Silver Lake, Jackson", "Home", [], [])]),
 dict(key="B", name="Sierra loop", tag="Tuolumne · Mono Lake · Hope Valley · Tahoe", nights="6–8 nights", month="Mid-August",
      tioga=True, color="#6f5fb3", route=M.PLAN_B,
      stops=[("Tuolumne Meadows", TUOL), ("Oh! Ridge / Lundy", JUNE), ("Hope Valley", HOPE), ("Fallen Leaf", (-120.05, 38.93))],
      why="Short drives and high country, but it hinges on Tioga Pass. Tioga opened as late as July 22 in 2023, so plan it for August.",
      forum=["High Sierra Topix: late June has the lowest smoke odds but heavy mosquitoes; by August the bugs are gone but smoke risk climbs.",
             "Lundy Canyon is first-come only with no drinking water. Reviewers love it; with a toddler, Oh! Ridge (reservable, beach) is the safer pick.",
             "Sprinter-Source: boats get checked and washed for invasive mussels at Fallen Leaf Lake."],
      legs=[
        leg("Days 1–2", "Home", "Tuolumne Meadows", "4.5–5 hr · ~200 mi", "205 → Oakdale → Hwy 120 → Big Oak Flat → Tioga Road",
            "Olmsted Point, Tenaya Lake", "Tuolumne Meadows (8,600 ft) · Recreation.gov · reopened Aug 2025 after renovation",
            ["Tenaya Lake beach", "Walks along the Tuolumne River"], ["Tuolumne Meadows river walks (flat)"],
            "Cold nights at 8,600 ft. Check Yosemite's entry rules in spring 2027."),
        leg("Days 3–4", "Tuolumne Meadows", "Oh! Ridge / Lundy", "1–1.5 hr · ~50 mi", "Tioga Pass → Lee Vining → 395 → June Lake Loop",
            "Mono Lake South Tufa boardwalk", "Oh! Ridge (June Lake) · Recreation.gov · swimming beach · or Lundy Canyon (first-come, $16 cash, no water)",
            ["June Lake beach", "Mono Lake tufa"], ["Parker Lake 3.8 mi round trip", "Lundy Canyon beaver ponds"],
            "Hot Creek (from your saved places) is about 30 minutes south."),
        leg("Days 5–6", "Oh! Ridge / Lundy", "Hope Valley", "2–2.5 hr · ~110 mi", "395 north → Hwy 89 over Monitor Pass → Hwy 88",
            "Bridgeport; optional Bodie (last miles are dirt)", "Hope Valley · Recreation.gov", ["River and meadows", "Grover Hot Springs"],
            ["Carson Pass → Frog Lake / Winnemucca Lake", "Meiss Meadows"]),
        leg("Days 7–8", "Hope Valley", "Fallen Leaf", "45 min", "Hwy 89 over Luther Pass → South Lake Tahoe",
            "", "Fallen Leaf (Recreation.gov), Eagle Point or D.L. Bliss (ReserveCalifornia)", ["Lake beaches", "Taylor Creek visitor center"], [],
            "Wrights Lake (from your Camping spots list) is an alternative off Hwy 50."),
        leg("Day 9", "Fallen Leaf", "Home", "4 hr · ~200 mi", "Hwy 50 → Placerville → Sacramento → I-80 → 680", "", "Home", [], [])]),
 dict(key="C", name="Grand Sierra loop", tag="Hope Valley · the 395 · Lone Pine · Sequoia · Kings Canyon", nights="10–12 nights", month="Late June or mid-August",
      tioga=False, color="#1f7a6d", route=M.PLAN_C,
      stops=[("Hope Valley", HOPE), ("June Lake", JUNE), ("Mammoth (optional)", MAMMOTH), ("Lone Pine", LONE), ("Lodgepole", LODGE), ("Cedar Grove", CEDAR)],
      why="All of the 395 plus Sequoia and Kings Canyon, without betting on Tioga. Crosses the Sierra on Hwy 88/Monitor Pass and comes back over Walker Pass.",
      forum=["Trainerroad forum: one Californian thinks Sequoia, Kings Canyon and Yosemite beat the 395 for scenery. This loop gets both.",
             "Dave's Travel Corner: Hwy 178 is a very good road except for narrow, curvy stretches in the Kern River Canyon near Bakersfield.",
             "Your saved places on this leg: Manzanar, Mobius Arch, Fossil Falls and Hot Creek.",
             "Sprinter-Source (RVguyRV, van group trip): Tahoe → Monitor Pass → June Lake → Mammoth; their new favorite Sierra spot was Rock Creek, south of Mammoth.",
             "Sprinter-Source (Alabama Hills thread): too hot by June for some; some dirt spurs stop long-wheelbase vans. Lone Pine Campground makes a good base.",
             "Sprinter-Source (Sequoia thread): the 22-ft advisory isn't enforced, but drivers are held responsible. Your 148 Transit is about 19.6 ft, so it's a non-issue."],
      legs=[
        leg("Days 1–2", "Home", "Hope Valley", "4 hr · ~190 mi", "680 → 205 → Stockton → Hwy 88 east over Carson Pass",
            "Jackson for lunch", "Hope Valley · Recreation.gov", ["River", "Grover Hot Springs"], ["Carson Pass → Frog Lake / Winnemucca Lake"]),
        leg("Days 3–4", "Hope Valley", "June Lake", "2.5 hr · ~120 mi", "Hwy 89 over Monitor Pass → 395 south → June Lake Loop",
            "Mono Lake South Tufa", "Oh! Ridge · Recreation.gov · swimming beach", ["June Lake beach", "Mono Lake boardwalk"], ["Parker Lake 3.8 mi round trip"]),
        leg("Days 5–6", "June Lake", "Mammoth (optional)", "30 min", "395 south to Mammoth Lakes / Convict Lake",
            "Hot Creek overlook (your Favorites)", "Convict Lake or Lake Mary (8,900 ft, roughly June–Sept) · Recreation.gov",
            ["Devils Postpile", "Convict Lake shore"], ["Convict Lake loop approx. 2.5 mi", "Hot Creek boardwalk (short)"],
            "Skip this stop for the 10-night version."),
        leg("Days 7–8", "Mammoth (optional)", "Lone Pine", "2 hr · ~110 mi", "395 south through Bishop, Big Pine, Independence",
            "Manzanar National Historic Site (your Road trip list)", "Whitney Portal (~8,000 ft, coolest) or Lone Pine Campground (shade) · Alabama Hills sites need a free permit, first-come",
            ["Alabama Hills arches", "Whitney Portal falls and pond"], ["Mobius Arch loop (short)", "Whitney Portal area walks"],
            "The valley floor is hot in summer. Camp high and explore early."),
        leg("Days 9–10", "Lone Pine", "Lodgepole", "~6 hr · ~300 mi (or split at Kernville)", "395 south → Fossil Falls → Hwy 178 over Walker Pass → Lake Isabella → Bakersfield → Hwy 65 → Three Rivers → Generals Hwy",
            "Fossil Falls (your Road trip list); Kernville river park", "Lodgepole, Sequoia NP (~6,700 ft) · Recreation.gov, short booking window",
            ["General Sherman Tree", "Lodgepole Market"], ["Big Trees Trail approx. 1.3 mi boardwalk", "General Sherman approx. 1 mi paved", "Tokopah Falls approx. 3.4 mi"],
            "Over 22 ft? The park doesn't advise the Generals Hwy between Potwisha and Giant Forest; enter on Hwy 180 instead. This is the one day over the 6-hour mark; a night on the Kern River splits it."),
        leg("Days 11–12", "Lodgepole", "Cedar Grove", "2 hr · ~60 mi", "Generals Hwy → Grant Grove → Hwy 180 down into Kings Canyon",
            "General Grant Tree; Junction View", "Sentinel / Moraine / Sheep Creek (Cedar Grove, ~4,600 ft) · Recreation.gov",
            ["River wading", "Roaring River Falls"], ["Zumwalt Meadow loop approx. 1.5 mi", "General Grant Tree approx. 0.5 mi paved"]),
        leg("Day 13", "Cedar Grove", "Home", "~5 hr · ~270 mi", "Hwy 180 → Fresno → Hwy 99/152 over Pacheco Pass → 101", "", "Home", [], [])]),
 dict(key="D", name="Yosemite → 395 → Sequoia", tag="Tuolumne · June Lake · Lone Pine · Sequoia · Kings Canyon", nights="10 nights", month="Mid-August",
      tioga=True, color="#b07a12", route=M.PLAN_D,
      stops=[("Tuolumne Meadows", TUOL), ("June Lake / Mammoth", JUNE), ("Lone Pine", LONE), ("Lodgepole", LODGE), ("Cedar Grove", CEDAR)],
      why="Three national parks and the Eastern Sierra in one loop. Same southern half as Plan C, with Yosemite's Tioga Road instead of Hope Valley.",
      forum=["Fodor's: a classic itinerary exits Yosemite over Tioga and drives about 2 hours 15 minutes south to Lone Pine.",
             "FlyerTalk forum: Yosemite is near impossible for crowds in July; Sequoia and Kings Canyon are better but still busy."],
      legs=[
        leg("Days 1–2", "Home", "Tuolumne Meadows", "4.5–5 hr · ~200 mi", "205 → Oakdale → Hwy 120 → Tioga Road", "Olmsted Point",
            "Tuolumne Meadows · Recreation.gov", ["Tenaya Lake beach"], ["Tuolumne river walks"], "Needs Tioga open. Mid-August is safe."),
        leg("Days 3–4", "Tuolumne Meadows", "June Lake / Mammoth", "1–1.5 hr", "Tioga Pass → Lee Vining → 395 south", "Mono Lake tufa",
            "Oh! Ridge or Convict Lake · Recreation.gov", ["June Lake beach", "Devils Postpile"], ["Parker Lake 3.8 mi", "Convict Lake loop approx. 2.5 mi"]),
        leg("Days 5–6", "June Lake / Mammoth", "Lone Pine", "2 hr", "395 south", "Manzanar", "Whitney Portal or Lone Pine Campground",
            ["Alabama Hills", "Whitney Portal"], ["Mobius Arch loop (short)"]),
        leg("Days 7–8", "Lone Pine", "Lodgepole", "~6 hr (or split at Kernville)", "395 → Hwy 178 Walker Pass → Bakersfield → Three Rivers",
            "Fossil Falls", "Lodgepole, Sequoia NP", ["General Sherman"], ["Big Trees Trail", "Tokopah Falls"], "22-ft advisory on the Generals Hwy; see the Grand Sierra loop."),
        leg("Days 9–10", "Lodgepole", "Cedar Grove", "2 hr", "Generals Hwy → Hwy 180", "Grant Grove", "Sentinel / Moraine",
            ["River wading"], ["Zumwalt Meadow loop"]),
        leg("Day 11", "Cedar Grove", "Home", "~5 hr", "Hwy 180 → Fresno → 152 → 101", "", "Home", [], [])]),
 dict(key="E", name="Sequoia & Kings Canyon", tag="Cedar Grove · Lodgepole", nights="4–5 nights", month="Any summer month",
      tioga=False, color="#2f6db5", route=M.PLAN_E,
      stops=[("Cedar Grove", CEDAR), ("Lodgepole", LODGE)],
      why="The least driving and the fewest moving parts. A good first van trip with a 2-year-old, or a long weekend plus two days.",
      forum=["Fodor's forum: several Bay Area parents report Sequoia/Kings Canyon trips with babies and toddlers going well, especially outside peak weeks.",
             "The Dyrt: Sequoia and Kings Canyon campgrounds often open about 1 month ahead and fill in minutes. Set a reminder."],
      legs=[
        leg("Days 1–2 (or 1–3)", "Home", "Cedar Grove", "~5 hr · ~270 mi (Grant Grove ~4 hr)", "101 → 152 over Pacheco Pass → 99 → Fresno → Hwy 180",
            "General Grant Tree on the way in", "Sentinel / Moraine (Cedar Grove) or Azalea (Grant Grove)", ["River wading", "Roaring River Falls"],
            ["Zumwalt Meadow loop approx. 1.5 mi", "General Grant Tree approx. 0.5 mi"]),
        leg("Days 3–4", "Cedar Grove", "Lodgepole", "2 hr · ~60 mi", "Hwy 180 → Generals Hwy south", "Lost Grove", "Lodgepole · Recreation.gov",
            ["General Sherman", "Giant Forest Museum"], ["Big Trees Trail", "Tokopah Falls"]),
        leg("Day 5", "Lodgepole", "Home", "~5 hr", "Generals Hwy down to Three Rivers → Visalia → 99 → 152 → 101", "Three Rivers for lunch", "Home", [], [],
            "Over 22 ft? Go home the way you came, on Hwy 180.")]),
]

R, RB, L_, LB, LA = ("r", -10), ("r", 22), ("l", -10), ("l", 22), ("l", -14)
LAB = {"A": [R, R, R, RB, R], "B": [LA, R, R, L_], "C": [R, R, RB, R, LB, L_], "D": [L_, R, R, LB, L_], "E": [R, RB]}

SUTTER = ["Sutter Creek: walkable Gold Rush Main Street; Hotel Sutter restaurant for a sit-down lunch", "Jackson: historic downtown next door for a stroll and a coffee"]
WHOA = "Lee Vining: Whoa Nellie Deli in the Mobil station, famous gas-station gourmet with a few veg dishes and a Mono Lake view (open about late April to early October)"
CASA = "Casa de Fruta on Hwy 152: fruit stand, pie, a little train, carousel and playground; the classic toddler leg-stretch"
THREE = "Three Rivers: Buckaroo Diner (river terrace, several vegetarian dishes) or Sierra Subs and Salads (separate vegetarian menu, good for a picnic to go)"
EAT = {
 ("A",0): ["Healdsburg (about 1.5 hr in): cute plaza with a lawn for the kid; Little Saint is fully plant-based; Costeaux bakery is on your saved list"],
 ("A",1): ["Arcata: Wildflower Cafe, all-vegetarian since 1987 (about 9 am to 4 pm, closed Tue), then the town plaza", "Ferndale detour (5 mi off 101): Victorian Main Street, a great stroll; Tuyas for Mexican", "Trinidad: tiny harbor town and beach for a break before the park"],
 ("A",2): ["Arcata: Wildflower Cafe for breakfast before the drive", "Weaverville (halfway on 299): Gold Rush Main Street; Mamma Llama Eatery has vegetarian sandwiches; Joss House State Historic Park", "Redding: Turtle Bay Exploration Park and the Sundial Bridge (bridge is free), a big toddler break", "Mt. Shasta city: Seven Suns (veg wraps, closes 2 pm), Yaks (separate veg menu) or Shri Ram Indian (vegetarian owners)"],
 ("A",3): ["Breakfast in Mt. Shasta city, then pack a picnic: food is sparse until Old Station", "Picnic at Burney Falls; Subway Cave in Old Station"],
 ("A",4): ["Reno midtown: Great Full Gardens, big vegetarian and vegan menu (555 S Virginia St)"],
 ("A",5): SUTTER,
 ("B",0): ["Groveland: Gold Rush-era Main Street; Cellar Door at the Groveland Hotel lists vegetarian dishes", "Tuolumne Meadows Grill for an easy lunch at the meadow"],
 ("B",1): [WHOA, "Mono Lake South Tufa boardwalk for a flat walk"],
 ("B",2): ["Bridgeport: small historic main street and park on the way north", "Grover Hot Springs near Markleeville for a soak"],
 ("B",3): ["South Lake Tahoe: Sprouts Cafe, mostly vegetarian since 1990, a short walk from the lake"],
 ("B",4): ["Placerville (Hwy 50): historic Main Street; Cozmic Cafe has vegetarian dishes in an old soda-works building with a mine tunnel out back", "Placerville Public House: family-friendly, will veg-ify pizzas"],
 ("C",0): SUTTER,
 ("C",1): [WHOA, "Bridgeport main street for a coffee stop"],
 ("C",2): ["Mammoth: Stellar Brew (blue A-frame, vegetarian and vegan, opens early) or Good Life Cafe (veg options, sunny deck)"],
 ("C",3): ["Bishop: Erick Schat's Bakkery (since 1903; veggie sandwich, sheepherder bread) and a park across the street to eat", "Manzanar National Historic Site", "Lone Pine: Alabama Hills Cafe & Bakery, many vegetarian items (breakfast and lunch, closed Wed)"],
 ("C",4): ["Fossil Falls: short walk on old lava, about 45 min south of Lone Pine", "Kernville (good midpoint): Kern River Brewing has a vegetarian section, highchairs and outdoor seating; riverside park across the way", THREE],
 ("C",5): ["Lodgepole Market for picnic supplies; picnic at General Grant Tree on the way"],
 ("C",6): [CASA],
 ("D",0): ["Groveland: Gold Rush-era Main Street; Cellar Door at the Groveland Hotel lists vegetarian dishes", "Tuolumne Meadows Grill"],
 ("D",1): [WHOA],
 ("D",2): ["Bishop: Erick Schat's Bakkery and the park across the street", "Lone Pine: Alabama Hills Cafe & Bakery (closed Wed)"],
 ("D",3): ["Fossil Falls", "Kernville: Kern River Brewing and the riverside park", THREE],
 ("D",4): ["Lodgepole Market picnic; General Grant Tree"],
 ("D",5): [CASA],
 ("E",0): [CASA, "Picnic at General Grant Tree on the way in"],
 ("E",1): ["Lodgepole Market for supplies"],
 ("E",2): [THREE, CASA],
}

RAW = []
import copy, future_plans as FP, hikes as HK, hike_desc as HD, seasons as SE
for p in PLANS:
    p.setdefault("group", "now"); p.setdefault("hl", ["California"])
    p["chip"] = "Needs Tioga Pass open" if p["tioga"] else "No Tioga dependency"; p["warn"] = p["tioga"]
FP.PLANS[2]["legs"][0] = copy.deepcopy(next(q for q in PLANS if q["key"] == "C")["legs"][0])
PLANS += FP.PLANS
PLANS += JK.PLANS + SI.PLANS + WK.PLANS + SC.PLANS + TZ.PLANS + RK.PLANS + EA.PLANS + PL.PLANS + WFP.PLANS + ORP.PLANS
PLANS.sort(key=lambda p: ['weekend', 'local', 'now', 'sierra', 'scrapes', 'later', 'later2', 'east', 'big'].index(p['group']))
LAB.update(FP.LAB); EAT.update(FP.EAT); LAB.update(JK.LAB); EAT.update(JK.EAT); LAB.update(SI.LAB); EAT.update(SI.EAT); LAB.update(WK.LAB); EAT.update(WK.EAT); LAB.update(SC.LAB); EAT.update(SC.EAT); LAB.update(TZ.LAB); EAT.update(TZ.EAT); LAB.update(RK.LAB); EAT.update(RK.EAT); LAB.update(EA.LAB); EAT.update(EA.EAT); LAB.update(PL.LAB); EAT.update(PL.EAT); LAB.update(WFP.LAB); EAT.update(WFP.EAT); LAB.update(ORP.LAB); EAT.update(ORP.EAT)
import eat_extra; eat_extra.merge(EAT)
EAT[("H", 0)] = EAT[("C", 0)]
BK.apply(PLANS)
for p in PLANS:
    p['route'] = road_route(p)
    p['season'] = SE.SEASON[p['key']]
    for i, g in enumerate(p['legs']):
        g['eat'] = EAT.get((p['key'], i), [])
        if i < len(p['stops']):
            ak = HK.area_for(p['stops'][i][0])
            assert ak, (p['key'], p['stops'][i][0])
            title, lst = HK.HIKES[ak]
            items = [dict(n=h[0], mi=h[1], ft=h[2], d=h[3], note=h[4], r=h[5], rc=h[6], kid=(h[1] is None or (h[1] <= 8 and (h[2] or 0) <= 1500))) for h in lst]
            names = {x['n'] for x in items}
            items += [dict(n=h[0], mi=h[1], ft=h[2], d=h[3], note=h[4], r=h[5] if len(h) > 5 else None, rc=h[6] if len(h) > 6 else None, kid=False) for h in HK.EXTRA.get(ak, []) if h[0] not in names]
            for x in items:
                if x['n'] in HD.D: x['de'], x['say'] = HD.D[x['n']]
            g['hk'] = dict(area=title, list=items)
    RAW.append(dict(key=p["key"], name=p["name"], tag=p["tag"], color=p["color"], nights=p["nights"], month=p["month"], route=p["route"], stops=p["stops"], legs=p["legs"]))
    p["legsGeo"] = split(p["route"], [s[1] for s in p["stops"]])
    p["stopsXY"] = [dict(name=n, xy=xy(*c), lab=LAB[p["key"]][i]) for i, (n, c) in enumerate(p["stops"])]
    if p.get("home"): p["homeLL"] = list(p["home"]); p["home"] = xy(*p["home"])
    del p["route"]; p["stops"] = None

import math
def _dec(t):
    i=la=lo=0; o=[]
    while i<len(t):
        v=[]
        for _ in (0,1):
            r=sh=0
            while True:
                b=ord(t[i])-63; i+=1; r|=(b&31)<<sh; sh+=5
                if b<32: break
            v.append(~(r>>1) if r&1 else r>>1)
        la+=v[0]; lo+=v[1]; o.append((lo/1e5,la/1e5))
    return o
TR = {}
for r in json.load(open("osm_res.json")):
    ls = [_dec(t) for t in r["l"]]
    if not ls: continue
    pts = [p for l in ls for p in l] + ([tuple(r["d"])] if r["d"] else [])
    c = math.cos(math.radians(pts[0][1]))
    xs = [p[0]*c for p in pts]; ys = [p[1] for p in pts]
    w = max(xs)-min(xs) or 1e-6; h = max(ys)-min(ys) or 1e-6; sc = 64/max(w, h*1.0)
    ox = (72-w*sc)/2; oy = (72-h*sc)/2
    P = lambda p: f"{ox+(p[0]*c-min(xs))*sc:.0f} {oy+(max(ys)-p[1])*sc:.0f}"
    d = "".join("M" + "L".join(P(p) for p in l) for l in ls)
    km = sum(math.dist((a[0]*c*111, a[1]*111), (b[0]*c*111, b[1]*111)) for l in ls for a, b in zip(l, l[1:]))
    TR[r["n"]] = dict(p=d, e=(P(r["d"]) if r["d"] else None))
TOWNS = [dict(name=n, xy=xy(lo, la)) for n, lo, la in M.TOWNS + FP.TOWNS + JK.TOWNS + SI.TOWNS + WK.TOWNS + SC.TOWNS + TZ.TOWNS + RK.TOWNS + EA.TOWNS + PL.TOWNS + WFP.TOWNS + ORP.TOWNS]
import camps as CA
CA.AREAS += [a for a in EA.NEW_AREAS if a not in CA.AREAS]; CA.STOP_AREA.update(EA.camp_areas()); CA.STOP_AREA['Samuel P. Taylor / Point Reyes'] = CA.AREAS[0]
CAMPS, TRIPS = CA.build(RAW)
import prefs as PF
def _best(v):
    parts = []
    for g in [v] + v.get("extra", []):
        lab = ", ".join(g.get("sites", [])[:12]) + ("…" if len(g.get("sites", [])) > 12 else "")
        loops = ", ".join("Loop " + l.title() for l in g.get("loops", []))
        parts.append(dict(sites=" · ".join(x for x in (lab, loops) if x), why=g["why"]))
    return parts
for c in CAMPS:
    if c["id"] in PF.PREF: c["best"] = _best(PF.PREF[c["id"]])
# Campground type, amenities and "top pick" flag for the Build a route filters (same type letters as data/camps/pts.json)
import sys as _sys, glob as _glob, unicodedata as _ud
_sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "van-loops", "tools"))
import camp_points as _CP
def _slug(x):
    x = _ud.normalize("NFKD", x).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")[:70]
_NWS = {}
for _f in _glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "van-loops", "data", "camps", "[A-Z][A-Z].json")):
    for _r in json.load(open(_f)):
        if _r[14]: _NWS.setdefault(_r[14], []).append(_r)
_TYOVR = {"North Pines (lottery)": "N", "Piñon Flats": "N", "Green River (Dinosaur NM)": "N", "North Fork (ID)": "F", "Amphitheater (Ouray)": "F", "Neosho Park": "A"}
def _camp_meta(c):
    rs = _NWS.get(_slug(c["name"]), []); r = max(rs, key=lambda x: x[10] or 0) if rs else None
    low = " ".join([c["name"], c.get("org", ""), c.get("stop", "")]).lower()
    if c["kind"] == "rc": t = "S"
    elif c["name"] in _TYOVR: t = _TYOVR[c["name"]]
    elif re.search(r"parks canada|denali|\bnp\b|\bnm\b|national park", low): t = "N"
    elif re.search(r"bc parks|yukon government|alaska state parks|reserve nevada|state parks?\b|\bsp\b|\bsrs\b|\bdnr\b|provincial", low): t = "S"
    elif "county" in low: t = "L"
    else:
        t = _CP.ctype(r[3], r[9], r[0], r[4]) if r else _CP.ctype("F" if c["kind"] == "rg" else "U", c.get("org", ""), c["name"])
        if c["kind"] == "rg" and t in "UG": t = "F"
    am = "".join(x for x in _CP.AMEN if r and x in (r[4] or ""))
    if c["kind"] in ("rc", "rg") and "r" not in am: am += "r"
    fb = r and ((r[10] or 0) - ((40 + (10 if "B" in (r[11] or "") else 0)) if "L" in (r[11] or "") else 0) >= 25 or "F" in (r[11] or ""))
    return t, am, 1 if (c.get("best") or fb) else 0
for c in CAMPS:
    c["ty"], c["am"], _top = _camp_meta(c)
    if _top: c["top"] = 1
# Booking systems that cover many parks ("BC Parks camping", "Vermont State Parks") would list the same
# name several times; show the place instead and keep the system's name for the booking line.
import collections as _col
_cn = _col.Counter(c["name"] for c in CAMPS)
for c in CAMPS:
    if _cn[c["name"]] > 1 and c.get("stop") and c["stop"] != c["name"]:
        c["org"], c["name"] = c["name"], c["stop"]
# Recreation.gov best-site numbers, for the site-photos workflow (tools/site_photos.py)
def _norm_site(x):
    x = re.sub(r"\s+", "", str(x or "")).upper()
    x = re.sub(r"^SITE[:#.\-]?(?=[A-Z]{0,3}\d)", "", x)
    return re.sub(r"(?<![0-9])0+(?=[0-9])", "", x)
_BS = {}
for _id, _v in PF.PREF.items():
    if _id.startswith("rg:"):
        _ss = set()
        for g in [_v] + _v.get("extra", []):
            for x in g.get("sites", []):
                m = re.fullmatch(r"\s*([A-Za-z]*)0*(\d+)\s*[-–]\s*\1?0*(\d+)\s*", str(x))
                if m and 0 < int(m.group(3)) - int(m.group(2)) <= 30:       # a range like "15-16"
                    _ss.update(_norm_site(m.group(1) + str(n)) for n in range(int(m.group(2)), int(m.group(3)) + 1))
                    _ss.add(_norm_site(x))          # double sites are sometimes named "15-16"
                elif re.search(r"\d", str(x)):
                    _ss.add(_norm_site(x))
        _BS[_id[3:]] = sorted(_ss)
json.dump(_BS, open("best_sites.json", "w"), indent=0, sort_keys=True)
# ---------- route builder: stop list, drive matrix (OSRM table), known road legs ----------
_RBS = json.load(open("rb_stops.json"))
_RBN = {n: i for i, n in enumerate(_RBS["names"])}
_geo = {}
for _pi, _p in enumerate(RAW):
    _st = ["Home"] + [s[0] for s in _p["stops"]] + ["Home"]
    for _k, (_a, _b) in enumerate(zip(_st, _st[1:])):
        if _a in _RBN and _b in _RBN and _a != _b:
            _geo.setdefault(f"{_RBN[_a]},{_RBN[_b]}", [_pi, _k])
RB = dict(names=_RBS["names"], ll=[[round(x, 4), round(y, 4)] for x, y in _RBS["pts"]], m="".join(open("rb_matrix.txt").read().split()), geo=_geo, edges=open("rb_edges2.txt").read().split())
MICH = json.load(open("michelin.json"))
def _rdp(pts, eps):
    if len(pts) < 3: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True; st = [(0, len(pts) - 1)]
    while st:
        i, j = st.pop(); ax, ay = pts[i]; bx, by = pts[j]; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1e-12; m, mi = 0, -1
        for k in range(i + 1, j):
            px, py = pts[k]; d = abs(dy * px - dx * py + bx * ay - by * ax) / L
            if d > m: m, mi = d, k
        if m > eps: keep[mi] = True; st += [(i, mi), (mi, j)]
    return [p for p, k in zip(pts, keep) if k]
def _encxy(pts, f=10):
    out = []; px = py = 0
    for x, y in pts:
        a, b = round(y * f), round(x * f)
        for v in (a - py, b - px):
            v = ~(v << 1) if v < 0 else v << 1
            while v >= 0x20: out.append(chr((0x20 | (v & 0x1f)) + 63)); v >>= 5
            out.append(chr(v + 63))
        py, px = a, b
    return ''.join(out)
# towns along the roads we route (for stretch-break suggestions): the routing via towns plus the map's town labels
import vias as _VI
def _tname(k):
    k = re.sub(r"(?<=[a-z])([A-Z]{2})$", r", \1", k)       # EurekaNV -> Eureka, NV (keeps Eureka, CA distinct)
    k = re.sub(r"(?<=[a-z])(?=[A-Z][a-z])", " ", k)
    return {"Salt Lake": "Salt Lake City"}.get(k, k)
_BT = {}
for _k, (_lo, _la) in _VI.T.items():
    if re.match(r"I\d", _k): continue          # junction waypoints, not towns
    _BT[_tname(re.sub(r"\d+$", "", _k))] = [round(_lo, 3), round(_la, 3)]
for _t in TOWNS: _BT.setdefault(_t["name"], [round(v, 3) for v in unxy_py(_t["xy"])] if "unxy_py" in globals() else None)
BTOWNS = [[n, ll[0], ll[1]] for n, ll in _BT.items() if ll]
DATA = dict(BT=BTOWNS, WP=json.load(open("wp.json")) if os.path.exists("wp.json") else {}, RC=json.load(open("recipes.json")), FI=json.load(open("fishing.json")), TT=json.load(open("things.json")), HI=json.load(open("history.json")), FT=json.load(open("forum.json")), AL=json.load(open("alerts.json")), MI=MICH, RV=json.load(open("reviewers.json")), camps=CAMPS, trips=TRIPS, areas=CA.AREAS, paths=paths, npaths=NPATHS, plans=[dict({k: v for k, v in p.items() if k != 'legsGeo'}, legsGP=[_encxy(_rdp([tuple(c) for c in l], 0.06)) for l in p['legsGeo']]) for p in PLANS], home=xy(*HOME), towns=TOWNS, W=round((-117.2 - LON0) * K * S), H=round((LAT1 - 35.1) * S), TR=TR, RB=RB)
# photos of best-site picks (written by the site-photos workflow in the repo)
_SPF = os.path.join("..", "van-loops", "data", "site_photos.json")
DATA["SP"] = json.load(open(_SPF)) if os.path.exists(_SPF) else {}
import np_icons as _NPI
# National parks (64 as of Oct 2026, Chiricahua newest): [short name, lon, lat, wiki, trips within 60 km, x, y]
def _npk(a, b, c, d): return math.hypot((c - a) * 111.32 * math.cos(math.radians(b)), (d - b) * 110.57)
NPK = []
for _n, _lon, _lat, _w in json.load(open("np_raw.json")):
    _s = re.sub(r" National Park( and Preserve)?$", "", re.sub(r"^National Park of ", "", _n)).replace(" of the Gunnison", "")
    _t = sorted({p["key"] for p in PLANS for ll in (p.get("stopsLL") or []) if ll and _npk(_lon, _lat, ll[0], ll[1]) < 60})
    NPK.append([_s, _lon, _lat, _w, _t] + xy(_lon, _lat) + list(_NPI.PARK[_s]))
DATA["NP"] = NPK
DATA["NPI"] = {k: v for k, v in _NPI.M.items() if any(n[7] == k for n in NPK)}

tpl = open("page_template.html").read()
open("loops.html", "w").write(tpl.replace("__DATA__", json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")))
print("ok", len(open("loops.html").read()))

json.dump(RAW, open("plans_raw.json", "w"), ensure_ascii=False)
import prefs as PF
json.dump(dict(camps=CAMPS, trips=TRIPS, prefs=PF.compact(), names={p["key"]: p["name"] for p in RAW}), open("watch.json", "w"), ensure_ascii=False, indent=0)

# ---------- GitHub site version: same planner, satellite map ----------
def splitLL(route, stops):
    legs, start = [], 0
    for s in stops:
        i = next(j for j in range(start + 1, len(route)) if abs(route[j][0] - s[0]) < 1e-6 and abs(route[j][1] - s[1]) < 1e-6)
        legs.append(route[start:i + 1]); start = i
    legs.append(route[start:])
    return [[[round(x, 4), round(y, 4)] for x, y in leg] for leg in legs]
OSM = json.load(open("osm_res.json"))
HG = {}
for r in OSM:
    pt = r["d"] or (list(_dec(r["l"][0])[0]) if r["l"] else None)
    if pt: HG[r["n"]] = dict(pt=[round(pt[0], 5), round(pt[1], 5)], l=r["l"])
def _rdp(pts, eps):
    if len(pts) < 3: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True; st = [(0, len(pts) - 1)]
    while st:
        i, j = st.pop(); ax, ay = pts[i]; bx, by = pts[j]; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1e-12; m, mi = 0, -1
        for k in range(i + 1, j):
            px, py = pts[k]; d = abs(dy * px - dx * py + bx * ay - by * ax) / L
            if d > m: m, mi = d, k
        if m > eps: keep[mi] = True; st += [(i, mi), (mi, j)]
    return [p for p, k in zip(pts, keep) if k]
def _enc(pts):
    out = []; plat = plon = 0
    for lon, lat in pts:
        la, lo = round(lat * 1e5), round(lon * 1e5)
        for v in (la - plat, lo - plon):
            v = ~(v << 1) if v < 0 else v << 1
            while v >= 0x20: out.append(chr((0x20 | (v & 0x1f)) + 63)); v >>= 5
            out.append(chr(v + 63))
        plat, plon = la, lo
    return ''.join(out)
SPLANS = []
for p, raw in zip(PLANS, RAW):
    q = {k: v for k, v in p.items() if k not in ("legsGeo",)}
    q["legsP"] = [_enc(_rdp(l, 0.0006)) for l in splitLL(raw["route"], [tuple(s[1]) for s in raw["stops"]])]
    q["stopsLL"] = [list(s[1]) for s in raw["stops"]]
    SPLANS.append(q)
# every trip stop, for tools/services.py (dump stations, water, propane, laundry, showers and groceries near each camp)
_SS = {}
for _p, _raw in zip(PLANS, RAW):
    for _i, _s in enumerate(_raw["stops"]):
        if _i < len(_p["legs"]) and _p["legs"][_i]["to"] not in _SS: _SS[_p["legs"][_i]["to"]] = [round(_s[1][0], 4), round(_s[1][1], 4)]
_ssp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "van-loops", "data", "service_stops.json")
json.dump(_SS, open(_ssp, "w"), ensure_ascii=False, separators=(",", ":"))
# for gen_maps.py (the full-screen map's data.json and the KML download)
json.dump([dict({k: v for k, v in p.items() if k not in ("legsGeo", "legsGP")}, stopsLL=[list(s[1]) for s in raw["stops"]], route=[[round(x, 5), round(y, 5)] for l in splitLL(raw["route"], [tuple(s[1]) for s in raw["stops"]]) for x, y in _rdp(l, 0.0004)]) for p, raw in zip(PLANS, RAW)],
          open("plans_final.json", "w"), ensure_ascii=False)
SDATA = dict(DATA, plans=SPLANS, HG=HG, homeLL=list(HOME), paths=[], npaths=NPATHS, RB=dict(RB, paths=paths, live=True))
# Site only: split off data the first screen doesn't need into a hashed file fetched right after load
import hashlib as _hl
_LAZY = ["TT", "FT", "HI", "FI", "TR", "WP", "HG"]
MORE = {k: SDATA.pop(k) for k in _LAZY if k in SDATA}
SDATA["RB"] = dict(SDATA["RB"]); MORE["RBm"] = SDATA["RB"].pop("m")
_mj = json.dumps(MORE, ensure_ascii=False, separators=(",", ":"))
MORE_NAME = "data/more-%s.json" % _hl.sha1(_mj.encode()).hexdigest()[:10]
open("site_more.json", "w").write(_mj); open("site_more.name", "w").write(MORE_NAME)
SDATA["MORE"] = MORE_NAME
stpl = open("site_template.html").read()
open("site_index.html", "w").write(stpl.replace("__DATA__", json.dumps(SDATA, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")))
print("site ok", len(open("site_index.html").read()))

# ---- photos (Wikimedia Commons), added after the data
import os as _os
if _os.path.exists("photos.json"):
    PJ = json.load(open("photos.json"))
    def _ph(local):
        a, idx, out = [], {}, {"s": {}, "t": {}, "h": {}}
        for key, v in PJ.items():
            t, name = key.split("|", 1)
            src = v["thumb"]
            if local:
                if "sheet" not in v: continue
                src = "ps/%d.jpg#%d" % tuple(v["sheet"])
            if v["page"] not in idx:
                idx[v["page"]] = len(a); a.append([src, v.get("by", ""), v.get("lic", ""), v["page"]])
            out[t][name] = idx[v["page"]]
        out["a"] = a
        return out
    _js = open("photos.js").read()
    for fn, local in (("loops.html", True), ("site_index.html", False)):
        h = open(fn).read()
        if not local:
            _pj = "window.VLPH=" + json.dumps(_ph(local), ensure_ascii=False, separators=(",", ":")) + ";\n" + _js
            PH_NAME = "data/photos-%s.js" % _hl.sha1(_pj.encode()).hexdigest()[:10]
            open("site_photos.js", "w").write(_pj); open("site_photos.name", "w").write(PH_NAME)
            tag = '<script async src="%s"></script>\n</body>' % PH_NAME
        else:
            tag = "<script>window.VLPH=" + json.dumps(_ph(local), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";</script><script>" + _js + "</script>\n</body>"
        i = h.rindex("</body>"); h = h[:i] + tag + h[i + 7:]
        open(fn, "w").write(h)
    print("photos", len(PJ))
