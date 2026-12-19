"""Plan PR: a short local loop, Santa Cruz Mountains redwoods, up Hwy 1, to Samuel P. Taylor near Point Reyes."""
import copy
import hikes as HK, seasons as SE

E, M, H, A = "Easy", "Moderate", "Hard", "Activity"
RC = "https://www.reservecalifornia.com/park/"
HOME = (-121.90, 37.43)
HC = (-122.048, 37.053); HMB = (-122.4457, 37.4663); SPT = (-122.7318, 38.0217)
STOPS = [("Henry Cowell Redwoods", HC), ("Half Moon Bay", HMB), ("Samuel P. Taylor / Point Reyes", SPT)]

def leg(days, frm, to, drive, route, way, camp="", todo=None, hikes=None, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo or [], hikes=hikes or [], note=note)

LEGS = [
 leg("Days 1–2", "Home", "Henry Cowell Redwoods", "45 min · ~35 mi", "I-880 → Hwy 17 over the hill → Scotts Valley → Mount Hermon Rd to Felton",
     "Leave by 2 pm or after 7 pm on a Friday: Hwy 17 jams"),
 leg("Days 3–4", "Henry Cowell Redwoods", "Half Moon Bay", "1.25 hr · ~55 mi", "Hwy 9 or Mount Hermon Rd down to Santa Cruz → Hwy 1 north up the coast",
     "Hwy 1 up the coast: Davenport bluffs, Año Nuevo (elephant seals; guided walks December–March), Pigeon Point Lighthouse and Pescadero"),
 leg("Days 5–6", "Half Moon Bay", "Samuel P. Taylor / Point Reyes", "1.5–2 hr · ~60 mi",
     "Hwy 1 north through the Devil's Slide tunnels and Pacifica → 19th Ave through San Francisco → Golden Gate Bridge → US-101 → Sir Francis Drake Blvd west through Fairfax",
     "Golden Gate Bridge Vista Point on the Marin side; go midday to miss city traffic",
     "Samuel P. Taylor State Park (Creekside or Orchard Hill loops), Lagunitas · ReserveCalifornia, 6 months ahead · redwoods along Lagunitas Creek, 25 min from Point Reyes National Seashore · no hookups; sites are close together",
     ["Point Reyes Lighthouse (about 300 steps down to the light; check hours before you go)",
      "Tule elk at Pierce Point Ranch on the way to Tomales Point",
      "Bear Valley Visitor Center, the Earthquake Trail and Kule Loklo, a re-created Coast Miwok village",
      "Drakes Beach and Limantour Beach for sand play",
      "Point Reyes Station: Bovine Bakery and Cowgirl Creamery"],
     ["Pioneer Tree Trail, 2.2 mi", "Cross Marin Trail, 3 mi", "Earthquake Trail, 0.6 mi", "Bear Valley Trail to Divide Meadow, 3.2 mi", "Chimney Rock, 1.8 mi"],
     "Lagunitas Creek is closed to wading during the coho salmon spawning season (roughly November to April); in winter you can watch for spawning salmon from the creek trail."),
 leg("Day 7", "Samuel P. Taylor / Point Reyes", "Home", "1.5–2 hr · ~70 mi", "Sir Francis Drake Blvd → US-101 → Richmond–San Rafael Bridge → I-580 → I-880 south",
     "Fairfax or San Anselmo for a last lunch; avoid the Richmond Bridge at evening rush"),
]

FORUM = [
 "Samuel P. Taylor's sites are shady redwood sites along Lagunitas Creek, close together; campers say it's a quick escape from the city with good trail access (reviews on The Dyrt).",
 "Point Reyes is foggy and windy at the lighthouse most summer days; bring layers even when it's hot inland.",
 "Henry Cowell's Graham Hill campground is open April through October; Big Basin is day-use only since the 2020 fire.",
]

PLANS = [dict(key="PR", name="Santa Cruz Mountains to Point Reyes", group="local", color="#15803d",
              tag="Henry Cowell redwoods · Hwy 1 up the coast · Half Moon Bay · Golden Gate · Samuel P. Taylor · Point Reyes",
              nights="6 nights", month="April–October", chip="Book all three 6 months out on ReserveCalifornia", warn=False,
              route=[HOME] + [s[1] for s in STOPS] + [HOME], hl=["California"], stops=STOPS,
              why="A short local loop with no drive over two hours: two nights in the Santa Cruz Mountain redwoods at Henry Cowell (Roaring Camp's steam train is next door), two nights on the bluff at Half Moon Bay after the slow drive up Hwy 1, then over the Golden Gate to Samuel P. Taylor's redwoods for Point Reyes: the lighthouse, tule elk at Tomales Point and Drakes Beach.",
              forumTitle="From reviews and the forums", forum=FORUM, legs=LEGS)]

LAB = {"PR": [("r", -10), ("l", -10), ("r", -10)]}
TOWNS = [("San Francisco", -122.42, 37.77), ("San Rafael", -122.53, 37.97)]
EAT = {
 ("PR", 0): ["Felton: Taqueria Vallarta for an easy veggie burrito", "Ben Lomond: Aroma, an all-vegan sit-down restaurant"],
 ("PR", 1): ["Davenport: Whale City Bakery, right on Hwy 1", "Pescadero: Arcangeli Market (artichoke garlic bread)", "Half Moon Bay: Main Street cafés"],
 ("PR", 2): ["Pacifica: the beachfront Taco Bell Cantina or Linda Mar beach picnic", "Point Reyes Station: Bovine Bakery, Cowgirl Creamery and Café Reyes"],
 ("PR", 3): ["Fairfax: Bolinas Road cafés", "San Rafael: Fourth Street"],
}
SEASON = {"PR": {"spring": (2, "Good; Henry Cowell's campground opens in April and the coast is green."),
                 "june": (3, "Great, though Point Reyes and Half Moon Bay are often foggy."),
                 "summer": (3, "Best for Henry Cowell; expect fog on the coast, warm in the redwoods."),
                 "fall": (3, "September and October are the sunniest weeks on this coast.")}}
NEW_HIKES = {"SPTAYLOR": ("Samuel P. Taylor and Point Reyes", [
    ("Pioneer Tree Trail", 2.2, 300, E, "Shady redwood loop from the main picnic area", None, None),
    ("Cross Marin Trail", 3.0, 50, E, "Paved, flat old rail bed along Lagunitas Creek; great with a stroller or bikes", None, None),
    ("Earthquake Trail", 0.6, 20, E, "Paved loop at Bear Valley showing the 1906 fault offset", None, None),
    ("Bear Valley Trail to Divide Meadow", 3.2, 200, E, "Wide, gentle trail through a creek canyon to a meadow", None, None),
    ("Chimney Rock", 1.8, 150, E, "Wildflowers in spring and elephant seals below in winter", None, None),
    ("Tomales Point", 3.0, 300, M, "Out-and-back as far as you like among tule elk", None, None),
    ("Barnabe Peak", 6.0, 1300, H, "Fire road climb to a lookout over Marin", None, None),
    ("Point Reyes Lighthouse", None, None, A, "About 300 steps down to the lighthouse; check hours and wind closures", None, None)])}
NEW_STOP_AREA = {"Samuel P. Taylor / Point Reyes": "SPTAYLOR"}

def install():
    import book, importlib
    HK.HIKES.update(NEW_HIKES); HK.STOP_AREA.update(NEW_STOP_AREA); SE.SEASON.update(SEASON)
    # borrow camp text, must-sees, hikes and booking for Henry Cowell and Half Moon Bay from their weekend loops
    for i, g in enumerate(LEGS[:2]):
        for modname in ("plans_weekend", "plans_jk", "future_plans"):
            m = importlib.import_module(modname); done = False
            for p in getattr(m, "PLANS", []):
                for k, x in enumerate(p["legs"]):
                    if isinstance(x, dict) and x.get("to") == g["to"] and x.get("camp"):
                        g["camp"], g["todo"], g["hikes"] = x["camp"], list(x["todo"]), list(x["hikes"])
                        bk = book.BOOK.get((p["key"], k))
                        if bk is not None: book.BOOK[("PR", i)] = copy.deepcopy(bk)
                        done = True; break
                if done: break
            if done: break
    book.BOOK[("PR", 2)] = [("Samuel P. Taylor SP", RC + "705")]
    book.BOOK[("PR", 3)] = []
