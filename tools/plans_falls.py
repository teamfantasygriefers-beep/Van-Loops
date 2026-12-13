"""Plan WF: Chasing waterfalls — Yosemite Valley at peak flow, Frazier and Jamison falls in the Lakes Basin,
Lassen's Kings Creek Falls, Burney Falls and the three McCloud Falls. Best mid-June, when snowmelt peaks and the high roads are open."""
import json, os
import seasons as SE

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, "falls_borrow.json")))
HOME = (-121.90, 37.43)
YV = (-119.564, 37.735); PE = (-120.701, 39.752); ML = (-121.562, 40.53); FO = (-122.021, 41.24)
STOPS = [("Yosemite Valley", YV), ("Plumas-Eureka", PE), ("Manzanita Lake", ML), ("Fowlers", FO)]

def leg(days, frm, to, drive, route, way, todo=None, hikes=None, note=""):
    b = B.get(to, {})
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=b.get("camp", ""),
                todo=(todo or []) + [t for t in b.get("todo", []) if t not in (todo or [])],
                hikes=(hikes or []) + [h for h in b.get("hikes", []) if h not in (hikes or [])], note=note or b.get("note", ""))

LEGS = [
 leg("Days 1–3", "Home", "Yosemite Valley", "4–4.5 hr · ~175 mi",
     "680 → 580 → 205 → 120 through Oakdale → New Priest Grade → Groveland → Big Oak Flat entrance → valley floor",
     "Tunnel View on the way in: Bridalveil Fall and El Capitan in one look (it's on Wawona Rd, a short detour from the valley)",
     ["Lower Yosemite Fall: a 1-mile paved loop to the base, stroller-friendly; roaring and misty in May and June",
      "Bridalveil Fall: a short walk to the spray; expect to get wet at peak flow",
      "Vernal Fall footbridge on the Mist Trail: a steady climb with a carrier and a full view of the 317-ft fall; turn back at the bridge with a toddler",
      "Sentinel Bridge and Cook's Meadow at sunset for Yosemite Falls reflected in the Merced",
      "Optional day trip: Hetch Hetchy (about 1.5 hr each way) for Wapama Falls; the trail bridges can flood at the height of the melt"],
     ["Mist Trail to the Vernal Fall footbridge, 1.6 mi", "Lower Yosemite Fall, 1 mi", "Bridalveil Fall, 0.5 mi"],
     "Yosemite's falls run strongest from April through June and many dry to a trickle by August. Peak-season entry reservations have been required in recent years; check the park's current rules before you go."),
 leg("Days 4–5", "Yosemite Valley", "Plumas-Eureka", "5–5.5 hr · ~280 mi",
     "Tioga Rd (CA-120) over Tioga Pass → Lee Vining → US-395 north → Reno → CA-70 west → CA-89 to Graeagle → Johnsville",
     "Tenaya Lake and Olmsted Point on Tioga Rd; Mono Lake's South Tufa from Lee Vining. Before Tioga opens (usually late May to mid-June), go west instead: CA-120 → CA-49 north through Sonora, Auburn and Downieville (about 6 hr).",
     ["Frazier Falls: an easy 1-mile round trip on a paved path to a 176-ft fall, off Gold Lake Hwy (open once the road is plowed in late spring)",
      "Little Jamison Falls on the Jamison Creek trail from the park's Jamison Mine trailhead",
      "Graeagle's mill pond for a swim and a picnic"],
     ["Frazier Falls, 1 mi", "Jamison Falls and Grass Lake, about 4 mi"]),
 leg("Days 6–7", "Plumas-Eureka", "Manzanita Lake", "2.5–3 hr · ~130 mi",
     "CA-89 north past Lake Almanor → Lassen Park Highway (CA-89) through the park → Manzanita Lake",
     "If the park highway hasn't opened yet (it often opens in June, occasionally later), go around: CA-36 west → CA-44 east to the Manzanita Lake entrance.",
     ["Kings Creek Falls: about 2.5–3 miles round trip with a steady descent and climb back; a cascades section is one-way in summer (needs the park highway open)",
      "Mill Creek Falls from the Southwest campground: about 3.8 miles round trip to Lassen's tallest fall",
      "Paddle Manzanita Lake with Lassen Peak behind it"],
     ["Kings Creek Falls, about 2.5 mi", "Mill Creek Falls, about 3.8 mi", "Manzanita Lake loop, 1.8 mi, flat"]),
 leg("Days 8–9", "Manzanita Lake", "Fowlers", "1.75–2 hr · ~90 mi",
     "CA-44/89 north past Old Station → CA-89 to Burney → McArthur-Burney Falls SP → CA-89 to McCloud",
     "Subway Cave near Old Station: a short walk through a lava tube when it's open (bring a flashlight and a jacket). Burney Falls: a 129-ft wall of spring-fed water that runs all year; the overlook is steps from the parking lot and a loop trail goes down to the base when it's open (state park day-use fee).",
     ["Lower McCloud Falls: right by the campground, with a rocky swimming hole for warm afternoons",
      "Middle McCloud Falls: the widest of the three, about 1.5 miles up the river trail from the lower falls",
      "Upper McCloud Falls: continue on the river trail, or drive up and walk a few minutes from the upper parking area"],
     ["Lower → Middle McCloud Falls (approx. 3 mi round trip)", "Castle Lake → Heart Lake (approx. 2.5 mi)"],
     ""),
 leg("Day 10", "Fowlers", "Home", "4.5–5 hr · ~320 mi",
     "CA-89 to Mt. Shasta → I-5 south past Dunsmuir and Redding → I-505 → I-80 → 680",
     "Hedge Creek Falls in Dunsmuir, right off I-5: a short trail drops to a small fall you can walk behind. Lake Shasta's bridges and Redding's Sundial Bridge are easy breaks."),
]

FORUM = [
 "Tioga Road (CA-120) hasn't been open by late May in several recent years; check the park's Tioga Road page before planning the drive over (iRV2).",
 "Lassen's main park road usually, but not always, opens by mid-June; the latest opening on record was July 20, so keep the CA-36/CA-44 way around in mind (iRV2).",
 "Upper Pines released half its sites on the release day, 5 months out at 7 AM Pacific; a first-week-of-June site was still won, right when the falls peak (iRV2).",
 "There is no public dump around McCloud; use an RV park near Dunsmuir (iRV2).",
]

PLANS = [dict(key="WF", name="Chasing waterfalls", group="sierra", color="#0e7490",
              tag="Yosemite's big falls · Frazier and Jamison falls · Kings Creek Falls · Burney Falls · the three McCloud Falls · Hedge Creek Falls",
              nights="9 nights", month="Mid-June", chip="Needs Tioga and Lassen roads open", warn=True,
              route=[HOME] + [s[1] for s in STOPS] + [HOME], hl=["California", "Nevada"], stops=STOPS,
              why="A loop timed for snowmelt: three nights in Yosemite Valley when Yosemite, Bridalveil and Vernal falls are at full roar, over Tioga Pass to Plumas-Eureka for Frazier and Jamison falls, Lassen for Kings Creek and Mill Creek falls, then Burney Falls and the three McCloud Falls before Hedge Creek Falls on the way home. Most of the falls have short, kid-friendly walks; the longer ones are carrier hikes.",
              forumTitle="From the van forums", forum=FORUM, legs=LEGS)]

LAB = {"WF": [("r", -10), ("l", -10), ("l", -10), ("r", -10)]}
TOWNS = []
EAT = {
 ("WF", 0): ["Groveland: Gold Rush-era Main Street; Cellar Door at the Groveland Hotel lists vegetarian dishes"] + B["Yosemite Valley"]["eat"],
 ("WF", 1): ["Lee Vining: the Whoa Nellie Deli at the Mobil station above Mono Lake", "Reno: plenty of quick options off US-395"] + B["Plumas-Eureka"]["eat"],
 ("WF", 2): ["Chester, on Lake Almanor: small cafés and a grocery for supplies before Lassen"] + B["Manzanita Lake"]["eat"][:1],
 ("WF", 3): ["Burney: a few cafés and a grocery on Main Street", "Mt. Shasta city: Seven Suns (veg wraps, closes 2 pm), Yaks (separate veg menu) or Shri Ram Indian (vegetarian owners)"],
 ("WF", 4): ["Dunsmuir: a short stop by Hedge Creek Falls", "Redding: Turtle Bay Exploration Park and the Sundial Bridge (bridge is free), a big toddler break"],
}
SEASON = {"WF": {"spring": (1, "Falls are huge, but Tioga, Gold Lake Hwy and Lassen's park road are usually still closed by snow."),
                 "june": (3, "Best: snowmelt peak and the high roads opening; aim for mid- to late June."),
                 "summer": (2, "Roads open and warm, but Yosemite's falls shrink fast after early July; Burney and McCloud keep flowing."),
                 "fall": (1, "Yosemite's falls are mostly dry; Burney Falls still runs all year.")}}

def install():
    import book
    SE.SEASON.update(SEASON)
    for i, g in enumerate(LEGS):
        bk = B.get(g["to"], {}).get("book")
        book.BOOK[("WF", i)] = [(x["l"], x["u"]) for x in bk] if bk else []
