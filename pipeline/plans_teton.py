"""Plan Z: a Grand Teton loop by way of the Ruby Mountains and Bear Lake, home past Craters of the Moon and Sun Valley. Imported by build_page.py."""
import hikes as HK, hike_desc as HD, seasons as SE
import vias
from plans_jk import DONN, WASH, GROS, WATR, LAMO

E, M, H = "Easy", "Moderate", "Hard"
A = "Activity"

def leg(days, frm, to, drive, route, way, camp, todo, hikes, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo, hikes=hikes, note=note)

HOME = (-121.90, 37.43)
BEAR = (-111.349, 41.843)   # Rendezvous Beach, Bear Lake SP (Utah)
COLT = (-110.642, 43.904)   # Colter Bay Campground
KETCH = (-114.426, 43.787)  # North Fork Campground, north of Ketchum

vias.T.update(dict(Montello=(-114.19, 41.26), Wendover=(-114.04, 40.74), SaltLake=(-111.89, 40.76), ParkCity=(-111.50, 40.73),
                   Woodruff=(-111.16, 41.52), Randolph=(-111.18, 41.67), GardenCity=(-111.39, 41.95), Montpelier=(-111.30, 42.32),
                   Afton=(-110.93, 42.72), Alpine=(-111.04, 43.17), HobackJct=(-110.73, 43.33), Moran=(-110.51, 43.84),
                   Hailey=(-114.32, 43.52)))
vias.V.update({
 ('Z', 0): 'Fairfield Sacramento Auburn Truckee', ('Z', 1): 'Truckee Reno Winnemucca Elko', ('Z', 2): 'Elko Wells Wendover SaltLake ParkCity Woodruff Randolph',
 ('Z', 3): 'GardenCity Montpelier Afton Alpine HobackJct JacksonWY Moose', ('Z', 4): 'Moran',
 ('Z', 5): 'JacksonWY Wilson Victor SwanValley IdahoFalls Arco Carey Hailey Ketchum', ('Z', 6): 'Ketchum Hailey Shoshone TwinFalls Jackpot Wells Elko Winnemucca',
 ('Z', 7): 'Winnemucca Lovelock Reno', ('Z', 8): 'Reno Truckee Auburn Sacramento Fairfield',
})

def route_for(key, stops):
    pts = [HOME]
    for i, end in enumerate([s[1] for s in stops] + [HOME]):
        pts += [vias.T[n] for n in vias.V[(key, i)].split()] + [end]
    return pts

Z_STOPS = [("Donner Lake", DONN), ("Lamoille Canyon / Ruby Mountains", LAMO), ("Bear Lake", BEAR), ("Colter Bay / Jackson Lake", COLT),
           ("Gros Ventre / Grand Teton", GROS), ("Wood River / Ketchum", KETCH), ("Water Canyon / Winnemucca", WATR), ("Washoe Lake", WASH)]

Z_LEGS = [
    leg("Days 1–2", "Home", "Donner Lake", "4 hr · ~220 mi", "680 → I-80 east via Sacramento and Auburn → Truckee",
        "Auburn Old Town, just off I-80",
        "Donner Memorial State Park · ReserveCalifornia, 6 months ahead · beach on Donner Lake",
        ["Swim at China Cove beach", "Emigrant Trail Museum", "Truckee's historic downtown"],
        ["Lakeside Interpretive Trail, about 2.5 mi, flat"]),
    leg("Days 3–4", "Donner Lake", "Lamoille Canyon / Ruby Mountains", "5.5–6 hr · ~355 mi", "I-80 east via Reno, Lovelock and Winnemucca → Elko → Hwy 227 to Lamoille",
        "Winnemucca for lunch; Elko's Northeastern Nevada Museum",
        "Thomas Canyon, Lamoille Canyon (Humboldt-Toiyabe NF) · Recreation.gov · 7,600 ft, cool nights",
        ["Drive the 12-mile Lamoille Canyon Scenic Byway", "Mountain goats on the cliffs (binoculars)"],
        ["Island Lake, 4.4 mi", "Lamoille Lake, about 3.8 mi"]),
    leg("Days 5–6", "Lamoille Canyon / Ruby Mountains", "Bear Lake", "6–6.5 hr · ~395 mi",
        "I-80 east via Wells and Wendover across the Salt Flats → Salt Lake City → up Parleys Canyon past Park City → Hwy 16 north via Woodruff and Randolph → Laketown",
        "Bonneville Salt Flats rest area east of Wendover; Park City's Main Street for lunch",
        "Rendezvous Beach, Bear Lake State Park (Utah) · Utah State Parks reservations (ReserveAmerica), about 4 months ahead · four campgrounds behind a long, shallow sand beach; Birch loop is closest to the water · open about May 1 to late Oct",
        ["Beach day on the shallow, turquoise water (warm enough to swim by July)", "Raspberry shakes in Garden City", "Minnetonka Cave tour near St. Charles, Idaho"],
        ["Limber Pine Nature Trail, 1.3 mi", "Rendezvous Beach shoreline walk"],
        "The longest drive on the way out, and Utah is an hour ahead. Book Rendezvous Beach the morning the 4-month window opens for July."),
    leg("Days 7–9", "Bear Lake", "Colter Bay / Jackson Lake", "4.5 hr · ~200 mi",
        "US-89 north along the lake via Garden City and Montpelier → Star Valley (Afton, Alpine) → Snake River Canyon → Hoback Junction → Jackson → Moose → Teton Park Road past Jenny Lake → Colter Bay",
        "Afton's elk-antler arch over Main Street; Jackson's town square; the Jenny Lake overlooks on the Teton Park Road",
        "Colter Bay Campground, Grand Teton NP · Recreation.gov, 6-month rolling window at 8 AM Mountain · open about mid-May to late Sept · a short walk to Jackson Lake; showers, laundry, grocery and visitor center in the village (the marina was closed in 2026). Signal Mountain, on the lake 9 miles south, is the other pick",
        ["Swim and splash at the Colter Bay swimming beach", "Jackson Lake Lodge's window wall and huckleberry shakes", "Ranger programs and Junior Ranger at the Colter Bay visitor center", "Oxbow Bend at dawn for moose and the Mount Moran reflection"],
        ["Colter Bay Lakeshore Trail, 2 mi, flat", "Swan Lake and Heron Pond, 3 mi", "String Lake loop, 3.7 mi"],
        "Forum members say US-89 through Montpelier and Star Valley is easy for any size rig."),
    leg("Days 10–12", "Colter Bay / Jackson Lake", "Gros Ventre / Grand Teton", "1 hr · ~30 mi", "US-89/191 south via Oxbow Bend, Moran and Antelope Flats → Gros Ventre Road",
        "Oxbow Bend; Mormon Row barns on the way in",
        "Gros Ventre, Grand Teton NP · Recreation.gov, 6-month rolling · biggest park campground, with moose along the river · open about late April to Oct 10 (2026 dates)",
        ["Mormon Row barns with the Tetons behind", "Jenny Lake boat shuttle", "Menors Ferry and the Chapel of the Transfiguration", "Jackson's town square with its elk-antler arches"],
        ["Taggart Lake, 3 mi", "Hidden Falls via the Jenny Lake boat, 1.2 mi", "Schwabacher Landing, about 1 mi, flat"],
        "Gros Ventre is about 10 minutes from the Craig Thomas visitor center and 20 from Jackson."),
    leg("Days 13–14", "Gros Ventre / Grand Teton", "Wood River / Ketchum", "5–5.5 hr · ~270 mi",
        "Jackson → WY-22 over Teton Pass → Victor → ID-31 over Pine Creek Pass → Swan Valley → US-26 → Idaho Falls → US-20 to Arco → Craters of the Moon → Carey → ID-75 through Hailey and Ketchum",
        "Craters of the Moon visitor center and the Loop Road (about 1.5 hr before Ketchum); Idaho Falls greenbelt",
        "North Fork Campground, Sawtooth NRA, 8 miles north of Ketchum · Recreation.gov (26 of 28 sites reservable) · aspens and cottonwoods on the Big Wood River, with the Harriman Trail out of camp. Wood River campground, 2 miles on, is first-come",
        ["Sawtooth NRA visitor center and nature trail, half a mile away", "Day trip over Galena Summit to Redfish Lake's beach under the Sawtooths (about 1 hr)", "Ketchum's walkable downtown and the Sun Valley pond"],
        ["Harriman Trail along the Big Wood River (go as far as you like)", "Fishhook Creek at Redfish Lake, 4.4 mi"],
        "Teton Pass has 10% grades; use low gears going down to Victor. Some RVers skip it, but a 20-ft van is fine."),
    leg("Days 15–16", "Wood River / Ketchum", "Water Canyon / Winnemucca", "6.5–7 hr · ~385 mi",
        "ID-75 south → Shoshone → US-93 → Twin Falls → Jackpot → Wells → I-80 west via Elko → Winnemucca",
        "Shoshone Falls in Twin Falls (the halfway break); Elko for a late lunch",
        "Water Canyon Recreation Area (BLM), just above Winnemucca · free, first-come",
        ["Creekside shade in the canyon", "Winnemucca for groceries and laundry"],
        ["Water Canyon creekside walk"],
        "The longest day of the trip; plan a long lunch at Shoshone Falls."),
    leg("Days 17–18", "Water Canyon / Winnemucca", "Washoe Lake", "4 hr · ~230 mi", "I-80 west via Lovelock → Reno → I-580 south",
        "Reno's Truckee River walk",
        "Washoe Lake State Park, between Carson City and Reno · Nevada State Parks",
        ["Virginia City's wooden-sidewalk main street (30 min)", "Nevada State Railroad Museum in Carson City"],
        ["Washoe Lake shoreline and dunes"]),
    leg("Day 19", "Washoe Lake", "Home", "4.5–5 hr · ~270 mi", "I-580 → Reno → I-80 west over Donner Pass → Auburn → Sacramento → I-80 → 680", "", "", [], []),
]

Z_FORUM = [
    "The Tetons need no strenuous hiking: the Mormon Row barns, the chapel and the scenic drives are the highlights, and Gros Ventre is about 10 minutes from the visitor center and Jackson (iRV2).",
    "Early June brings fewer crowds and baby animals in Grand Teton, and roads stay open if it snows (iRV2).",
    "Colter Bay has two separate options, a no-hookup campground and a full-hookup RV park; most photos online show the campground (iRV2).",
    "From southeast Idaho to Jackson, US-89 and US-30 through Montpelier are good roads for any size rig, with Bear Lake and Garden City as the side trip (iRV2).",
    "The Swan Valley highway (US-26) from Jackson toward Idaho Falls is one of the prettiest drives in the region (Expedition Portal).",
    "On one full western loop, Idaho's Sawtooths were the biggest 'wow'; the Sawtooth NRA has many Forest Service campgrounds between Ketchum and Stanley (Expedition Portal, iRV2).",
    "All Grand Teton campgrounds are reservation-only on Recreation.gov, 6 months ahead on a rolling basis (NPS, Grand Teton Lodge Company).",
]

PLANS = [
 dict(key="Z", name="Grand Teton by way of Bear Lake", tag="Donner Lake · Ruby Mountains · Bear Lake · Colter Bay · Jenny Lake · Mormon Row · Craters of the Moon · Sun Valley",
      nights="18 nights", month="July–Aug (or early Sept)", group="later2", chip="Book Teton sites 6 months out", warn=False, color="#0f766e",
      route=route_for("Z", Z_STOPS), hl=["California", "Nevada", "Utah", "Idaho", "Wyoming"], stops=Z_STOPS,
      why="A Grand Teton trip with six nights in the park: three at Colter Bay on Jackson Lake and three at Gros Ventre near Jackson. It gets there a different way from the Yellowstone and Grand Teton loop, across Nevada to the Ruby Mountains and then to the beach at turquoise Bear Lake on the Utah–Idaho line, and comes home over Teton Pass, past Craters of the Moon and the Sun Valley side of the Sawtooths. Every drive is 7 hours or less.",
      forumTitle="From the van forums", forum=Z_FORUM, legs=Z_LEGS),
]

R, RB, L_, LB = ("r", -10), ("r", 22), ("l", -10), ("l", 22)
LAB = {"Z": [L_, R, R, ("l", -30), LB, L_, L_, LB]}
TOWNS = [("Salt Lake City", -111.89, 40.76), ("Logan", -111.83, 41.73), ("Ketchum", -114.37, 43.68)]
EAT = {
 ("Z", 0): ["Auburn Old Town, just off I-80", "Truckee: historic downtown for dinner"],
 ("Z", 1): ["Winnemucca: The Martin Hotel, family-style Basque since 1898 (big shared sides)", "Elko: Ogi Deli for Basque sandwiches, including a vegetarian one"],
 ("Z", 2): ["Park City: Main Street for lunch and a stroll (30 min past Salt Lake)", "Garden City: LaBeau's raspberry shakes (open Memorial Day to mid-October)", "Garden City: Ruca's for espresso and Danish aebleskivers"],
 ("Z", 3): ["Afton: lunch on Main Street under the elk-antler arch", "Jackson: Lotus Cafe, organic with lots of vegetarian and vegan dishes (140 N Cache St)", "Colter Bay Village: grocery store and restaurants"],
 ("Z", 4): ["Jackson Lake Lodge: huckleberry shakes in front of the 60-ft windows", "Dornan's in Moose: pizza with a Teton view deck", "Jackson: The Bunnery for breakfast; Calico (Italian with a big lawn for kids)"],
 ("Z", 5): ["Victor: huckleberry shakes at the Victor Emporium", "Idaho Falls: picnic by the falls on the Snake River Greenbelt", "Ketchum: KB's (big vegetarian burrito menu), Rickshaw (veg-friendly Southeast Asian small plates) or Java on Fourth for breakfast"],
 ("Z", 6): ["Twin Falls: picnic at Shoshone Falls park", "Winnemucca: The Martin Hotel"],
 ("Z", 7): ["Reno midtown: Great Full Gardens, big vegetarian and vegan menu (555 S Virginia St)"],
 ("Z", 8): ["Truckee: historic downtown", "Auburn Old Town, just off I-80"],
}
SEASON = {
 "Z": {"spring": (0, "Too early: Grand Teton campgrounds open in May with freezing nights, and Lamoille Canyon still has snow."),
       "june":   (2, "Late June works: fewer crowds and baby animals in the Tetons (Colter Bay opens about May 21), but Bear Lake is still cold for swimming."),
       "summer": (3, "Best: Bear Lake is warm by July and raspberries ripen in August; book Teton sites the morning they open, 6 months out."),
       "fall":   (2, "Early September is quieter and the aspens start to turn; Colter Bay closes late September and Rendezvous Beach about Oct 20.")},
}

NEW_HIKES = {
 "BEARLAKE": ("Bear Lake", [
   ("Rendezvous Beach shoreline walk", 1.0, None, E, "Flat walk on the long sand beach in front of the campground; the water stays shallow far out", None, None),
   ("Limber Pine Nature Trail", 1.3, 160, E, "Loop at the top of Logan Canyon to a huge old limber pine, with views down to the lake (35 min from camp)", None, None),
   ("Minnetonka Cave", None, None, A, "Guided cave tour above St. Charles, Idaho; lots of stairs and cool inside, so bring a jacket", None, None),
   ("Garden City raspberry shakes", None, None, A, "Bear Lake is famous for raspberries; Raspberry Days is in early August", None, None)]),
 "COLTER": ("Colter Bay and Jackson Lake", [
   ("Colter Bay Lakeshore Trail", 2.0, 50, E, "Flat loop around a small peninsula with Mount Moran across Jackson Lake", None, None),
   ("Swan Lake and Heron Pond", 3.0, 150, E, "Lily-pad ponds with trumpeter swans, beaver lodges and sometimes moose", None, None),
   ("String Lake loop", 3.7, 250, E, "Around a shallow, warm lake at the foot of the Tetons; good for wading", None, None),
   ("Oxbow Bend", None, None, A, "Pullout on the Snake River for moose, otters and pelicans; best at dawn", None, None),
   ("Jackson Lake Lodge", None, None, A, "Huge windows facing the Tetons, huckleberry shakes, and Willow Flats overlook out back", None, None)]),
 "KETCHUM": ("Ketchum and the Sawtooth NRA", [
   ("Harriman Trail", 2.0, 50, E, "Flat gravel trail along the Big Wood River past North Fork campground; go as far as you like", None, None),
   ("Sawtooth NRA visitor center", None, None, A, "Small museum, nature trail and Junior Ranger, half a mile from camp", None, None),
   ("Fishhook Creek, Redfish Lake", 4.4, 300, E, "Gentle trail to a meadow under Horstmann Peak (1 hr away over Galena Summit)", None, None),
   ("Redfish Lake beach", None, None, A, "Sandy beach and lodge with the Sawtooths behind", None, None),
   ("Galena Summit overlook", None, None, A, "Pullout with the whole Sawtooth Range and the Salmon River headwaters", None, None)]),
}
NEW_EXTRA = {
 "BEARLAKE": [("Wind Cave, Logan Canyon", 3.6, 1000, M, "Steep switchbacks to a wind-carved limestone arch")],
 "KETCHUM": [("Bench Lakes, Redfish Lake", 8.0, 1500, M, "Climb above Redfish Lake to a chain of alpine lakes")],
 "COLTER": [("Hermitage Point", 9.0, 300, M, "Long, gentle loop from Colter Bay through meadows and ponds to a point on Jackson Lake")],
}
NEW_STOP_AREA = {"Bear Lake": "BEARLAKE", "Colter Bay / Jackson Lake": "COLTER", "Wood River / Ketchum": "KETCHUM"}

def install():
    HK.HIKES.update(NEW_HIKES)
    for k, v in NEW_EXTRA.items(): HK.EXTRA.setdefault(k, []).extend(v)
    HK.STOP_AREA.update(NEW_STOP_AREA)
    SE.SEASON.update(SEASON)
