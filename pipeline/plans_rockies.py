"""Plan CO: a Colorado Rockies loop built from van-forum picks (iRV2, Expedition Portal, ProMaster Forum).
Out on I-80 past the Ruby Mountains and Bear Lake, through Dinosaur and the Colorado high country, home by Capitol Reef and Great Basin."""
import copy
import hikes as HK, seasons as SE

E, M, H, A = "Easy", "Moderate", "Hard", "Activity"
RG = "https://www.recreation.gov/camping/campgrounds/"
CPW = "https://cpwshop.com/camping/"
def rg(n, i): return (n, RG + str(i))

def leg(days, frm, to, drive, route, way, camp, todo, hikes, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo, hikes=hikes, note=note)

HOME = (-121.90, 37.43)
DONN = (-120.23, 39.32); LAMO = (-115.41, 40.65); BEAR = (-111.349, 41.843)
DINO = (-109.24, 40.42); RIFLE = (-107.70, 39.67); MORA = (-105.602, 40.362); OHAV = (-106.14, 38.43)
DUNE = (-105.507, 37.745); CREE = (-106.99, 37.79); RIDG = (-107.76, 38.21); SADL = (-108.733, 39.105)
CARE = (-111.25, 38.28); GB = (-114.25, 39.01); WATR = (-117.71, 40.92); WASH = (-119.80, 39.27)

STOPS = [("Donner Lake", DONN), ("Lamoille Canyon / Ruby Mountains", LAMO), ("Bear Lake", BEAR),
         ("Green River / Dinosaur", DINO), ("Rifle Falls", RIFLE), ("Moraine Park / Rocky Mountain NP", MORA),
         ("O'Haver Lake / Salida", OHAV), ("Piñon Flats / Great Sand Dunes", DUNE), ("Marshall Park / Creede", CREE),
         ("Ridgway / Ouray", RIDG), ("Saddlehorn / Colorado NM", SADL), ("Capitol Reef", CARE), ("Great Basin", GB),
         ("Water Canyon / Winnemucca", WATR), ("Washoe Lake", WASH)]
NEW_STOPS = [s for s in STOPS[3:11]]

LEGS = [
 leg("Days 1–2", "Home", "Donner Lake", "3.5–4 hr · ~210 mi", "680 → I-80 east via Sacramento and Auburn → Truckee", "Auburn Old Town, just off I-80", "", [], []),
 leg("Days 3–4", "Donner Lake", "Lamoille Canyon / Ruby Mountains", "5.5–6 hr · ~350 mi", "I-80 east via Reno, Lovelock, Winnemucca and Elko → Hwy 227 to Lamoille", "Winnemucca for lunch; Elko's Northeastern Nevada Museum", "", [], []),
 leg("Days 5–6", "Lamoille Canyon / Ruby Mountains", "Bear Lake", "6 hr · ~390 mi", "I-80 east via Wells, Wendover and Salt Lake City → Parleys Canyon → Hwy 16 via Woodruff and Randolph → Laketown",
     "Bonneville Salt Flats rest area east of Wendover; Park City's Main Street", "", [], [],
     "The longest day of the trip; Utah is an hour ahead."),
 leg("Days 7–8", "Bear Lake", "Green River / Dinosaur", "4.5 hr · ~250 mi", "Hwy 16 and US-30 to I-80 east → Rock Springs → US-191 south past Flaming Gorge and over the Uinta Mountains → Vernal → Jensen",
     "Flaming Gorge overlooks on US-191 (Red Canyon visitor center is a short detour); Vernal's dinosaur statues on Main Street",
     "Green River Campground, Dinosaur National Monument (Utah side) · Recreation.gov, about 6 months ahead · cottonwoods along the Green River, 5 miles past the Quarry Exhibit Hall · open about April to early October",
     ["Quarry Exhibit Hall: a cliff wall with about 1,500 dinosaur bones still in the rock (shuttle from the visitor center in summer)", "Fossil Discovery Trail: touch real dinosaur bones on the hillside", "Cub Creek Road petroglyphs and the Josie Morris cabin", "Wade and skip stones on the Green River by camp"],
     ["Fossil Discovery Trail, 2.4 mi", "Sound of Silence Trail, 3 mi", "Desert Voices nature trail, 1.5 mi"],
     "Forum pick: a member's 'Dinosaur, Rocky Mountain, Badlands trip' report rated the Quarry wall the high point (ProMaster Forum)."),
 leg("Days 9–10", "Green River / Dinosaur", "Rifle Falls", "3.5 hr · ~160 mi", "US-40 east to Dinosaur, CO → Hwy 64 to Rangely → Hwy 13 south through Meeker → Rifle → Hwy 325 north",
     "Rangely's Canyon Pintado petroglyph pullouts on Hwy 139/64; Meeker's historic town square",
     "Rifle Falls State Park · Colorado State Parks (cpwshop.com), 6 months ahead · walk-in and drive-in sites a few minutes from a triple waterfall · open year-round",
     ["Rifle Falls: a 70-ft triple waterfall with limestone caves behind it", "Rifle Fish Hatchery next door (feed the trout)", "Rifle Gap Reservoir swim beach, 5 min south"],
     ["Coyote Trail, 1.2 mi", "Squirrel Trail, 2 mi", "Bridal Veil Falls (Rifle Mountain Park), 1 mi"],
     "Forum pick (iRV2): small park at about 6,300 ft with a triple waterfall, short trails and electric sites; no cell service."),
 leg("Days 11–13", "Rifle Falls", "Moraine Park / Rocky Mountain NP", "4.5 hr · ~195 mi",
     "I-70 east through Glenwood Canyon → Silverthorne → Hwy 9 north to Kremmling → US-40 → Granby → US-34 over Trail Ridge Road",
     "Glenwood Canyon (Hanging Lake is permit-only); Grand Lake village; Trail Ridge Road's alpine tundra at 12,000 ft (opens about Memorial Day)",
     "Moraine Park Campground, Rocky Mountain NP · Recreation.gov, 6 months ahead at 8 AM Mountain · elk graze the meadow below camp; on the park shuttle route · timed-entry permit included with a campsite",
     ["Bear Lake Road shuttle from Moraine Park (trailhead parking fills by about 9 AM)", "Elk in Moraine Park at dusk", "Trail Ridge Road's Alpine Visitor Center and tundra walks", "Junior Ranger at Beaver Meadows visitor center"],
     ["Bear Lake loop, 0.8 mi", "Nymph, Dream and Emerald Lakes, 3.2 mi", "Sprague Lake loop, 0.9 mi", "Alberta Falls, 1.7 mi", "Tundra Communities Trail, 1 mi"],
     "Forum pick (iRV2): Moraine Park is the favorite in-park campground; stay on the shuttle route because trailhead parking is gone by mid-morning, and expect Estes Park to be jammed in July."),
 leg("Days 14–15", "Moraine Park / Rocky Mountain NP", "O'Haver Lake / Salida", "4.5 hr · ~205 mi", "US-36 → Boulder → Hwy 93 to Golden → US-285 south over Kenosha Pass and through South Park → Poncha Springs → Marshall Pass Road (gravel, 2 mi)",
     "Kenosha Pass views over South Park; Fairplay's South Park City (an Old West town museum)",
     "O'Haver Lake Campground, San Isabel National Forest · Recreation.gov · 9,200 ft on a small trout lake under Mount Ouray, 20 min from Salida (last 2 miles are good gravel)",
     ["Shore fishing for stocked trout (kids' favorite)", "Salida's riverside downtown and whitewater park", "Mount Princeton Hot Springs (30 min)"],
     ["O'Haver Lake shoreline, 1 mi", "Monarch Crest Trail sampler from Monarch Pass, 2 mi", "Agnes Vaille Falls, 1 mi"],
     "Forum pick (iRV2): a member's mid-September family itinerary named O'Haver Lake near Salida (9,700 ft, shore trout fishing) with Great Sand Dunes."),
 leg("Days 16–18", "O'Haver Lake / Salida", "Piñon Flats / Great Sand Dunes", "1.5–2 hr · ~85 mi", "US-285 south over Poncha Pass and through the San Luis Valley → Hwy 17 → County Lane 6 → Hwy 150",
     "San Luis Valley views; Colorado Gators Reptile Park in Mosca (kids love it)",
     "Piñon Flats Campground, Great Sand Dunes NP · Recreation.gov, 6 months ahead · piñon-juniper loops a short walk from the dunes and Medano Creek · open about April to October",
     ["Play in Medano Creek's 'surge flow' below the dunes (late May–June)", "Rent a sand sled in town and slide the dunes (early morning; sand gets hot)", "Zapata Falls (wade up the creek into the slot)", "Night sky program; the park is very dark"],
     ["Zapata Falls, 0.9 mi", "Montville Nature Trail, 0.5 mi", "Mosca Pass Trail (first mile), 2 mi", "High Dune, 2.5 mi"],
     "Forum notes (iRV2): Piñon Flats is dry camping with warm days and cool nights; mosquitoes are bad by Medano Creek in June but lighter at camp."),
 leg("Days 19–20", "Piñon Flats / Great Sand Dunes", "Marshall Park / Creede", "2 hr · ~95 mi", "Hwy 150 → US-160 west through Alamosa and Del Norte → Hwy 149 north along the Rio Grande to Creede",
     "Alamosa's Rio Grande riverwalk; Del Norte for lunch; Wagon Wheel Gap",
     "Marshall Park Campground, Rio Grande National Forest · Recreation.gov · riverside sites on the Rio Grande, 6 miles from Creede at 8,800 ft",
     ["Underground Mining Museum (a museum carved into the hill)", "Bachelor Historic Tour loop (gravel, slow, no trailers)", "Day trip over Spring Creek and Slumgullion passes to Lake City (Alpine Loop gateway)"],
     ["Rio Grande river walk from camp, 1 mi", "Wheeler Geologic Area overlook (4x4 road; skip in a van)"],
     "Forum picks (iRV2, ProMaster Forum): Creede at 8,800 ft is cooler than the Front Range in July, with boondocking and NF camps along the Rio Grande; Lake City makes a day trip."),
 leg("Days 21–22", "Marshall Park / Creede", "Ridgway / Ouray", "3.5 hr · ~140 mi", "Hwy 149 north over Spring Creek and Slumgullion passes → Lake City → Gunnison → US-50 west past Blue Mesa → Montrose → US-550 south",
     "Lake City; Blue Mesa Reservoir; Black Canyon of the Gunnison's South Rim is a 30-min detour from Montrose",
     "Ridgway State Park (Dakota Terraces or Pa-Co-Chu-Puk) · Colorado State Parks (cpwshop.com), 6 months ahead · reservoir with a swim beach, 20 min from Ouray; the Forest Service's Amphitheater campground above Ouray is the alternative",
     ["Ouray Hot Springs Pool (the 'Switzerland of America')", "Box Cañon Falls in Ouray", "Million Dollar Highway to the Red Mountain overlooks and the Ironton ghost town", "Ridgway Reservoir swim beach"],
     ["Box Cañon Falls, 0.5 mi", "Ouray Perimeter Trail (short section to Cascade Falls), 1.5 mi", "Ridgway Reservoir shore trail, 2 mi"],
     "Forum picks (iRV2): Telluride has little room for big vans, so stay at Ridgway SP or Ouray; drive US-550 by day; free camping at the Ironton ghost-town site between Ouray and Silverton."),
 leg("Days 23–24", "Ridgway / Ouray", "Saddlehorn / Colorado NM", "2.5 hr · ~100 mi", "US-550 north → Montrose → US-50 → Delta → Grand Junction → Rim Rock Drive from the east entrance",
     "Delta for lunch; Rim Rock Drive's overlooks (23 miles of canyon views)",
     "Saddlehorn Campground, Colorado National Monument · Recreation.gov · on the canyon rim above Fruita, with sunset views over the Grand Valley",
     ["Rim Rock Drive overlooks (Independence Monument, Coke Ovens)", "Dinosaur Journey Museum in Fruita", "Fruita's ice cream and bike-town downtown"],
     ["Window Rock and Canyon Rim Trail, 1 mi", "Alcove Nature Trail, 1 mi", "Otto's Trail, 1 mi"],
     "Forum pick (Expedition Portal, ProMaster Forum): Colorado National Monument by Grand Junction is underrated."),
 leg("Days 25–27", "Saddlehorn / Colorado NM", "Capitol Reef", "3–3.5 hr · ~190 mi", "I-70 west via Green River → Hwy 24 south through Hanksville → Fruita (UT)", "Goblin Valley State Park (30-min detour at Hanksville)", "", [], []),
 leg("Days 28–29", "Capitol Reef", "Great Basin", "4.5–5 hr · ~260 mi", "Hwy 24 → Salina → US-50/6 west via Delta → Baker", "Delta for lunch", "", [], []),
 leg("Days 30–31", "Great Basin", "Water Canyon / Winnemucca", "6 hr · ~345 mi", "Hwy 487 → US-6/50 to Ely → US-50 west to Eureka → Hwy 278 north → Carlin → I-80 west to Winnemucca", "Ely's Nevada Northern Railway museum", "", [], []),
 leg("Days 32–33", "Water Canyon / Winnemucca", "Washoe Lake", "3–3.5 hr · ~180 mi", "I-80 west via Lovelock → Reno → I-580 south", "Reno's Truckee River walk", "", [], []),
 leg("Day 34", "Washoe Lake", "Home", "4.5 hr · ~265 mi", "I-580 → Reno → I-80 west over Donner Pass → Sacramento → 680", "", "", [], []),
]

FORUM = [
 "Colorado, Yellowstone and Glacier are the top single-summer destinations; any van handles every Colorado highway (iRV2).",
 "Rocky Mountain NP: Moraine Park is the favorite in-park campground; ride the shuttle because trailhead parking fills by about 9 AM, and Estes Park is jammed in July (iRV2).",
 "A mid-September family trip: Dolores River forest camps, O'Haver Lake near Salida for shore trout fishing, and Great Sand Dunes (iRV2).",
 "Great Sand Dunes in June: Piñon Flats is dry camping, warm days and cool nights; mosquitoes by Medano Creek (iRV2).",
 "Rifle Falls SP: a triple waterfall and short trails at about 6,300 ft, with electric sites and no cell service (iRV2).",
 "Creede at 8,800 ft is cooler than the Front Range in July; Lake City is a day trip and the Black Canyon's north rim is the more scenic side (iRV2).",
 "Telluride has almost nothing for big rigs; use Ridgway SP or Ouray, and avoid the San Juan roads at night (iRV2).",
 "Trail Ridge Road usually opens for Memorial Day weekend but can be delayed by May snow; high Colorado can see snow into June (iRV2).",
 "I-70 over the Eisenhower Tunnel has long steep grades; gear down. Colorado National Monument near Grand Junction is underrated (iRV2, Expedition Portal).",
 "After Labor Day, southern Colorado campgrounds usually have sites with a day or two's notice (iRV2).",
]

PLANS = [dict(key="CO", name="Colorado Rockies", tag="Dinosaur's bone wall · Rifle Falls · Rocky Mountain NP · Salida · Great Sand Dunes · Creede · Ouray · Colorado National Monument",
              nights="33 nights", month="Late June–early Sept (best after July 4)", group="later2", chip="Book Moraine Park and Piñon Flats 6 months out", warn=False,
              color="#7c3aed", route=[HOME] + [s[1] for s in STOPS] + [HOME], hl=["California", "Nevada", "Utah", "Colorado"], stops=STOPS,
              why="The Colorado high country the van forums keep recommending: elk at Moraine Park in Rocky Mountain NP, the dunes and Medano Creek at Great Sand Dunes, a trout lake above Salida, cool nights by the Rio Grande at Creede, Ouray's hot springs pool and the Million Dollar Highway, and the dinosaur bone wall at Dinosaur NM. It goes out on I-80 past the Ruby Mountains and Bear Lake and comes home by Capitol Reef and Great Basin, with no drive over about 6 hours.",
              forumTitle="From the van forums", forum=FORUM, legs=LEGS)]

R, RB, L_, LB = ("r", -10), ("r", 22), ("l", -10), ("l", 22)
LAB = {"CO": [L_, RB, R, R, R, ("l", -12), ("l", -22), ("l", 24), L_, ("l", -10), R, L_, R, ("l", -10), LB]}
TOWNS = [("Denver", -104.99, 39.74), ("Grand Junction", -108.55, 39.07), ("Salt Lake City", -111.89, 40.76), ("Alamosa", -105.87, 37.47)]
EAT = {
 ("CO", 0): ["Auburn Old Town, just off I-80", "Truckee: historic downtown"],
 ("CO", 1): ["Winnemucca: The Martin Hotel, family-style Basque", "Elko: Ogi Deli, Basque sandwiches including a vegetarian one"],
 ("CO", 2): ["Park City: Main Street for lunch", "Garden City: raspberry shakes (Memorial Day to mid-October)"],
 ("CO", 3): ["Vernal: Main Street cafés and a big grocery for the next few days"],
 ("CO", 4): ["Meeker: lunch on the town square", "Rifle or Glenwood Springs: Glenwood has the most vegetarian-friendly choices"],
 ("CO", 5): ["Grand Lake: Boardwalk cafés", "Estes Park: plenty of vegetarian options on Elkhorn Avenue (go early; town is busy)"],
 ("CO", 6): ["Fairplay: lunch in town", "Salida: lots of vegetarian-friendly cafés and bakeries along the river"],
 ("CO", 7): ["Alamosa: San Luis Valley Brewing and Main Street cafés"],
 ("CO", 8): ["Del Norte: lunch on Grand Avenue", "Creede: Main Street cafés (small town; stock up in Alamosa)"],
 ("CO", 9): ["Lake City: lunch stop", "Ridgway and Ouray: Main Street cafés with vegetarian picks"],
 ("CO", 10): ["Montrose or Delta: lunch stop", "Fruita: Hot Tomato pizza (veg-friendly, a bike-town favorite)"],
 ("CO", 11): ["Green River, UT: lunch stop", "Torrey: cafés near the park"],
 ("CO", 12): ["Delta, UT: lunch stop", "Baker: small café by the park"],
 ("CO", 13): ["Ely: lunch near the railway museum", "Winnemucca: The Martin Hotel"],
 ("CO", 14): ["Reno midtown: Great Full Gardens, big vegetarian menu"],
 ("CO", 15): ["Truckee: historic downtown", "Auburn Old Town"],
}
SEASON = {
 "CO": {"spring": (0, "Too early: Trail Ridge Road and the high passes open about Memorial Day, and campgrounds above 8,000 ft still have snow."),
        "june":   (2, "Late June works with layers: Medano Creek is flowing at the dunes, but mosquitoes are out and nights are cold up high."),
        "summer": (3, "Best: everything is open; book Moraine Park and Piñon Flats the morning the 6-month window opens, and expect afternoon thunderstorms."),
        "fall":   (3, "September is a forum favorite: aspens turn, sites open up after Labor Day, and nights drop below freezing above 9,000 ft.")},
}

NEW_HIKES = {
 "DINO": ("Dinosaur National Monument", [
   ("Fossil Discovery Trail", 2.4, 300, E, "From the Quarry visitor center up to bones you can touch in the rock", None, None),
   ("Desert Voices Nature Trail", 1.5, 200, E, "Loop with signs written by and for kids", None, None),
   ("Sound of Silence Trail", 3.0, 300, M, "Sandy wash and slickrock loop; quiet and hot at midday", None, None),
   ("Quarry Exhibit Hall", None, None, A, "The wall of about 1,500 dinosaur bones (summer shuttle from the visitor center)", None, None),
   ("Cub Creek petroglyphs", None, None, A, "Short walks to lizard and figure carvings on the drive to Josie Morris cabin", None, None)]),
 "RIFLE": ("Rifle Falls and Rifle Gap", [
   ("Coyote Trail", 1.2, 150, E, "Loop behind the falls past small limestone caves (bring a flashlight)", None, None),
   ("Squirrel Trail", 2.0, 250, E, "Creekside loop from the falls to the fish hatchery", None, None),
   ("Bridal Veil Falls, Rifle Mountain Park", 1.0, 200, E, "Short walk to a waterfall in a climbing canyon", None, None),
   ("Rifle Falls overlook", None, None, A, "Paved path to the base of the triple waterfall", None, None)]),
 "RMNP": ("Rocky Mountain NP, Bear Lake corridor", [
   ("Bear Lake loop", 0.8, 50, E, "Flat loop around an alpine lake under Hallett Peak", None, None),
   ("Sprague Lake loop", 0.9, 20, E, "Flat, stroller-friendly loop with mountain reflections", None, None),
   ("Alberta Falls", 1.7, 200, E, "Popular trail to a 30-ft falls", None, None),
   ("Nymph, Dream and Emerald Lakes", 3.2, 650, M, "Three lakes in a row from Bear Lake; Emerald sits right under the cliffs", None, None),
   ("Tundra Communities Trail", 1.0, 200, E, "Paved walk on Trail Ridge Road's alpine tundra at 12,000 ft (go slow)", None, None),
   ("Moraine Park elk", None, None, A, "Elk graze the meadow below camp at dawn and dusk; stay 25 yards back", None, None)]),
 "SALIDA": ("Salida and Monarch Pass", [
   ("O'Haver Lake shoreline", 1.0, 20, E, "Easy walk around the trout lake from camp", None, None),
   ("Agnes Vaille Falls", 1.0, 300, E, "Short climb to a falls below Mount Princeton", None, None),
   ("Monarch Crest Trail sampler", 2.0, 300, E, "Out-and-back along the Divide from Monarch Pass (11,300 ft)", None, None),
   ("Salida riverside park and whitewater park", None, None, A, "Watch kayakers and wade at the edges", None, None)]),
 "DUNES": ("Great Sand Dunes NP", [
   ("Zapata Falls", 0.9, 200, E, "Wade up the creek into a slot to a hidden falls (cold, slippery)", None, None),
   ("Montville Nature Trail", 0.5, 150, E, "Shady loop by the visitor center", None, None),
   ("Mosca Pass Trail", 2.0, 400, E, "First mile of the old pass trail through aspen", None, None),
   ("High Dune", 2.5, 700, H, "Climb soft sand to the dune ridge; go at dawn before the sand gets hot", None, None),
   ("Medano Creek", None, None, A, "Shallow creek 'waves' to splash in below the dunes (late May–June)", None, None)]),
 "CREEDE": ("Creede and the Rio Grande", [
   ("Rio Grande riverside walk", 1.0, 20, E, "Easy walk along the river from Marshall Park", None, None),
   ("Underground Mining Museum", None, None, A, "A museum and firehouse dug into the hillside", None, None),
   ("Bachelor Historic Tour", None, None, A, "Slow 17-mile gravel loop past old mines above town", None, None)]),
 "OURAY": ("Ouray and Ridgway", [
   ("Box Cañon Falls", 0.5, 100, E, "Catwalk into a slot canyon with a roaring falls", None, None),
   ("Cascade Falls", 1.5, 300, E, "Short trail from town to a tall falls", None, None),
   ("Ridgway Reservoir shore trail", 2.0, 50, E, "Flat trail by the swim beach", None, None),
   ("Ouray Hot Springs Pool", None, None, A, "Big hot springs pool with kids' areas", None, None),
   ("Million Dollar Highway overlooks", None, None, A, "Red Mountain Pass and the Ironton ghost town by day", None, None)]),
 "COLNM": ("Colorado National Monument", [
   ("Window Rock and Canyon Rim", 1.0, 50, E, "Rim walk from the campground with big canyon views", None, None),
   ("Alcove Nature Trail", 1.0, 50, E, "Flat trail with plant signs to a canyon alcove", None, None),
   ("Otto's Trail", 1.0, 100, E, "Short trail to a view of Pipe Organ and Independence Monument", None, None),
   ("Dinosaur Journey Museum", None, None, A, "Small kid-friendly dinosaur museum in Fruita", None, None)]),
}
NEW_STOP_AREA = {"Green River / Dinosaur": "DINO", "Rifle Falls": "RIFLE", "Moraine Park / Rocky Mountain NP": "RMNP",
                 "O'Haver Lake / Salida": "SALIDA", "Piñon Flats / Great Sand Dunes": "DUNES", "Marshall Park / Creede": "CREEDE",
                 "Ridgway / Ouray": "OURAY", "Saddlehorn / Colorado NM": "COLNM"}

BOOK = {
 ("CO", 3): [rg("Green River (Dinosaur NM)", 234777)],
 ("CO", 4): [("Rifle Falls SP (Colorado State Parks)", CPW)],
 ("CO", 5): [rg("Moraine Park", 232463), rg("Glacier Basin", 232462), rg("Aspenglen", 233187)],
 ("CO", 6): [rg("O'Haver Lake", 231870), rg("Collegiate Peaks", 231868)],
 ("CO", 7): [rg("Piñon Flats", 234685), rg("Zapata Falls (BLM)", 261715)],
 ("CO", 8): [rg("Marshall Park", 233810)],
 ("CO", 9): [("Ridgway SP (Colorado State Parks)", CPW), rg("Amphitheater (Ouray)", 232275)],
 ("CO", 10): [rg("Saddlehorn", 234778)],
}

def _find(to):
    """borrow camp text, must-sees, hikes and booking for a stop another loop already covers"""
    import importlib, book
    for modname in ("plans_teton", "future_plans", "plans_jk", "plans_scrapes", "plans_sierra"):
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
            if bk is not None: book.BOOK[("CO", i)] = copy.deepcopy(bk)
    for k, v in BOOK.items(): book.BOOK[k] = v
