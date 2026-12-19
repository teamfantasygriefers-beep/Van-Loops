"""Plan OR: Oregon coast and Cascade lakes, built from van-forum picks (mostly iRV2's Oregon coast threads).
Up US-101 through the state parks the forums keep naming (Harris Beach, Bullards Beach, Honeyman, Beverly Beach, Nehalem Bay,
Fort Stevens), then inland to Mount Hood, Newberry's Paulina Lake and Diamond Lake, home by McCloud."""
import copy
import hikes as HK, seasons as SE

E, M, H, A = "Easy", "Moderate", "Hard", "Activity"
RG = "https://www.recreation.gov/camping/campgrounds/"
OR = "https://stateparks.oregon.gov/park_%d.php"
def rg(n, i): return (n, RG + str(i))
def orp(n, i): return (n, OR % i)

def leg(days, frm, to, drive, route, way, camp, todo, hikes, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo, hikes=hikes, note=note)

HOME = (-121.90, 37.43)
HARR = (-124.3066, 42.0656); BULL = (-124.398, 43.1495); HONE = (-124.107, 43.929); BEVB = (-124.0576, 44.7296)
NEHA = (-123.936, 45.698); FTST = (-123.958, 46.1817); TRIL = (-121.737, 45.270); PAUL = (-121.2735, 43.7115)
DIAM = (-122.133, 43.157); FOWL = (-122.02, 41.24)

BURL = (-123.91, 40.31)
STOPS = [("Burlington", BURL), ("Harris Beach / Brookings", HARR), ("Bullards Beach / Bandon", BULL), ("Honeyman / Florence", HONE),
         ("Beverly Beach / Newport", BEVB), ("Nehalem Bay / Manzanita", NEHA), ("Fort Stevens / Astoria", FTST),
         ("Trillium Lake / Mount Hood", TRIL), ("Paulina Lake / Newberry", PAUL), ("Diamond Lake", DIAM), ("Fowlers", FOWL)]
NEW_STOPS = STOPS[1:10]

OSP = "Oregon State Parks reservations, up to 6 months ahead"
LEGS = [
 leg("Days 1–2", "Home", "Burlington", "4.5–5 hr · ~265 mi", "680 → I-80 → 37 → US-101 north → Avenue of the Giants",
     "Healdsburg for breakfast; the Avenue of the Giants", "Burlington, Humboldt Redwoods SP · ReserveCalifornia, 6 months ahead · water, pay showers",
     ["Visitor center next door", "Eel River gravel bars", "Founders Grove's fallen giant"], ["Founders Grove 0.5 mi", "Rockefeller Loop 0.6 mi", "Drury-Chaney 2.3 mi"],
     "Two nights in the redwoods split the long drive to Oregon."),
 leg("Days 3–4", "Burlington", "Harris Beach / Brookings", "3–3.5 hr · ~160 mi", "US-101 north through Eureka, Arcata and Crescent City → Brookings",
     "Trees of Mystery in Klamath (the gondola is a kid favorite); Crescent City's Battery Point lighthouse at low tide",
     f"Harris Beach State Park · {OSP} · year-round, with full-hookup and electric sites a short walk from sea stacks and tidepools; 7 miles from California",
     ["Tidepools below the campground at low tide (sea stars and anemones)", "Bird Island: the biggest island off the Oregon coast, with nesting puffins in summer", "Samuel H. Boardman corridor viewpoints north of town (Natural Bridges, Arch Rock)", "Azalea Park in Brookings: big playground and gardens"],
     ["Harris Beach tidepool walk, 0.5 mi", "Natural Bridges viewpoint, 0.5 mi", "Arch Rock viewpoint loop, 0.3 mi"],
     "Forum picks (iRV2): Harris Beach is a summer heat escape near the redwoods; most Oregon state parks fit big rigs, unlike California's tighter coastal parks."),
 leg("Days 5–6", "Harris Beach / Brookings", "Bullards Beach / Bandon", "2 hr · ~85 mi", "US-101 north through Gold Beach and Port Orford → Bandon",
     "Samuel H. Boardman viewpoints; Port Orford Heads; Cape Blanco lighthouse (a short detour, very windy)",
     f"Bullards Beach State Park · {OSP} · large family park in shore pines on the Coquille River, 2 miles from Bandon · ask for the sunnier south-end loop",
     ["Walk the beach to the Coquille River Lighthouse", "Bandon's Old Town boardwalk and Face Rock viewpoint", "Shore Acres State Park gardens and Cape Arago sea lions (40 min north)", "West Coast Game Park Safari south of town (pet the baby animals)"],
     ["Coquille River Lighthouse beach walk, 1.5 mi", "Bullards Beach bike path, 2 mi", "Face Rock wayside to the beach, 0.5 mi"],
     "Forum picks (iRV2): Bullards Beach is the central base for the south coast; Bandon is a favorite town; ask for the south loop (left past the ranger booth) for more sun."),
 leg("Days 7–8", "Bullards Beach / Bandon", "Honeyman / Florence", "1.5–2 hr · ~65 mi", "US-101 north through Coos Bay and Reedsport (Oregon Dunes) → 3 miles south of Florence",
     "Oregon Dunes Overlook north of Reedsport; Coos Bay's waterfront",
     f"Jessie M. Honeyman Memorial State Park · {OSP} · the second-largest Oregon state park campground, between two freshwater lakes and the dunes",
     ["Swim and paddle at Cleawox Lake (rentals in summer)", "Sandboard the dunes behind Cleawox Lake", "Florence's Old Town on the Siuslaw River", "Darlingtonia State Natural Site: a boardwalk to carnivorous cobra lilies"],
     ["Cleawox Lake and dunes walk, 1 mi", "Darlingtonia boardwalk, 0.3 mi", "Historic Woahink Lake trail, 2 mi"],
     "Forum picks (iRV2): Honeyman for the dunes and sand-rail rentals; in fall members walked up to Oregon parks without reservations and got no-show sites."),
 leg("Days 9–10", "Honeyman / Florence", "Beverly Beach / Newport", "1.5 hr · ~60 mi", "US-101 north through Yachats and Waldport → 7 miles north of Newport",
     "Heceta Head Lighthouse; Cape Perpetua's tidepools and Thor's Well (stay well back at high tide)",
     f"Beverly Beach State Park · {OSP} · creekside forest campground with a walkway under the highway to a long beach; reopened in 2024 after a refurbishment",
     ["Yaquina Head: lighthouse and Cobble Beach tidepools", "Oregon Coast Aquarium in Newport", "Devil's Punchbowl at Otter Rock", "Hatfield Marine Science Center visitor center (free, touch tanks)"],
     ["Beach walk under the highway from camp, 1 mi", "Yaquina Head Cobble Beach stairs, 0.5 mi", "Devil's Punchbowl overlook, 0.3 mi"],
     "Forum picks (iRV2): Beverly Beach reopened in 2024 with new electric and water; the big parks here (South Beach, Beverly Beach) are the last on the coast to fill."),
 leg("Days 11–12", "Beverly Beach / Newport", "Nehalem Bay / Manzanita", "2.5 hr · ~95 mi", "US-101 north through Lincoln City and Tillamook → Nehalem",
     "Depoe Bay's whale-watching center; Tillamook Creamery (cheese and ice cream)",
     f"Nehalem Bay State Park · {OSP} · on a sand spit between the ocean and the bay, a dune away from the beach, with unusually dark skies",
     ["Crab and clam on Nehalem Bay (bait and gear in Wheeler)", "Manzanita's beach town and bakery", "Short Sand Beach at Oswald West State Park (surfers and a forest walk)", "Star-gazing from the beach on clear nights"],
     ["Nehalem Bay beach and spit walk, 2 mi", "Short Sand Beach trail, 1 mi", "Neahkahnie Mountain, 3 mi"],
     "Forum picks (iRV2): Nehalem Bay is right on the beach with unusually dark skies; plan the coast around a few bases rather than moving every night."),
 leg("Days 13–14", "Nehalem Bay / Manzanita", "Fort Stevens / Astoria", "1 hr · ~40 mi", "US-101 north through Cannon Beach and Seaside → Hammond",
     "Cannon Beach's Haystack Rock tidepools; Ecola State Park viewpoints",
     f"Fort Stevens State Park · {OSP} · one of the country's largest public campgrounds, with bike paths, a swimming lake and elk nearby",
     ["Peter Iredale shipwreck on the beach", "Battery Russell and the military museum", "Coffenbury Lake swimming and summer ranger kayak tours", "Astoria Column and the Columbia River Maritime Museum (20 min)"],
     ["Coffenbury Lake loop, 2.3 mi", "Fort Stevens bike paths, 3 mi", "South Jetty viewing platform, 0.3 mi"],
     "Forum picks (iRV2, ProMaster Forum): Fort Stevens sites are close together but elk graze nearby; Astoria's Blue Scorcher bakery."),
 leg("Days 15–16", "Fort Stevens / Astoria", "Trillium Lake / Mount Hood", "3.5 hr · ~155 mi", "US-101 → US-26 east through the Coast Range and Portland's west side → I-405/I-84 → US-26 east past Sandy to Government Camp",
     "Astoria Column for the view; Sandy for groceries before the mountain",
     "Trillium Lake Campground, Mt. Hood National Forest · Recreation.gov · lakeside sites at 3,600 ft with Mount Hood reflected in the lake; open mid-May to late September",
     ["Paddle or swim in Trillium Lake (no motors)", "Timberline Lodge (10 min): WPA-era lodge and summer snow on the mountain", "Little Zigzag Falls short walk", "Government Camp's village"],
     ["Trillium Lake loop, 2 mi", "Little Zigzag Falls, 0.6 mi", "Mirror Lake, 4 mi"],
     "Forum pick (iRV2): Trillium Lake is the recommended Mount Hood campground."),
 leg("Days 17–18", "Trillium Lake / Mount Hood", "Paulina Lake / Newberry", "3–3.5 hr · ~140 mi", "US-26 east through Warm Springs and Madras → US-97 south through Redmond and Bend → Paulina Lake Road",
     "Smith Rock State Park (a short detour at Terrebonne); Lava Lands Visitor Center and Lava Butte south of Bend",
     "Paulina Lake Campground, Newberry National Volcanic Monument · Recreation.gov · on the lake inside a volcano's caldera at 6,350 ft; Little Crater and East Lake campgrounds nearby",
     ["Paulina Falls: a twin waterfall a short walk from camp", "Big Obsidian Flow: a trail across a glassy lava flow", "Drive up Paulina Peak for the view over the caldera", "Lava Lands Visitor Center and Lava Butte (30 min)"],
     ["Paulina Falls, 0.5 mi", "Big Obsidian Flow trail, 1 mi", "Paulina Lakeshore loop, 7.5 mi"],
     "Forum picks (iRV2, Expedition Portal): Newberry's Paulina and East Lakes are uncrowded in early June; fill water at the dump station by the visitor center."),
 leg("Days 19–20", "Paulina Lake / Newberry", "Diamond Lake", "2 hr · ~85 mi", "US-97 south through La Pine and Chemult → OR-138 west to Diamond Lake",
     "La Pine State Park's 'Big Red', Oregon's largest ponderosa pine (a short detour)",
     "Diamond Lake Campground, Umpqua National Forest · Recreation.gov · east-shore sites with views of Mount Thielsen and Mount Bailey at 5,200 ft; Thielsen View on the west shore is the quieter alternative",
     ["Bike the paved trail around Diamond Lake", "Rent a boat at Diamond Lake Resort and fish for stocked trout", "Crater Lake's rim and Rim Village (30 min south)", "Watson and Toketee Falls on Hwy 138"],
     ["Diamond Lake paved trail (part), 3 mi", "Watson Falls, 0.8 mi", "Toketee Falls, 0.8 mi"],
     "Forum notes (iRV2): Crater Lake can be snowbound into mid-June in big years, so Diamond Lake makes a summer base; Crater Lake's Rim Drive is fine counter-clockwise."),
 leg("Days 21–22", "Diamond Lake", "Fowlers", "3.5–4 hr · ~185 mi", "OR-138 east → US-97 south through Chiloquin and Klamath Falls → Weed → Hwy 89 to McCloud",
     "Collier Memorial State Park's logging museum at Chiloquin (a forum pick); Klamath Basin bird refuges",
     "", [], []),
 leg("Day 23", "Fowlers", "Home", "5–5.5 hr · ~320 mi", "Hwy 89 → I-5 south through Redding → I-505 → I-80 → 680", "Lake Shasta overlooks on I-5", "", [], []),
]

FORUM = [
 "Oregon coast state parks (Harris Beach, Bullards Beach, Honeyman, Beverly Beach, Nehalem Bay, Fort Stevens) are the forum favorites; most fit big rigs, unlike California's tighter coastal parks (iRV2).",
 "Book early for summer: South Beach, Beverly Beach and Fort Stevens are the last to fill; Sept–Oct has the coast's best weather (iRV2).",
 "Plan the coast around a few bases (Astoria, Tillamook, Newport, Coos Bay) instead of moving every night; US-101 is slow and winding (iRV2, Expedition Portal).",
 "Drive the Oregon coast southbound if you can: most pull-offs are on the ocean side (iRV2).",
 "Mid-September to mid-October, members walked into Oregon state parks without reservations and got no-show sites (iRV2).",
 "Cell service is good almost everywhere on the Oregon coast except Humbug Mountain (iRV2).",
 "Skip the Sea Lion Caves; Sunset Bay near Coos Bay is a fabulous alternative stop (iRV2).",
 "Trillium Lake is the recommended Mount Hood campground (iRV2).",
 "Newberry's Paulina and East Lakes are uncrowded in early June; water fill at the dump station by the visitor center (iRV2, Expedition Portal).",
 "Crater Lake is often snowbound into June; Collier Memorial State Park near Chiloquin is a good base for a day trip (iRV2).",
]

PLANS = [dict(key="OR", name="Oregon coast and Cascade lakes", tag="Harris Beach · Bandon · the dunes · Newport · Nehalem Bay · Fort Stevens · Mount Hood · Newberry · Diamond Lake",
              nights="22 nights", month="Late June–September (September is best)", group="scrapes", chip="Oregon State Parks open 6 months ahead", warn=False,
              color="#0e7490", route=[HOME] + [s[1] for s in STOPS] + [HOME], hl=["California", "Oregon"], stops=STOPS,
              why="Two nights in the Humboldt redwoods, then the Oregon coast the van forums keep recommending, one state park at a time: tidepools at Harris Beach, Bandon's lighthouse beach, the dunes and lakes at Honeyman, Newport's aquarium, a dark-sky beach at Nehalem Bay and the shipwreck at Fort Stevens. Then inland for mountain lakes: Trillium Lake under Mount Hood, Paulina Lake inside a volcano, and Diamond Lake by Crater Lake.",
              forumTitle="From the van forums", forum=FORUM, legs=LEGS)]

R, RB_, L_, LB = ("r", -10), ("r", 22), ("l", -10), ("l", 22)
LAB = {"OR": [L_, R, R, R, R, R, R, R, ("r", -14), ("r", 24), R]}
TOWNS = [("Portland", -122.68, 45.52), ("Astoria", -123.83, 46.19), ("Coos Bay", -124.22, 43.37), ("Eugene", -123.09, 44.05)]
EAT = {
 ("OR", 0): ["Healdsburg: breakfast on the plaza", "Garberville: lunch stop before the Avenue of the Giants"],
 ("OR", 1): ["Arcata Plaza: lunch, with several vegetarian-friendly cafés", "Brookings: Chetco Brewing and downtown cafés"],
 ("OR", 2): ["Gold Beach: lunch by the Rogue River", "Bandon Old Town: boardwalk cafés and Cranberry Sweets"],
 ("OR", 3): ["Coos Bay: lunch on the waterfront", "Florence Old Town: Siuslaw River cafés and ice cream"],
 ("OR", 4): ["Yachats: small-town cafés and a bakery", "Newport Bayfront: Local Ocean Seafoods and Rogue Ales Public House"],
 ("OR", 5): ["Tillamook Creamery: cheese, mac and cheese and ice cream", "Manzanita: Laneda Avenue cafés and Bread and Ocean bakery"],
 ("OR", 6): ["Cannon Beach: lunch by Haystack Rock", "Astoria: Blue Scorcher bakery (vegetarian-friendly, a forum pick) and Fort George Brewery"],
 ("OR", 7): ["Portland's west side: lunch stop off US-26", "Government Camp: Mt. Hood Brewing pub"],
 ("OR", 8): ["Madras or Redmond: lunch stop", "Bend: Sparrow Bakery's ocean roll and plenty of vegetarian-friendly cafés"],
 ("OR", 9): ["La Pine: groceries", "Diamond Lake Resort café"],
 ("OR", 10): ["Klamath Falls: lunch stop", "Mt. Shasta city: Seven Suns (veg wraps, closes 2 pm)"],
 ("OR", 11): ["Redding: lunch stop", "Corning: The Olive Pit (olives, snacks and milkshakes)"],
}
SEASON = {
 "OR": {"spring": (1, "Mixed: the coast is green and quiet but often wet, and Trillium, Paulina and Diamond Lake campgrounds open late May to June."),
        "june":   (2, "Late June works: the mountain lakes open, but the coast is often gray ('June gloom') and Crater Lake can still have snow."),
        "summer": (3, "Good: everything is open; book the coast parks 6 months out and expect crowds and cool, windy beach days."),
        "fall":   (3, "Best for the coast: September has the clearest weather and sites open up after Labor Day; the mountain campgrounds close in late September.")},
}

NEW_HIKES = {
 "HARRIS": ("Brookings and the Boardman corridor", [
   ("Harris Beach tidepools", 0.5, 50, E, "Below the campground at low tide: sea stars, anemones and sea stacks", None, None),
   ("Natural Bridges viewpoint", 0.5, 50, E, "Short walk to rock arches in the Samuel H. Boardman corridor", None, None),
   ("Arch Rock viewpoint", 0.3, 20, E, "Paved loop with a big sea arch view", None, None),
   ("Secret Beach", 1.0, 250, M, "Steep, slippery path down to a cove with sea stacks", None, None),
   ("Azalea Park", None, None, A, "Big playground and gardens in Brookings", None, None)]),
 "BANDON": ("Bandon and the Coquille River", [
   ("Coquille River Lighthouse beach walk", 1.5, 20, E, "Flat walk from the day-use area to the 1896 lighthouse at the river mouth", None, None),
   ("Bullards Beach bike path", 2.0, 20, E, "Paved path through the park to the beach", None, None),
   ("Face Rock beach", 0.5, 100, E, "Stairs from Beach Loop Drive to sea stacks and tidepools", None, None),
   ("Shore Acres gardens and Cape Arago", 1.0, 50, E, "Formal gardens on a cliff, then sea lions at Simpson Reef (40 min north)", None, None)]),
 "FLORENCE": ("Florence and the Oregon Dunes", [
   ("Cleawox Lake and dunes", 1.0, 100, E, "From the campground to a swimming lake and the dunes behind it", None, None),
   ("Darlingtonia boardwalk", 0.3, 0, E, "Boardwalk to carnivorous cobra lilies", None, None),
   ("Woahink Lake trail", 2.0, 100, E, "Historic trail along the larger lake", None, None),
   ("Heceta Head Lighthouse", 1.0, 200, E, "Short climb from the beach to the lighthouse", None, None),
   ("Sandboarding", None, None, A, "Rent boards near Cleawox Lake and slide the dunes", None, None)]),
 "NEWPORT": ("Newport and Yaquina Head", [
   ("Beverly Beach walk", 1.0, 20, E, "Under the highway from camp to a long sandy beach", None, None),
   ("Yaquina Head Cobble Beach", 0.5, 100, E, "Stairs down to tidepools below the lighthouse", None, None),
   ("Devil's Punchbowl", 0.3, 20, E, "Overlook of a collapsed sea cave at Otter Rock", None, None),
   ("Oregon Coast Aquarium", None, None, A, "Sea otters, an underwater tunnel and a big playground", None, None)]),
 "NEHALEM": ("Nehalem Bay and Manzanita", [
   ("Nehalem Spit beach walk", 2.0, 20, E, "Flat walk on the beach toward the jetty", None, None),
   ("Short Sand Beach", 1.0, 100, E, "Forest trail to a cove with surfers at Oswald West State Park", None, None),
   ("Neahkahnie Mountain", 3.0, 900, M, "Switchbacks to a summit with a long view of the coast", None, None),
   ("Crabbing on the bay", None, None, A, "Rent rings and bait in Wheeler", None, None)]),
 "ASTORIA": ("Fort Stevens and Astoria", [
   ("Coffenbury Lake loop", 2.3, 50, E, "Flat loop around the swimming lake", None, None),
   ("Fort Stevens bike paths", 3.0, 50, E, "Paved paths between camp, the batteries and the shipwreck", None, None),
   ("South Jetty viewing platform", 0.3, 20, E, "Watch ships cross the Columbia River bar", None, None),
   ("Peter Iredale shipwreck", None, None, A, "The rusted bones of a 1906 wreck on the beach", None, None),
   ("Astoria Column", None, None, A, "Climb the column and fly a balsa glider off the top", None, None)]),
 "HOOD": ("Mount Hood and Trillium Lake", [
   ("Trillium Lake loop", 2.0, 50, E, "Flat loop with boardwalks and Mount Hood reflected in the lake", None, None),
   ("Little Zigzag Falls", 0.6, 100, E, "Short creekside walk to a waterfall", None, None),
   ("Mirror Lake", 4.0, 700, M, "Switchbacks to a lake with another Mount Hood reflection", None, None),
   ("Timberline Lodge", None, None, A, "Historic lodge with summer snow on the mountain above", None, None)]),
 "NEWBERRY": ("Newberry National Volcanic Monument", [
   ("Paulina Falls", 0.5, 50, E, "Short walk to an 80-ft twin waterfall", None, None),
   ("Big Obsidian Flow", 1.0, 100, E, "Trail and stairs across a glassy obsidian lava flow", None, None),
   ("Paulina Lakeshore loop", 7.5, 400, M, "All the way around the caldera lake, past hot springs on the far shore", None, None),
   ("Lava Lands and Lava Butte", None, None, A, "Visitor center and a cinder cone with a road to the top", None, None)]),
 "DIAMOND": ("Diamond Lake and the North Umpqua", [
   ("Diamond Lake paved trail", 3.0, 20, E, "Part of the 11-mile paved path around the lake (great on bikes)", None, None),
   ("Watson Falls", 0.8, 300, E, "Short climb to one of Oregon's tallest waterfalls", None, None),
   ("Toketee Falls", 0.8, 200, E, "Boardwalk and stairs to a two-tier falls over basalt columns", None, None),
   ("Crater Lake rim", None, None, A, "Rim Village viewpoints 30 minutes south", None, None)]),
}
NEW_STOP_AREA = {"Harris Beach / Brookings": "HARRIS", "Bullards Beach / Bandon": "BANDON", "Honeyman / Florence": "FLORENCE",
                 "Beverly Beach / Newport": "NEWPORT", "Nehalem Bay / Manzanita": "NEHALEM", "Fort Stevens / Astoria": "ASTORIA",
                 "Trillium Lake / Mount Hood": "HOOD", "Paulina Lake / Newberry": "NEWBERRY", "Diamond Lake": "DIAMOND"}

BOOK = {
 ("OR", 0): [("Humboldt Redwoods SP", "https://www.reservecalifornia.com/park/657")],
 ("OR", 1): [orp("Harris Beach SP", 79)],
 ("OR", 2): [orp("Bullards Beach SP", 71)],
 ("OR", 3): [orp("Jessie M. Honeyman Memorial SP", 134)],
 ("OR", 4): [orp("Beverly Beach SP", 227)],
 ("OR", 5): [orp("Nehalem Bay SP", 201)],
 ("OR", 6): [orp("Fort Stevens SP", 179)],
 ("OR", 7): [rg("Trillium Lake", 232831)],
 ("OR", 8): [rg("Paulina Lake", 233196), rg("Little Crater", 251537), rg("East Lake", 251447)],
 ("OR", 9): [rg("Diamond Lake", 231980), rg("Thielsen View", 251548)],
}

def _find(to):
    """borrow camp text, must-sees, hikes and booking for a stop another trip already covers"""
    import importlib, book
    for modname in ("future_plans", "plans_teton", "plans_jk", "plans_scrapes", "plans_sierra", "plans_rockies"):
        try: m = importlib.import_module(modname)
        except Exception: continue
        for p in getattr(m, "PLANS", []):
            for i, g in enumerate(p["legs"]):
                if isinstance(g, dict) and g.get("to") == to and g.get("camp"):
                    return g, book.BOOK.get((p["key"], i))
    return None, None

def install():
    import book
    HK.HIKES.update(NEW_HIKES)
    HK.STOP_AREA.update(NEW_STOP_AREA)
    SE.SEASON.update(SEASON)
    for i, g in enumerate(LEGS[:-1]):
        if not g["camp"]:
            src, bk = _find(g["to"])
            if src:
                g["camp"], g["todo"], g["hikes"] = src["camp"], list(src["todo"]), list(src["hikes"])
                if not g["note"] and src.get("note"): g["note"] = src["note"]
            if bk is not None: book.BOOK[("OR", i)] = copy.deepcopy(bk)
    for k, v in BOOK.items(): book.BOOK[k] = v
