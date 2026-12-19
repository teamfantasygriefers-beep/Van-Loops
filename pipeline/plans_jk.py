"""Plans J (Glacier) and K (Yellowstone & Grand Teton). Imported by build_page.py.
Adds hike areas, descriptions, seasons, labels and towns for the new stops."""
import hikes as HK, hike_desc as HD, seasons as SE
from vias import T, V

E, M, H = "Easy", "Moderate", "Hard"
A = "Activity"

def leg(days, frm, to, drive, route, way, camp, todo, hikes, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo, hikes=hikes, note=note)

HOME = (-121.90, 37.43)
MANZ = (-121.56, 40.53); TUM = (-121.33, 44.13); CLYDE = (-119.11, 44.42); WALL = (-117.21, 45.28); FARR = (-116.60, 47.96)
FISH = (-114.03, 48.55); MANY = (-113.67, 48.80); COMO = (-114.24, 46.07); REDF = (-114.92, 44.14); LAMO = (-115.41, 40.65)
DONN = (-120.23, 39.32); WASH = (-119.80, 39.27); CITY = (-113.72, 42.08); GROS = (-110.65, 43.62); MADI = (-110.86, 44.64)
CANY = (-110.49, 44.74); CRAT = (-113.56, 43.46); WATR = (-117.71, 40.92)

def route_for(key, stops):
    """Rough polyline (stops + via towns); the road-following geometry replaces it at build time."""
    pts = [HOME]
    seq = [s[1] for s in stops] + [HOME]
    for i, end in enumerate(seq):
        pts += [T[n] for n in V[(key, i)].split()] + [end]
    return pts

J_STOPS = [("Manzanita Lake", MANZ), ("Tumalo / Bend", TUM), ("Clyde Holliday / John Day", CLYDE), ("Wallowa Lake", WALL),
           ("Farragut", FARR), ("Fish Creek / Lake McDonald", FISH), ("Many Glacier", MANY), ("Lake Como / Bitterroot", COMO),
           ("Redfish Lake / Sawtooths", REDF), ("Lamoille Canyon / Ruby Mountains", LAMO), ("Donner Lake", DONN)]
K_STOPS = [("Washoe Lake", WASH), ("Lamoille Canyon / Ruby Mountains", LAMO), ("City of Rocks", CITY), ("Gros Ventre / Grand Teton", GROS),
           ("Madison / Old Faithful", MADI), ("Canyon Village", CANY), ("Craters of the Moon", CRAT), ("Water Canyon / Winnemucca", WATR),
           ("Donner Lake", DONN)]

GLACIER_FORUM = [
    "Going-to-the-Sun Road allows vehicles up to 21 ft long and 10 ft high, checked with painted lines at the entrance. Your 19.6-ft low-roof Transit fits, with little margin (Sprinter-Source and ProMaster Forum owners).",
    "2026 rules, for comparison: no vehicle reservation anywhere in Glacier, a 3-hour parking limit at Logan Pass, and reservation-only shuttles to Logan Pass. Many Glacier and Two Medicine can close for a while when their lots fill. Check the 2027 rules in spring.",
    "Logan Pass usually opens to cars between mid-June and early July (June 22 in 2026), so July and August are the safe months.",
    "Glacier campgrounds that take reservations (Fish Creek, Apgar, Many Glacier, St. Mary and others) book on Recreation.gov on a 6-month rolling window.",
    "Grizzly country from Glacier through the Sawtooths: carry bear spray and keep all food in the van (ProMaster Forum owners met grizzlies on Montana and Wyoming trails).",
    "Owners suggest Montana's quieter byways and Fishing Access Sites (often free, quiet overnight spots) as a break from Glacier crowds.",
]
YELLOW_FORUM = [
    "Yellowstone: from 2027, Madison, Canyon, Grant, Bridge Bay and Fishing Bridge book on Recreation.gov (they used the park lodges' own site through 2026), about 6 months ahead. Canyon is open May 28–Sept 19 in 2027.",
    "Owners say Old Faithful and Grand Prismatic are packed in summer and parking at the big sights gets hard after noon, so go early; wildlife in Hayden and Lamar valleys is the highlight. Crowds drop after Labor Day.",
    "Grand Teton campgrounds (Gros Ventre, Jenny Lake, Signal Mountain, Colter Bay) book on Recreation.gov on a 6-month rolling window. Gros Ventre opens in late April and has the most sites.",
    "Option from Canyon: owners pair Yellowstone with the Beartooth Highway (about 10,000 ft) via Lamar Valley and Cooke City; Island Lake campground there has short flat walks. Expect snow on top into June.",
    "Grizzlies and bison: carry bear spray, stay 100 yd from bears and 25 yd from bison, and keep food in the van.",
    "Teton Pass (WY-22) between Victor and Wilson has 10% grades; use low gears on the way down.",
]

J_LEGS = [
    leg("Days 1–2", "Home", "Manzanita Lake", "4.5–5 hr · ~295 mi", "680 → I-80 → I-505 → I-5 north → Redding → Hwy 44 east",
        "Red Bluff or Redding for lunch",
        "Manzanita Lake, Lassen NP · Recreation.gov, 6 months ahead · showers and camp store by the lake",
        ["Paddle or walk around Manzanita Lake", "Loomis Museum and the Junior Ranger booklet"],
        ["Manzanita Lake loop, 1.8 mi, flat", "Lily Pond nature trail"]),
    leg("Days 3–4", "Manzanita Lake", "Tumalo / Bend", "5–5.5 hr · ~325 mi", "Hwy 89 north past Burney Falls and McCloud → Weed → 97 north via Klamath Falls and Chemult → Bend",
        "Burney Falls overlook; Klamath Falls for a lakeside break",
        "Tumalo State Park, on the Deschutes River 5 mi from Bend · Oregon State Parks, 6 months ahead · showers",
        ["Swim and float in the river by camp", "Bend's Old Mill District and riverside paths"],
        ["Tumalo Falls, 0.2 mi to the overlook", "Lava River Cave (cold; bring jackets)"]),
    leg("Days 5–6", "Tumalo / Bend", "Clyde Holliday / John Day", "2.5 hr · ~145 mi", "US 26 east via Prineville and Mitchell (Painted Hills turnoff) → Dayville → Mount Vernon",
        "Painted Hills Unit of John Day Fossil Beds, 10 mi off US 26 near Mitchell",
        "Clyde Holliday State Recreation Site, on the John Day River · Oregon State Parks · small, shady, quiet",
        ["Painted Hills overlooks and the Painted Cove boardwalk", "Thomas Condon Paleontology Center (fossil lab you can watch through glass)"],
        ["Painted Cove Trail, 0.25 mi boardwalk", "Island in Time Trail, 1.3 mi"],
        "A short drive day, good for the Painted Hills on the way in."),
    leg("Days 7–8", "Clyde Holliday / John Day", "Wallowa Lake", "4 hr · ~210 mi", "US 26 east → Prairie City → Hwy 7 → Baker City → I-84 → La Grande → Hwy 82 via Enterprise and Joseph",
        "Baker City's historic downtown; Oregon Trail Interpretive Center just east of town",
        "Wallowa Lake State Park, at the south end of the lake under the Wallowa Mountains · Oregon State Parks, 6 months ahead (popular) · showers",
        ["Wallowa Lake Tramway gondola to the top of Mount Howard", "Joseph's main street of bronze sculptures", "Paddle boats and a beach at the lake"],
        ["Iwetemlaykin trail by the lake's moraine, about 2 mi, flat", "Mount Howard summit loops from the gondola"]),
    leg("Days 9–10", "Wallowa Lake", "Farragut", "4.5–5 hr · ~240 mi", "Hwy 3 north over Rattlesnake Grade → Lewiston → US 95 via Moscow → Coeur d'Alene → Athol",
        "Lewiston riverfront; Coeur d'Alene's lakefront park and boardwalk",
        "Farragut State Park, on Lake Pend Oreille · Idaho State Parks reservations · showers",
        ["Beaver Bay swimming beach", "Museum at the Brig (WWII naval training station history)", "Silverwood Theme Park is 15 min away"],
        ["Shoreline trail sections along the lake"],
        "Rattlesnake Grade on Hwy 3 is steep and winding; take it slow."),
    leg("Days 11–13", "Farragut", "Fish Creek / Lake McDonald", "4 hr · ~240 mi", "US 95 north via Sandpoint and Bonners Ferry → US 2 east via Libby → Kalispell → West Glacier",
        "Sandpoint's lakeside downtown; Kootenai Falls swinging bridge near Libby",
        "Fish Creek, Glacier NP (on Lake McDonald) · Recreation.gov, 6-month rolling · showers · open late May to early Sept (2026 dates)",
        ["Colored stones on Lake McDonald's beaches at Apgar", "Drive Going-to-the-Sun Road to Logan Pass (go early or take the shuttle)"],
        ["Trail of the Cedars, 0.9 mi boardwalk", "Avalanche Lake, 4.6 mi", "Hidden Lake Overlook from Logan Pass, 2.7 mi"],
        "Three nights here, so one full day can go to Going-to-the-Sun Road."),
    leg("Days 14–16", "Fish Creek / Lake McDonald", "Many Glacier", "2.5–3 hr · ~75 mi", "Going-to-the-Sun Road over Logan Pass → St. Mary → US 89 north to Babb → Many Glacier Road",
        "Logan Pass, Wild Goose Island overlook, St. Mary visitor center",
        "Many Glacier, Glacier NP · Recreation.gov, 6-month rolling · open mid-June to mid-Sept (2026 dates) · no showers (pay showers at Swiftcurrent Motor Inn)",
        ["Boat ride across Swiftcurrent Lake and Lake Josephine", "Watch for moose at Fishercap Lake and bears on the slopes (with binoculars)"],
        ["Swiftcurrent Lake loop, 2.5 mi, flat", "Redrock Falls, 3.6 mi", "Grinnell Lake with the boats, about 2 mi of walking"],
        "Go-to-the-Sun Road's 21-ft limit applies on this leg; your van fits."),
    leg("Days 17–18", "Many Glacier", "Lake Como / Bitterroot", "5.5–6 hr · ~325 mi", "US 89 → East Glacier → US 2 over Marias Pass → Kalispell → US 93 via Polson and Missoula → Hamilton",
        "Flathead Lake cherry stands (late July); Missoula's riverfront carousel",
        "Lake Como, Bitterroot NF, near Darby · Recreation.gov (check which loops take reservations) · lake beach and swimming",
        ["Swim at the Lake Como beach", "Daly Mansion in Hamilton"],
        ["Lake Como loop (choose a section)", "Blodgett Canyon Overlook, about 1.6 mi"],
        "Missoula is a good lunch break about two-thirds of the way."),
    leg("Days 19–20", "Lake Como / Bitterroot", "Redfish Lake / Sawtooths", "4 hr · ~210 mi", "US 93 south over Lost Trail Pass → Salmon → Challis → Hwy 75 to Stanley",
        "Salmon for groceries; Sacajawea Interpretive Center in Salmon",
        "Redfish Lake campgrounds (Outlet, Glacier View, Point), Sawtooth NRA · Recreation.gov · beach at the lodge",
        ["Swim and paddle at Redfish Lake's beaches", "Boat shuttle across the lake from the lodge", "Stanley for an ice cream stop"],
        ["Fishhook Creek, 4.4 mi, flat meadow walk", "Stanley Lake to Lady Face Falls, about 5 mi"]),
    leg("Days 21–22", "Redfish Lake / Sawtooths", "Lamoille Canyon / Ruby Mountains", "6 hr · ~345 mi", "Hwy 75 over Galena Summit → Ketchum → Shoshone → Twin Falls → US 93 → Wells → I-80 → Elko",
        "Galena Summit overlook; Shoshone Falls in Twin Falls",
        "Thomas Canyon, Lamoille Canyon (Humboldt-Toiyabe NF) · Recreation.gov · 7,600 ft, cool nights",
        ["Drive the 12-mile Lamoille Canyon Scenic Byway", "Mountain goats on the cliffs (binoculars)"],
        ["Island Lake, 4.4 mi", "Lamoille Lake, about 3.8 mi"],
        "Longest day of the trip; Twin Falls is the halfway stop."),
    leg("Days 23–24", "Lamoille Canyon / Ruby Mountains", "Donner Lake", "5.5–6 hr · ~390 mi", "I-80 west via Elko, Winnemucca, Lovelock and Reno → Truckee",
        "Winnemucca for lunch; Reno's Truckee River walk",
        "Donner Memorial State Park · ReserveCalifornia, 6 months ahead · beach on Donner Lake",
        ["Swim at China Cove beach", "Emigrant Trail Museum", "Truckee's historic downtown"],
        ["Lakeside Interpretive Trail, about 2.5 mi, flat"]),
    leg("Day 25", "Donner Lake", "Home", "3.5–4 hr · ~220 mi", "I-80 west over Donner Pass → Auburn → Sacramento → I-80 → 680", "", "", [], []),
]

K_LEGS = [
    leg("Days 1–2", "Home", "Washoe Lake", "4–4.5 hr · ~270 mi", "680 → I-80 east over Donner Pass → Reno → I-580 south",
        "Truckee or Auburn Old Town for lunch",
        "Washoe Lake State Park, between Carson City and Reno · Nevada State Parks",
        ["Virginia City's wooden-sidewalk main street (30 min)", "Nevada State Railroad Museum in Carson City"],
        ["Washoe Lake shoreline and dunes"]),
    leg("Days 3–4", "Washoe Lake", "Lamoille Canyon / Ruby Mountains", "5 hr · ~340 mi", "I-580 → Reno → I-80 east via Lovelock and Winnemucca → Elko → Hwy 227 to Lamoille",
        "Winnemucca for lunch; Elko's Northeastern Nevada Museum",
        "Thomas Canyon, Lamoille Canyon (Humboldt-Toiyabe NF) · Recreation.gov · 7,600 ft, cool nights",
        ["Drive the 12-mile Lamoille Canyon Scenic Byway", "Mountain goats on the cliffs (binoculars)"],
        ["Island Lake, 4.4 mi", "Lamoille Lake, about 3.8 mi"]),
    leg("Days 5–6", "Lamoille Canyon / Ruby Mountains", "City of Rocks", "4–4.5 hr · ~205 mi", "I-80 east to Wells → US 93 north → Idaho back roads via Oakley to Almo",
        "Wells for fuel; last services are thin after that",
        "City of Rocks National Reserve (or Castle Rocks State Park next door) · Idaho State Parks reservations · granite towers and California Trail history",
        ["Scramble among the granite boulders", "Find the 1850s pioneer names written in axle grease at Camp Rock"],
        ["Window Arch, a short walk", "Short loops among the towers near camp"],
        "Quiet, starry and far from crowds; a good reset before the national parks."),
    leg("Days 7–9", "City of Rocks", "Gros Ventre / Grand Teton", "5 hr · ~280 mi", "Back roads to Burley → I-84/I-86 → Pocatello → I-15 → Idaho Falls → US 26 via Swan Valley → Victor → Teton Pass → Jackson",
        "Idaho Falls riverwalk and greenbelt; Jackson's town square with elk-antler arches",
        "Gros Ventre, Grand Teton NP · Recreation.gov, 6-month rolling · biggest park campground, with moose along the river · open late April to early Oct (2026 dates)",
        ["Mormon Row barns with the Tetons behind", "Jenny Lake boat shuttle", "Watch for moose and bison along the Gros Ventre River"],
        ["Taggart Lake, 3 mi", "String Lake loop, 3.7 mi", "Hidden Falls via the Jenny Lake boat, 1.2 mi"],
        "Teton Pass has 10% grades; use low gears going down to Wilson."),
    leg("Days 10–12", "Gros Ventre / Grand Teton", "Madison / Old Faithful", "3 hr · ~120 mi", "US 89/191 north via Moose and Colter Bay → Yellowstone South Entrance → West Thumb → Old Faithful → Madison",
        "Colter Bay on Jackson Lake; West Thumb Geyser Basin boardwalk",
        "Madison, Yellowstone NP · Recreation.gov from 2027 · by the Madison River with bison and elk in the meadow · no showers",
        ["Old Faithful eruption (predicted times at the visitor center)", "Grand Prismatic Spring from the boardwalk and the overlook", "Junior Ranger badge"],
        ["Upper Geyser Basin boardwalk, up to 3 mi", "Grand Prismatic Overlook, 1.2 mi", "Fairy Falls, 5 mi, flat"],
        "Go to Old Faithful and Grand Prismatic early; owners say parking is hard after noon."),
    leg("Days 13–14", "Madison / Old Faithful", "Canyon Village", "45 min · ~26 mi", "Norris → Canyon (stop at Norris Geyser Basin on the way)",
        "Norris Geyser Basin boardwalks",
        "Canyon, Yellowstone NP · Recreation.gov from 2027 · open May 28–Sept 19 in 2027 · showers and laundry",
        ["Grand Canyon of the Yellowstone viewpoints (Artist Point, Lookout Point)", "Hayden Valley at dawn or dusk for bison and maybe wolves", "Lamar Valley wildlife (about 1.25 hr)"],
        ["Brink of the Lower Falls, 0.8 mi (steep)", "North Rim trail sections, paved", "Mount Washburn, 6.4 mi (adults or carrier)"],
        "Short drive, so this leg can be a full day of sightseeing on the way."),
    leg("Days 15–16", "Canyon Village", "Craters of the Moon", "4–4.5 hr · ~230 mi", "Norris → Madison → West Yellowstone → US 20 via Ashton → Rexburg → Hwy 33 → Arco",
        "Mesa Falls Scenic Byway near Ashton (Upper Mesa Falls boardwalk); Arco's 'number hill'",
        "Lava Flow Campground, Craters of the Moon NM · Recreation.gov · sites tucked between lava flows · hot by day in summer",
        ["Junior Ranger and the visitor center's lava exhibits", "Seven-mile Loop Road with short paved walks"],
        ["Inferno Cone, 0.4 mi (steep cinders)", "Caves trail and Indian Tunnel (free cave permit at the visitor center)"]),
    leg("Days 17–18", "Craters of the Moon", "Water Canyon / Winnemucca", "6–6.5 hr · ~400 mi", "US 20 → Carey → Shoshone → Twin Falls → US 93 → Wells → I-80 west via Elko",
        "Shoshone Falls in Twin Falls; Elko for lunch",
        "Water Canyon Recreation Area (BLM), just above Winnemucca · free, first-come",
        ["Creekside shade in the canyon", "Winnemucca for groceries and laundry"],
        ["Water Canyon creekside walk"],
        "Longest day; a pure travel stop. Swap for a night at Lamoille again if you'd rather."),
    leg("Days 19–20", "Water Canyon / Winnemucca", "Donner Lake", "3.5–4 hr · ~245 mi", "I-80 west via Lovelock and Reno → Truckee",
        "Reno's Truckee River walk",
        "Donner Memorial State Park · ReserveCalifornia, 6 months ahead · beach on Donner Lake",
        ["Swim at China Cove beach", "Emigrant Trail Museum", "Truckee's historic downtown"],
        ["Lakeside Interpretive Trail, about 2.5 mi, flat"]),
    leg("Day 21", "Donner Lake", "Home", "3.5–4 hr · ~220 mi", "I-80 west over Donner Pass → Auburn → Sacramento → I-80 → 680", "", "", [], []),
]

PLANS = [
 dict(key="J", name="Glacier by way of Oregon and Idaho", tag="Lassen · Bend · Painted Hills · Wallowas · Glacier · Sawtooths · Ruby Mountains",
      nights="24 nights", month="Mid-July–Aug", group="later2", chip="Going-to-the-Sun Road: 21-ft limit (you fit)", warn=False, color="#3d6fb0",
      route=route_for("J", J_STOPS), hl=["California", "Oregon", "Idaho", "Montana", "Nevada"], stops=J_STOPS,
      why="Glacier is about 1,000 miles from home, so this is a 3.5-week trip that keeps every drive to about 6 hours or less and spends 2–3 nights everywhere. Out through Oregon's Painted Hills and Wallowa Mountains and the Idaho lakes; six nights in Glacier split between Lake McDonald and Many Glacier; home through the Bitterroot, the Sawtooths and Nevada's Ruby Mountains.",
      forumTitle="Before you book", forum=GLACIER_FORUM, legs=J_LEGS),
 dict(key="K", name="Yellowstone and Grand Teton", tag="Washoe Lake · Ruby Mountains · City of Rocks · Grand Teton · Yellowstone · Craters of the Moon",
      nights="20 nights", month="Late June–Aug or Sept", group="later2", chip="Book Yellowstone ~6 months out", warn=False, color="#b5651d",
      route=route_for("K", K_STOPS), hl=["California", "Nevada", "Idaho", "Wyoming"], stops=K_STOPS,
      why="Across Nevada on I-80 with a stop in the Ruby Mountains, Idaho's City of Rocks, then three nights each at Grand Teton and on Yellowstone's geyser side plus two at Canyon for the waterfalls and wildlife. Home past the lava fields of Craters of the Moon.",
      forumTitle="Before you book", forum=YELLOW_FORUM, legs=K_LEGS),
]

R, RB, L_, LB = ("r", -10), ("r", 22), ("l", -10), ("l", 22)
LAB = {"J": [L_, L_, R, R, L_, L_, R, R, R, R, L_], "K": [L_, R, R, R, R, R, LB, L_, LB]}
TOWNS = [("Boise", -116.20, 43.62), ("Missoula", -114.0, 46.87), ("Spokane", -117.43, 47.66), ("Kalispell", -114.31, 48.20),
         ("Idaho Falls", -112.03, 43.49), ("Jackson", -110.76, 43.48), ("Elko", -115.76, 40.83), ("Twin Falls", -114.46, 42.56),
         ("Reno", -119.81, 39.53), ("Lewiston", -117.02, 46.42), ("Bozeman", -111.04, 45.68)]
EAT = {
 ("J",0): ["Red Bluff: small historic downtown by the Sacramento River", "Redding: Turtle Bay Exploration Park and Sundial Bridge for a toddler break"],
 ("J",1): ["Picnic at Burney Falls", "Klamath Falls: lakeside Veterans Memorial Park"],
 ("J",2): ["Bend's Old Mill District before you leave", "Prineville: small downtown and a city park"],
 ("J",3): ["Baker City: walkable historic Main Street", "Joseph: main street of bronze sculptures and cafes"],
 ("J",4): ["Lewiston: riverfront levee parkway", "Coeur d'Alene: lakefront City Park with a big playground"],
 ("J",5): ["Sandpoint: walkable downtown by the lake", "Whitefish (25 min from West Glacier): walkable downtown"],
 ("J",6): ["St. Mary: small store and cafes at the east entrance", "Picnic at Swiftcurrent Lake"],
 ("J",7): ["Missoula: downtown riverfront and the hand-carved carousel", "Hamilton: small main street"],
 ("J",8): ["Salmon: riverside town for groceries", "Stanley: tiny mountain town with a few cafes"],
 ("J",9): ["Ketchum: walkable downtown", "Twin Falls: Shoshone Falls park and visitor center"],
 ("J",10): ["Winnemucca: groceries and a park", "Reno: Truckee River walk downtown"],
 ("J",11): ["Truckee: historic downtown", "Auburn Old Town, just off I-80"],
 ("K",0): ["Truckee: historic downtown for lunch", "Auburn Old Town, just off I-80"],
 ("K",1): ["Winnemucca: a stretch-your-legs stop", "Elko: Northeastern Nevada Museum and downtown"],
 ("K",3): ["Idaho Falls: riverwalk and greenbelt", "Jackson: town square with the elk-antler arches"],
 ("K",4): ["Colter Bay Village on Jackson Lake", "Old Faithful village for supplies"],
 ("K",6): ["West Yellowstone: groceries and the Grizzly & Wolf Discovery Center", "Arco: tiny town for fuel before the lava fields"],
 ("K",7): ["Twin Falls: Shoshone Falls park", "Elko for lunch"],
 ("K",8): ["Reno: Truckee River walk", "Truckee: historic downtown"],
}

SEASON = {
 "J": {"spring": (0, "Going-to-the-Sun Road and Many Glacier are closed or snowbound; the Wallowas and Sawtooths still have snow."),
       "june":   (1, "Risky: Logan Pass often opens only in late June or early July, and Many Glacier campground opens mid-June."),
       "summer": (3, "Best: mid-July to August has every road open and the warmest lakes; watch for wildfire smoke in August."),
       "fall":   (1, "Early September is quiet and beautiful, but Fish Creek and Many Glacier campgrounds close in early-to-mid September and nights drop below freezing.")},
 "K": {"spring": (0, "Yellowstone's campgrounds open in May, but nights are below freezing and many high roads and trails still have snow."),
       "june":   (2, "Good in late June: baby bison and elk, waterfalls full, fewer crowds than July; expect cold nights and maybe snow early in the month."),
       "summer": (3, "Best weather and everything open, but the busiest time; get to the big sights early."),
       "fall":   (2, "September after Labor Day: crowds drop and the elk rut begins; Canyon closes mid-September and nights are freezing.")},
}

# ---------------- hikes for the new stops ----------------
NEW_HIKES = {
 "CLYDE": ("John Day Fossil Beds (Painted Hills and Sheep Rock)", [
   ("Painted Cove Trail", 0.25, None, E, "Boardwalk loop past red and gold clay hills", None, None),
   ("Painted Hills Overlook Trail", 0.5, 100, E, "Short walk to the classic view of the striped hills", None, None),
   ("Island in Time Trail", 1.3, 200, E, "Into a blue-green badlands canyon with fossil replicas", None, None),
   ("Carroll Rim Trail", 1.6, 400, M, "Steady climb to a view over the whole Painted Hills", None, None),
   ("Blue Basin Overlook Trail", 3.25, 600, M, "Loop above the blue-green basin at Sheep Rock", None, None)]),
 "WALLOWA": ("Wallowa Lake and Joseph", [
   ("Wallowa Lake Tramway and Mount Howard summit loops", 2.5, 200, E, "Gondola to 8,150 ft, then easy summit paths with views of the Wallowas", None, None),
   ("Iwetemlaykin trail", 2.0, 100, E, "Flat paths on the moraine at the lake's north end, with views of the mountains", None, None),
   ("Wallowa Lake shoreline at the state park", 1.0, None, E, "Beach and lakeside paths right by camp", None, None)]),
 "FARR": ("Farragut State Park and Lake Pend Oreille", [
   ("Farragut shoreline trail sections", 2.0, 100, E, "Forest paths along the lake's south end", None, None),
   ("Beaver Bay beach", None, None, A, "Swimming beach in the park", None, None),
   ("Museum at the Brig", None, None, A, "WWII naval training station history, in the park", None, None)]),
 "GLACW": ("Glacier NP, Lake McDonald and Logan Pass", [
   ("Trail of the Cedars", 0.9, None, E, "Flat boardwalk loop through old cedars to a gorge", None, None),
   ("Avalanche Lake", 4.6, 730, M, "Forest climb to a lake under waterfall-streaked cliffs", None, None),
   ("Hidden Lake Overlook", 2.7, 540, M, "Boardwalk and stairs from Logan Pass through meadows to the overlook", None, None),
   ("Rocky Point", 1.9, 200, E, "Short loop from Fish Creek to a rocky viewpoint over Lake McDonald", None, None),
   ("Apgar beach and village", None, None, A, "Colored stones and a calm swimming beach at the lake's foot", None, None)]),
 "GLACE": ("Glacier NP, Many Glacier and St. Mary", [
   ("Swiftcurrent Lake Nature Trail", 2.5, 100, E, "Flat loop around the lake past Many Glacier Hotel", None, None),
   ("Redrock Falls", 3.6, 200, E, "Easy valley walk past Fishercap Lake (moose) to red-rock cascades", None, None),
   ("Grinnell Lake with the boats", 2.0, 100, E, "Two boat rides, then a short walk to a turquoise lake", None, None),
   ("Apikuni Falls", 1.8, 700, M, "Short, steep climb to a tall waterfall", None, None),
   ("St. Mary and Virginia Falls", 3.6, 300, E, "Two waterfalls off Going-to-the-Sun Road on the east side", None, None),
   ("Fishercap Lake", 0.6, None, E, "Short walk to a pond where moose often feed", None, None)]),
 "COMO": ("Lake Como and the Bitterroot Valley", [
   ("Lake Como beach", None, None, A, "Swimming beach and picnic area at the campground", None, None),
   ("Blodgett Canyon Overlook", 1.6, 450, E, "Short climb to a view into a granite canyon near Hamilton", None, None),
   ("Lake Como loop (a section)", 3.0, 150, E, "Lakeshore path; do as much as you like", None, None)]),
 "SAWTOOTH": ("Redfish Lake, Stanley and the Sawtooths", [
   ("Fishhook Creek", 4.4, 300, E, "Flat walk to a meadow facing the Sawtooth peaks", None, None),
   ("Stanley Lake to Lady Face Falls", 5.0, 300, E, "Along the lake and creek to a waterfall", None, None),
   ("Redfish Lake boat shuttle and inlet beach", None, None, A, "Boat from the lodge to the far end of the lake", None, None),
   ("Bench Lakes", 7.8, 1200, M, "Climb above Redfish Lake to quiet lakes under Mount Heyburn", None, None)]),
 "RUBY": ("Lamoille Canyon, Ruby Mountains", [
   ("Island Lake", 4.4, 800, M, "Switchbacks from the road end to a lake in a high cirque", None, None),
   ("Lamoille Lake", 3.8, 1000, M, "Ruby Crest Trail past the Dollar Lakes to Lamoille Lake", None, None),
   ("Lamoille Canyon Scenic Byway pullouts", None, None, A, "12-mile glacier-carved canyon drive with short walks", None, None)]),
 "DONNER": ("Donner Lake and Donner Summit", [
   ("Lakeside Interpretive Trail", 2.5, None, E, "Flat lakeside path at Donner Memorial State Park", None, None),
   ("Summit Lake", 4.4, 400, E, "Easy PCT stretch from Donner Summit to a small lake", None, None),
   ("Emigrant Trail Museum", None, None, A, "Donner Party and railroad history at the state park", None, None)]),
 "CITY": ("City of Rocks and Castle Rocks", [
   ("Window Arch", 0.4, None, E, "Short walk to a granite arch", None, None),
   ("Camp Rock pioneer signatures", None, None, A, "California Trail names written in axle grease", None, None),
   ("Boulder scrambling near camp", None, None, A, "Low granite domes and slabs, great for toddlers with a spotter", None, None)]),
 "TETON": ("Grand Teton NP", [
   ("Taggart Lake", 3.0, 400, E, "Through aspens to a lake right under the Grand Teton", None, None),
   ("String Lake loop", 3.7, 300, E, "Around a shallow, warmish lake; good for wading", None, None),
   ("Hidden Falls via the Jenny Lake boat", 1.2, 200, E, "Boat across Jenny Lake, then a short walk to a waterfall", None, None),
   ("Inspiration Point via the Jenny Lake boat", 2.0, 450, M, "Past Hidden Falls to a view over Jenny Lake", None, None),
   ("Colter Bay Lakeshore Trail", 2.0, None, E, "Flat loop on a peninsula in Jackson Lake", None, None),
   ("Swan Lake and Heron Pond", 3.0, 100, E, "Ponds with moose, beavers and pelicans near Colter Bay", None, None)]),
 "YELLW": ("Yellowstone, Old Faithful and the geyser basins", [
   ("Upper Geyser Basin boardwalk", 3.0, None, E, "Old Faithful to Morning Glory Pool past dozens of geysers", None, None),
   ("Grand Prismatic Overlook", 1.2, 200, E, "From the Fairy Falls trailhead to the classic view of Grand Prismatic", None, None),
   ("Midway Geyser Basin boardwalk", 0.8, None, E, "Boardwalk beside Grand Prismatic and Excelsior Geyser", None, None),
   ("Fountain Paint Pot", 0.5, None, E, "Short boardwalk with bubbling mud pots", None, None),
   ("Observation Point", 1.1, 200, E, "Short climb for a view of Old Faithful erupting", None, None),
   ("Fairy Falls", 5.0, 100, E, "Flat walk past the overlook to a 200-ft waterfall", None, None),
   ("Mystic Falls", 2.4, 250, E, "From Biscuit Basin to a 70-ft waterfall", None, None)]),
 "YELLC": ("Yellowstone, Canyon and Hayden Valley", [
   ("North Rim viewpoints (Lookout and Grand View Points)", 1.0, 100, E, "Paved viewpoints over the Grand Canyon of the Yellowstone", None, None),
   ("Brink of the Lower Falls", 0.8, 600, M, "Short but steep switchbacks to the top of the 308-ft falls", None, None),
   ("Artist Point", 0.2, None, E, "Classic view of the Lower Falls, steps from the lot", None, None),
   ("Norris Geyser Basin boardwalks", 2.2, None, E, "The park's hottest geyser basin; stay on the boardwalk", None, None),
   ("Storm Point", 2.3, 100, E, "Flat loop to a point on Yellowstone Lake; marmots and bison", None, None),
   ("Mount Washburn from Dunraven Pass", 6.4, 1400, M, "Steady climb to a lookout with views over the whole park", None, None),
   ("Hayden and Lamar valley wildlife", None, None, A, "Bison, elk and sometimes wolves and bears; go at dawn or dusk", None, None)]),
 "CRMO": ("Craters of the Moon NM", [
   ("Inferno Cone", 0.4, 160, M, "Short, steep cinder walk to a view over the lava fields", None, None),
   ("Caves trail and Indian Tunnel", 1.6, 100, E, "Paved path to lava tubes; free cave permit at the visitor center", None, None),
   ("North Crater Flow", 0.3, None, E, "Short paved loop over fresh-looking lava", None, None),
   ("Devils Orchard", 0.5, None, E, "Paved loop among lava fragments", None, None)]),
 "WATR": ("Water Canyon near Winnemucca", [
   ("Water Canyon creekside walk", 1.0, 100, E, "Shady creek walk by the BLM camp", None, None)]),
}
NEW_EXTRA = {
 "GLACW": [("Highline Trail to Haystack Pass", 7.2, 1700, H, "Cliff-edge trail from Logan Pass with huge views (exposed ledge)")],
 "GLACE": [("Iceberg Lake", 9.7, 1450, M, "Wildflowers and a lake with icebergs into August"),
           ("Grinnell Glacier", 10.6, 1600, H, "Climb to the glacier and its lake; 7.6 mi with the boats")],
 "SAWTOOTH": [("Sawtooth Lake from Iron Creek", 10.0, 1700, H, "Big alpine lake under Mount Regan")],
 "RUBY": [("Liberty Pass", 7.2, 1600, H, "Ruby Crest Trail past Lamoille Lake to the pass")],
 "TETON": [("Cascade Canyon via the Jenny Lake boat", 9.0, 1100, M, "Past Inspiration Point into a canyon under the Grand Teton")],
 "YELLW": [("Purple Mountain", 6.0, 1500, M, "Steady climb near Madison to views of the Gibbon and Firehole valleys")],
 "DONNER": [("Castle Peak", 6.6, 2100, H, "Rocky summit above Donner Summit")],
 "WALLOWA": [("Aneroid Lake", 12.0, 3000, H, "Long climb up the East Fork Wallowa River to an alpine lake")],
}
NEW_STOP_AREA = {
 "Clyde Holliday / John Day": "CLYDE", "Wallowa Lake": "WALLOWA", "Farragut": "FARR", "Fish Creek / Lake McDonald": "GLACW",
 "Many Glacier": "GLACE", "Lake Como / Bitterroot": "COMO", "Redfish Lake / Sawtooths": "SAWTOOTH",
 "Lamoille Canyon / Ruby Mountains": "RUBY", "Donner Lake": "DONNER", "City of Rocks": "CITY", "Gros Ventre / Grand Teton": "TETON",
 "Madison / Old Faithful": "YELLW", "Canyon Village": "YELLC", "Craters of the Moon": "CRMO", "Water Canyon / Winnemucca": "WATR",
}

DESC = {
 "Painted Cove Trail": "A short boardwalk loop at the Painted Hills Unit that gets you close to the crumbly red, yellow and purple clay hills. Stroller-friendly; stay on the boardwalk, the clay is fragile.",
 "Painted Hills Overlook Trail": "From the main Painted Hills parking area, a short, nearly flat path to the classic overlook of the striped hills. Best in late afternoon light; no shade.",
 "Island in Time Trail": "In the Sheep Rock Unit's Blue Basin, a gentle gravel trail up a narrow canyon of blue-green claystone, with fossil replicas along the way. Hot and shadeless at midday.",
 "Carroll Rim Trail": "Across the road from the Painted Hills Overlook, a steady climb to a rim with a view over the whole colored-hills area. Exposed and hot; go early.",
 "Blue Basin Overlook Trail": "A loop that climbs out of Blue Basin and circles the rim above it. Longer and hotter than Island in Time; carry water.",
 "Wallowa Lake Tramway and Mount Howard summit loops": "A steep gondola ride from the lake's south end to Mount Howard at about 8,150 ft, then easy summit paths with views of Wallowa Lake and the peaks. Check operating dates and buy tickets on site.",
 "Iwetemlaykin trail": "Flat paths on the moraine at Wallowa Lake's north end near Joseph, a Nez Perce heritage site with views down the lake to the mountains.",
 "Wallowa Lake shoreline at the state park": "Beach and lakeside paths right by the campground, with paddle-boat and kayak rentals nearby in summer.",
 "Farragut shoreline trail sections": "Forested paths along the south end of Lake Pend Oreille inside Farragut State Park; pick a short section from Beaver Bay or the visitor area.",
 "Beaver Bay beach": "The state park's swimming beach on Lake Pend Oreille, with a sandy shore and picnic area.",
 "Museum at the Brig": "The former brig of Farragut Naval Training Station, now a museum about the WWII base that trained nearly 300,000 sailors here.",
 "Trail of the Cedars": "A flat boardwalk and paved loop through old western red cedars and hemlocks along Avalanche Creek, with a view into the red-rock gorge. Wheelchair and stroller friendly; very busy midday.",
 "Avalanche Lake": "Starts on Trail of the Cedars, then climbs steadily through forest to a lake ringed by cliffs and waterfalls. Popular; go early. Carrier recommended.",
 "Hidden Lake Overlook": "From Logan Pass, a boardwalk and then stairs climb through alpine meadows (often with mountain goats) to an overlook of Hidden Lake. Snow can linger into July; Logan Pass parking had a 3-hour limit in 2026.",
 "Rocky Point": "A short loop from Fish Creek Campground to a rocky knob over Lake McDonald, through areas that burned in 2003.",
 "Apgar beach and village": "At the foot of Lake McDonald: the famous colored stones, a calm beach, ice cream and the visitor center.",
 "Swiftcurrent Lake Nature Trail": "A flat loop around Swiftcurrent Lake past the historic Many Glacier Hotel, with peak views all the way.",
 "Redrock Falls": "From the Swiftcurrent trailhead, an easy walk up the valley past Fishercap and Redrock lakes (watch for moose) to cascades over red rock.",
 "Grinnell Lake with the boats": "Take the boat across Swiftcurrent Lake, walk a short portage, take a second boat across Lake Josephine, then walk to a turquoise lake under Grinnell Glacier's cliffs. Book boat tickets ahead.",
 "Apikuni Falls": "A short but steep trail from Many Glacier Road up to a tall falls; rocky footing near the top.",
 "St. Mary and Virginia Falls": "From the St. Mary Falls shuttle stop on Going-to-the-Sun Road, through burned forest to two waterfalls; Virginia Falls is a tall, spraying cascade.",
 "Fishercap Lake": "A short side path off the Swiftcurrent trail to a pond where moose often feed early and late in the day.",
 "Lake Como beach": "Swimming beach and picnic area at Lake Como's dam end, by the campground.",
 "Blodgett Canyon Overlook": "Near Hamilton, a short climb to a viewpoint looking into Blodgett Canyon's granite walls. Little shade.",
 "Lake Como loop (a section)": "A trail circles Lake Como; walk as much of the shoreline as you like from the campground.",
 "Fishhook Creek": "From the Redfish Lake trailhead, a nearly flat trail along Fishhook Creek to a big meadow facing Horstmann Peak and the Sawtooths.",
 "Stanley Lake to Lady Face Falls": "From Stanley Lake, an easy trail along the shore and up the creek to a viewpoint of Lady Face Falls.",
 "Redfish Lake boat shuttle and inlet beach": "A shuttle boat from Redfish Lake Lodge crosses the lake to the inlet, with beaches and trails at the far end. Check the schedule at the lodge.",
 "Bench Lakes": "A steady climb from Redfish Lake to a string of lakes on a bench under Mount Heyburn, with views back over Redfish Lake.",
 "Island Lake": "From the end of Lamoille Canyon road, switchbacks climb to a lake in a high cirque. High elevation (about 9,700 ft at the lake); take it slow.",
 "Lamoille Lake": "The start of the Ruby Crest Trail from the road end, past the Dollar Lakes to Lamoille Lake below Liberty Pass. High elevation.",
 "Lamoille Canyon Scenic Byway pullouts": "A 12-mile paved road into a glacier-carved canyon, with pullouts, picnic areas and short interpretive walks.",
 "Lakeside Interpretive Trail": "A flat path along Donner Lake's shore in Donner Memorial State Park, with beaches along the way.",
 "Summit Lake": "From the Pacific Crest Trail trailhead near Castle Peak, an easy, gently rolling walk to a small lake.",
 "Emigrant Trail Museum": "The state park's visitor center, covering the Donner Party, the Emigrant Trail and the transcontinental railroad over Donner Pass.",
 "Window Arch": "A short walk to a granite arch at City of Rocks; lots of easy rock scrambling around it.",
 "Camp Rock pioneer signatures": "Names and dates painted in axle grease by California Trail emigrants in the 1850s, still visible on the rock.",
 "Boulder scrambling near camp": "Low granite domes and slabs around the campsites, good for a toddler with a spotter.",
 "Taggart Lake": "From the Taggart Lake trailhead, through aspens and a burned area to a lake right under the Grand Teton. One of the park's best short hikes.",
 "String Lake loop": "A loop around String Lake, shallow and warmer than the others, with sandy spots for wading.",
 "Hidden Falls via the Jenny Lake boat": "Take the Jenny Lake boat shuttle across the lake, then a short walk up to Hidden Falls. Buy shuttle tickets at the dock.",
 "Inspiration Point via the Jenny Lake boat": "Continue past Hidden Falls up rocky switchbacks to a view over Jenny Lake and the valley.",
 "Colter Bay Lakeshore Trail": "A flat loop on a peninsula in Jackson Lake from Colter Bay Village, with mountain views across the water.",
 "Swan Lake and Heron Pond": "Near Colter Bay, an easy loop past two ponds with moose, beavers, trumpeter swans and pelicans.",
 "Upper Geyser Basin boardwalk": "From Old Faithful, boardwalks and paved paths run past Castle, Grand and Riverside geysers to Morning Glory Pool. Stay on the boardwalk; the ground is thin and scalding.",
 "Grand Prismatic Overlook": "From the Fairy Falls trailhead, a flat path and a short climb to the overlook for the famous rainbow view of Grand Prismatic Spring.",
 "Midway Geyser Basin boardwalk": "A short boardwalk loop beside Grand Prismatic Spring and Excelsior Geyser's steaming crater. Parking fills by mid-morning.",
 "Fountain Paint Pot": "A short boardwalk loop with bubbling mud pots, fumaroles and frequently erupting geysers.",
 "Observation Point": "A short climb from the Upper Geyser Basin to a hill overlooking Old Faithful.",
 "Fairy Falls": "Past the Grand Prismatic Overlook on a flat old road, then through young lodgepole pines to a 200-ft waterfall.",
 "Mystic Falls": "From Biscuit Basin, a gentle trail up the Little Firehole River to a 70-ft falls.",
 "North Rim viewpoints (Lookout and Grand View Points)": "Paved paths and short drives along the North Rim of the Grand Canyon of the Yellowstone, with views of the Lower Falls.",
 "Brink of the Lower Falls": "Short but steep switchbacks down to a platform right at the top of the 308-ft Lower Falls. The climb back up is the hard part.",
 "Artist Point": "On the South Rim, the classic viewpoint of the Lower Falls and the yellow canyon walls, steps from the parking lot.",
 "Norris Geyser Basin boardwalks": "Boardwalk loops through Porcelain Basin and Back Basin, the park's hottest and most acidic area. Stay on the boardwalk.",
 "Storm Point": "A flat loop through meadow and forest to a rocky point on Yellowstone Lake; marmots on the rocks and bison in the meadow.",
 "Mount Washburn from Dunraven Pass": "A steady climb on an old road to a fire lookout at 10,243 ft with views over the whole park; bighorn sheep are common. Windy and cold on top.",
 "Hayden and Lamar valley wildlife": "Big open valleys with bison herds, elk and sometimes wolves and grizzlies. Bring binoculars and go at dawn or dusk.",
 "Inferno Cone": "A short, steep walk up loose cinders to the top of a cinder cone with a view over the lava fields and the Pioneer Mountains.",
 "Caves trail and Indian Tunnel": "A paved path to several lava tubes; Indian Tunnel is the biggest and easiest. Get a free cave permit at the visitor center first, and bring a flashlight.",
 "North Crater Flow": "A short paved loop over one of the youngest lava flows in the monument.",
 "Devils Orchard": "A paved loop among chunks of crater wall rafted in by lava.",
 "Water Canyon creekside walk": "A short walk along the creek by the BLM campsites in Water Canyon, just above Winnemucca.",
 "Highline Trail to Haystack Pass": "From Logan Pass along a cliff-edge ledge (with a handrail cable), then across meadows to the pass. Not for small children.",
 "Iceberg Lake": "A gradual climb through wildflower meadows to a lake under a cirque wall, often with floating ice into August.",
 "Grinnell Glacier": "A long climb above Grinnell Lake to the glacier and its milky lake. Shorter with the two boat rides.",
 "Sawtooth Lake from Iron Creek": "A long climb to the largest lake in the Sawtooths, under Mount Regan.",
 "Liberty Pass": "The Ruby Crest Trail past the Dollar Lakes and Lamoille Lake to Liberty Pass at about 10,450 ft.",
 "Cascade Canyon via the Jenny Lake boat": "Past Hidden Falls and Inspiration Point into a long canyon under the Grand Teton, with moose in the meadows.",
 "Purple Mountain": "A steady climb from near Madison Junction to a summit view over the Gibbon and Firehole rivers.",
 "Castle Peak": "A climb from Donner Summit to the rocky top of Castle Peak; the last part is a scramble.",
 "Aneroid Lake": "A long climb up the East Fork of the Wallowa River to an alpine lake.",
}

def install():
    HK.HIKES.update(NEW_HIKES)
    for k, v in NEW_EXTRA.items(): HK.EXTRA.setdefault(k, []).extend(v)
    HK.STOP_AREA.update(NEW_STOP_AREA)
    for n, d in DESC.items(): HD.D.setdefault(n, (d, ""))
    SE.SEASON.update(SEASON)
