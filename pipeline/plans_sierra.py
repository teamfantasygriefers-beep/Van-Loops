"""Plans L, M, N: more Sierra loops built from van-forum recommendations. Imported by build_page.py."""
import hikes as HK, hike_desc as HD, seasons as SE
import vias

E, M, H = "Easy", "Moderate", "Hard"
A = "Activity"

def leg(days, frm, to, drive, route, way, camp, todo, hikes, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo, hikes=hikes, note=note)

HOME = (-121.90, 37.43)
PINE = (-119.995, 38.198); GREEN = (-119.275, 38.112); BENT = (-118.535, 37.800); ALP = (-120.008, 38.477)
SARD = (-120.617, 39.618); PLUM = (-120.700, 39.752); LOON = (-120.322, 38.985)
KERN = (-118.430, 35.810); TUTT = (-118.125, 36.565); BISH = (-118.600, 37.230); CONV = (-118.855, 37.590)

vias.T.update(dict(Sonora=(-120.38, 37.98), SonoraPass=(-119.636, 38.328), Coleville=(-119.51, 38.57), Markleeville=(-119.78, 38.69),
                   EbbettsPass=(-119.824, 38.544), Arnold=(-120.35, 38.25), AngelsCamp=(-120.55, 38.07), Sattley=(-120.43, 39.62),
                   Graeagle=(-120.62, 39.77), TahoeCity=(-120.14, 39.17), MeeksBay=(-120.12, 39.04), IceHouse=(-120.38, 38.78),
                   Kernville=(-118.42, 35.75), BigPine=(-118.29, 37.16), Lancaster=(-118.14, 34.70)))
vias.V.update({
 ('L', 0): 'Manteca Oakdale Sonora', ('L', 1): 'SonoraPass Bridgeport', ('L', 2): 'Bridgeport LeeVining MonoMills',
 ('L', 3): 'MonoMills Bridgeport Coleville MonitorPass Markleeville EbbettsPass', ('L', 4): 'Arnold AngelsCamp Stockton Tracy',
 ('M', 0): 'Fairfield Sacramento Auburn Truckee Sattley', ('M', 1): 'Graeagle', ('M', 2): 'Graeagle Truckee TahoeCity MeeksBay Placerville IceHouse',
 ('M', 3): 'IceHouse Placerville Sacramento Fairfield',
 ('N', 0): 'Gilroy Pacheco Chowchilla Fresno Bakersfield LakeIsabella', ('N', 1): 'Kernville WalkerPass Olancha', ('N', 2): 'Independence BigPine Bishop',
 ('N', 3): 'Bishop', ('N', 4): 'LeeVining TiogaPass CraneFlat Groveland Oakdale Manteca Livermore',
})
vias.V[('M', 2)] = 'Graeagle Truckee TahoeCity MeeksBay IceHouse'

def route_for(key, stops):
    pts = [HOME]
    for i, end in enumerate([s[1] for s in stops] + [HOME]):
        pts += [vias.T[n] for n in vias.V[(key, i)].split()] + [end]
    return pts

L_STOPS = [("Pinecrest Lake", PINE), ("Green Creek / Bodie", GREEN), ("Benton Hot Springs", BENT), ("Lake Alpine / Ebbetts Pass", ALP)]
M_STOPS = [("Sardine Lake / Lakes Basin", SARD), ("Plumas-Eureka", PLUM), ("Loon Lake", LOON)]
N_STOPS = [("Kernville / Kern River", KERN), ("Tuttle Creek / Lone Pine", TUTT), ("Bishop Creek", BISH), ("Convict Lake", CONV)]

L_LEGS = [
    leg("Days 1–2", "Home", "Pinecrest Lake", "3 hr · ~145 mi", "680/580 → 205 → Oakdale → Hwy 108 through Sonora",
        "Sonora's Gold Rush main street; Columbia State Historic Park (10 min off 108) for a stagecoach and gold panning",
        "Pinecrest, Stanislaus NF · Recreation.gov · a short walk to the lake's sandy beach · popular, so book early",
        ["Swim and paddle at Pinecrest's beach", "Rent a paddle boat at the marina"],
        ["Pinecrest Lake loop, 4 mi, flat"],
        "A short first day; owners suggest Pinecrest as an easy weekend from the South Bay too."),
    leg("Days 3–4", "Pinecrest Lake", "Green Creek / Bodie", "2–2.5 hr · ~85 mi", "Hwy 108 over Sonora Pass (9,624 ft; grades up to 26%) → 395 south → Bridgeport → Green Creek Rd",
        "Sonora Pass summit; Leavitt Meadows on the way down",
        "Green Creek, Humboldt-Toiyabe NF, near Bridgeport · Recreation.gov · up a graded dirt road; creekside sites",
        ["Bodie State Historic Park ghost town (last 3 mi gravel)", "Twin Lakes shore", "Bridgeport's little main street"],
        ["Green Lake, about 5.6 mi", "Twin Lakes shoreline"],
        "Use low gears on Sonora Pass, which van owners on the forums specifically flag for the descent. Green Creek is an owner favorite with Bodie close by."),
    leg("Days 5–6", "Green Creek / Bodie", "Benton Hot Springs", "2 hr · ~85 mi", "395 south → Lee Vining → Hwy 120 east past Mono Lake and Mono Mills → Benton",
        "Mono Lake South Tufa (short boardwalk); Mono Basin visitor center in Lee Vining",
        "The Inn at Benton Hot Springs: about a dozen campsites, each with its own spring-fed soaking tub · reserve with the inn · dry camping",
        ["Soak in your private tub under dark skies", "Mono Lake tufa walk on the way"],
        ["Mono Lake South Tufa, 1 mi"],
        "Owners recommend Benton's tub sites; the water is very hot at the source, so test it and watch the toddler closely."),
    leg("Days 7–8", "Benton Hot Springs", "Lake Alpine / Ebbetts Pass", "3.5 hr · ~170 mi", "Hwy 120 west → 395 north past Bridgeport → Hwy 89 over Monitor Pass → Markleeville → Hwy 4 west over Ebbetts Pass",
        "Monitor Pass views; Markleeville's general store; Grover Hot Springs SP pool (5 min off the route)",
        "Lake Alpine campgrounds (West Shore, Pine Marten, Silver Tip), Stanislaus NF · Recreation.gov · lakeside at 7,300 ft",
        ["Swim and paddle at Lake Alpine", "Calaveras Big Trees on the way home"],
        ["Lake Alpine shoreline", "Calaveras Big Trees North Grove, 1.7 mi"],
        "Hwy 4 between Lake Alpine and Markleeville is steep (up to 24%), narrow and winding; the Forest Service advises against vehicles over 25 ft. Your 19.6-ft van fits, so go slow."),
    leg("Day 9", "Lake Alpine / Ebbetts Pass", "Home", "3–3.5 hr · ~170 mi", "Hwy 4 west via Arnold and Angels Camp → Stockton → 205 → 680", "", "", [], []),
]
M_LEGS = [
    leg("Days 1–2", "Home", "Sardine Lake / Lakes Basin", "4.5 hr · ~260 mi", "680 → I-80 east → Truckee → Hwy 89 north → Sattley → Hwy 49 → Gold Lake Hwy",
        "Auburn Old Town; Truckee's historic downtown; Sierra City on Hwy 49",
        "Sardine Lake or Salmon Creek campground, Tahoe NF · Recreation.gov · under the Sierra Buttes",
        ["Sand Pond swimming beach", "Lower Sardine Lake under the Buttes"],
        ["Frazier Falls, 1 mi, paved", "Sand Pond Interpretive Trail, 1 mi"]),
    leg("Days 3–4", "Sardine Lake / Lakes Basin", "Plumas-Eureka", "30–45 min · ~22 mi", "Gold Lake Hwy north → Graeagle → County Road A-14 to Johnsville",
        "Graeagle's mill pond and old company town",
        "Upper Jamison Creek, Plumas-Eureka State Park · ReserveCalifornia, 6 months ahead · open about Memorial Day to Labor Day · trailheads at camp",
        ["Gold-mining museum and stamp mill at the park", "Madora and Eureka lakes"],
        ["Madora Lake loop, 1.6 mi", "Jamison Falls and Grass Lake, about 4 mi"],
        "Owners point to Graeagle, Plumas NF and Lake Davis as a good stop between Lassen and Tahoe."),
    leg("Days 5–6", "Plumas-Eureka", "Loon Lake", "3.5–4 hr · ~155 mi", "Hwy 89 south → Truckee → Tahoe City → West Shore (Hwy 89) → Hwy 50 → Ice House Road",
        "Tahoe's west shore: Sugar Pine Point or Emerald Bay overlook",
        "Loon Lake campground, Crystal Basin (Eldorado NF) · Recreation.gov · at the end of the road west of Tahoe, at 6,400 ft",
        ["Paddle on the granite-ringed lake", "Union Valley's paved bike path"],
        ["Loon Lake shoreline and granite slabs"],
        "A van owner used Loon Lake, at the end of the road west of Tahoe, for a shakedown camp."),
    leg("Day 7", "Loon Lake", "Home", "4 hr · ~215 mi", "Ice House Road → Hwy 50 → Placerville → Sacramento → I-80 → 680", "", "", [], []),
]
N_LEGS = [
    leg("Days 1–2", "Home", "Kernville / Kern River", "5.5 hr · ~330 mi", "101 → 152 over Pacheco Pass → 99 south → Bakersfield → Hwy 178 up the Kern River Canyon → Lake Isabella → Kernville",
        "Kern River Canyon; Kernville's riverside park",
        "Kern River campgrounds north of Kernville (Fairview, Camp 3), Sequoia NF · Recreation.gov · on the river; also shoreline camping at Lake Isabella",
        ["Riverside Park in Kernville", "Trail of 100 Giants (about 1 hr up the Western Divide Hwy)"],
        ["Trail of 100 Giants, 1.3 mi, paved"],
        "In fall the Kern runs low and warm days are still common."),
    leg("Days 3–4", "Kernville / Kern River", "Tuttle Creek / Lone Pine", "2.5–3 hr · ~130 mi", "Hwy 178 over Walker Pass → Hwy 14 → 395 north via Olancha",
        "Fossil Falls (short walk); Lone Pine's film museum",
        "Tuttle Creek, BLM, under Mt. Whitney · first-come and cheap · or dispersed in the Alabama Hills with the free permit",
        ["Alabama Hills arches and movie-set rocks", "Whitney Portal drive for the waterfall and fishing pond"],
        ["Mobius Arch Loop, 0.6 mi", "Lone Pine Lake (adults or carrier)"],
        "Alabama Hills dispersed camping now requires a free permit (owners on the forums confirm)."),
    leg("Days 5–6", "Tuttle Creek / Lone Pine", "Bishop Creek", "1.5 hr · ~80 mi", "395 north via Independence and Big Pine → Bishop → Hwy 168 west up Bishop Creek",
        "Erick Schat's Bakery in Bishop; Manzanar National Historic Site",
        "Bishop Creek Canyon campgrounds (Sabrina, Intake 2, Bishop Park), Inyo NF · Recreation.gov for some · aspens turn gold here in late September to mid-October",
        ["Aspen color drives up to Lake Sabrina, North Lake and South Lake", "Ancient Bristlecone Pine Forest day trip (about 1.5 hr each way via Big Pine)",
         "Fish Slough petroglyphs north of Bishop"],
        ["Bristlecone Discovery Trail, 1 mi", "Lake Sabrina to Blue Lake, 6 mi"],
        "Owners recommend the Bristlecone forest and Fish Slough petroglyphs on a Bishop stop."),
    leg("Days 7–8", "Bishop Creek", "Convict Lake", "1 hr · ~55 mi", "Hwy 168 → 395 north",
        "Bishop for groceries; McGee Creek turnout",
        "Convict Lake, Inyo NF · Recreation.gov · free dump and water fill (owners) · at 7,600 ft; nights can drop well below freezing in October",
        ["Convict Lake loop and boat rentals", "Hot Creek Geological Site (look, no swimming)"],
        ["Convict Lake Loop, 2.5 mi"],
        "A van owner measured 15°F at Convict Lake in cold weather; bring warm bedding for fall."),
    leg("Day 9", "Convict Lake", "Home", "5–5.5 hr · ~245 mi", "395 north → Lee Vining → Tioga Pass through Yosemite → Hwy 120 → 580/680",
        "Tuolumne Meadows, Olmsted Point", "", [], [],
        "Tioga Pass closes with the first big storm, often in November. If it's closed, go home via Monitor Pass and Hwy 88 (about 6 hr)."),
]

PLANS = [
 dict(key="L", name="Sonora Pass, Bodie and Ebbetts Pass", tag="Pinecrest · Sonora Pass · Bodie · Benton Hot Springs · Monitor and Ebbetts passes",
      nights="8 nights", month="July–Sept", group="sierra", chip="No Tioga needed; narrow Hwy 4", warn=False, color="#5b8c3a",
      route=route_for("L", L_STOPS), hl=["California", "Nevada"], stops=L_STOPS,
      why="A loop over two of the Sierra's quietest passes. Out on Hwy 108 to Pinecrest and over Sonora Pass, then the Bridgeport side for Bodie, the private hot-spring tubs at Benton, and home over Monitor and Ebbetts passes with a night at Lake Alpine. No drive is longer than 4 hours.",
      forumTitle="From the van forums", forum=[
        "Caltrans opens Ebbetts (SR-4) and Sonora (SR-108) each spring. In 2019 late storms kept them shut over Memorial Day; in 2022 both opened May 12 (Sprinter-Source).",
        "Green Creek, near Bridgeport, is an owner favorite with Bodie close by (Expedition Portal).",
        "Benton Hot Springs has about a dozen campsites with private spring-fed tubs on Hwy 120 (Sprinter-Source).",
        "After a record-snow winter the Bodie road didn't open until about July 3, so late June is a gamble after a big winter (Expedition Portal).",
        "Bootleg campground on 395, about 10 mi south of Walker, is a quiet backup with paved roads, water and flush toilets (iRV2).",
        "Bear boxes are mandatory; a black bear folded a car door at French Meadows to reach a cooler (Van Living Forum)."], legs=L_LEGS),
 dict(key="M", name="Lakes Basin and Plumas", tag="Sardine Lakes · Sierra Buttes · Plumas-Eureka · Tahoe's west shore · Loon Lake",
      nights="6 nights", month="Late June–Aug", group="sierra", chip="Short drives; fewer crowds than Tahoe", warn=False, color="#2f7f8f",
      route=route_for("M", M_STOPS), hl=["California"], stops=M_STOPS,
      why="The northern Sierra's lake country, north of Tahoe's crowds: the Sardine Lakes under the Sierra Buttes, gold-mining history and trailheads at Plumas-Eureka, then down Tahoe's west shore to granite-ringed Loon Lake. The longest drive is the first one, about 4.5 hours; one is just 30–45 minutes.",
      forumTitle="From the van forums", forum=[
        "Owners point to Graeagle, Plumas NF and Lake Davis as good camping between Lassen and Tahoe (Sprinter-Source).",
        "Loon Lake, at the end of the road west of Tahoe, made a good shakedown camp (Expedition Portal).",
        "After heavy winters, high roads around Tahoe (like the Jackson Meadows road north of Truckee) were still snowbound on June 10, so wait until late June after a big snow year (Expedition Portal).",
        "Plumas-Eureka's Upper Jamison Creek campground opens about Memorial Day and closes after Labor Day; reservations open 6 months ahead.",
        "A bear left a paw print on a member's van door at Fallen Leaf Lake, so use the bear boxes even in a hard-sided van (Sprinter-Source)."], legs=M_LEGS),
 dict(key="N", name="Eastern Sierra fall color and the Bristlecones", tag="Kern River · Lone Pine · Bishop Creek aspens · Ancient Bristlecones · Convict Lake · Tioga",
      nights="8 nights", month="Late Sept–mid Oct", group="sierra", chip="Peak aspens; Tioga open until first big storm", warn=False, color="#c48a1c",
      route=route_for("N", N_STOPS), hl=["California"], stops=N_STOPS,
      why="A fall loop timed for the Eastern Sierra's aspens: up the Kern River Canyon to Kernville, over Walker Pass to Lone Pine, then Bishop Creek for the gold aspens and a day trip to the 4,000-year-old bristlecone pines, Convict Lake, and home over Tioga before it closes.",
      forumTitle="From the van forums", forum=[
        "Members call 395 through the Owens Valley one of the best drives in the country (Sprinter-Source).",
        "Alabama Hills and Death Valley now require free permits for dispersed camping; Tuttle Creek is the cheap campground (Sprinter-Source, Van Living Forum).",
        "Bishop: Erick Schat's Bakery, the Ancient Bristlecone Pine Forest and the Fish Slough petroglyphs are owner picks (ProMaster Forum, Expedition Portal).",
        "Convict Lake has a free dump and water fill; in cold weather one owner measured 15°F there (iRV2, Expedition Portal).",
        "Download offline maps for the Eastern Sierra; Google Maps sometimes picks rough routes (ProMaster Forum).",
        "Wildfire smoke can fill the Eastern Sierra in late summer; by late September it is usually clearer (ProMaster Forum)."], legs=N_LEGS),
]

R, RB, L_, LB = ("r", -10), ("r", 22), ("l", -10), ("l", 22)
LAB = {"L": [L_, R, R, L_], "M": [R, R, L_], "N": [L_, R, L_, R]}
TOWNS = [("Sonora", -120.38, 37.98), ("Bridgeport", -119.23, 38.26), ("Bishop", -118.40, 37.36), ("Bakersfield", -119.02, 35.37), ("Truckee", -120.18, 39.33)]
EAT = {
 ("L", 0): ["Columbia State Historic Park: Gold Rush town with stagecoach rides and gold panning", "Sonora: walkable historic main street"],
 ("L", 1): ["Picnic at the Sonora Pass summit", "Bridgeport: small main street and a park on the river"],
 ("L", 2): ["Lee Vining: Mono Basin visitor center and a few cafes", "Mono Lake South Tufa picnic"],
 ("L", 3): ["Topaz Lodge on 395 for a meal stop (a forum tip)", "Markleeville: tiny town with a general store"],
 ("L", 4): ["Arnold: Calaveras Big Trees picnic", "Murphys (10 min off Hwy 4): walkable main street"],
 ("M", 0): ["Auburn Old Town, just off I-80", "Truckee's historic downtown", "Sierra City on Hwy 49"],
 ("M", 1): ["Graeagle: mill pond and a small store"],
 ("M", 2): ["Tahoe City: lakeside park and Fanny Bridge", "Picnic at Sugar Pine Point on the west shore"],
 ("M", 3): ["Placerville: historic main street"],
 ("N", 0): ["Kernville: riverside park and a small main street"],
 ("N", 1): ["Lone Pine: main street, film museum and groceries"],
 ("N", 2): ["Bishop: Erick Schat's Bakery (a forum favorite)", "Big Pine: last stop before the White Mountains road"],
 ("N", 3): ["Mammoth Lakes: groceries and the village"],
 ("N", 4): ["Lee Vining: last services before Tioga", "Groveland: Gold Rush-era main street"],
}
SEASON = {
 "L": {"spring": (0, "Sonora and Ebbetts passes are closed until late May or June, and Bodie's road and the high campgrounds open later."),
       "june":   (1, "Passes are usually open, but after a big winter Bodie's road and the Lake Alpine campgrounds may not open until July."),
       "summer": (3, "Best: passes open, lakes warm enough to swim, Bodie open."),
       "fall":   (2, "September is quiet with aspens near Bridgeport and Monitor Pass late in the month; some Lake Alpine campgrounds close after Labor Day.")},
 "M": {"spring": (0, "The Lakes Basin and Loon Lake roads are snowbound until about June."),
       "june":   (2, "Late June works in a normal year: lakes full, wildflowers, but mosquitoes."),
       "summer": (3, "Best: warm lakes, everything open."),
       "fall":   (1, "Plumas-Eureka's campground closes after Labor Day and nights get cold; quiet if you can find a site.")},
 "N": {"spring": (1, "Kernville and Lone Pine are pleasant, but Bishop Creek and Convict Lake are cold and Tioga is closed (go home via Hwy 88)."),
       "june":   (2, "Good, with Tioga open; Lone Pine and the Kern Valley start getting hot."),
       "summer": (1, "Lone Pine and the Kern Valley are often around 100°F, and wildfire smoke is likely."),
       "fall":   (3, "Its sweet spot: aspens peak late September to mid-October and the valleys cool off; Tioga stays open until the first big storm.")},
}

NEW_HIKES = {
 "PINE": ("Pinecrest Lake and Hwy 108", [
   ("Pinecrest Lake loop", 4.0, 100, E, "Flat loop around the lake with beaches", None, None),
   ("Trail of the Gargoyles", 1.5, 100, E, "Rim viewpoints over volcanic formations off Herring Creek Rd", None, None),
   ("Cleo's Bath", 3.5, 400, M, "Past the far end of Pinecrest Lake to granite pools (scramble at the end)", None, None)]),
 "GREENC": ("Green Creek, Bridgeport and Bodie", [
   ("Bodie ghost town", 1.5, None, E, "Walk the streets of a preserved 1880s mining town", None, None),
   ("Twin Lakes shoreline", 1.5, None, E, "Easy lakeside walking at Twin Lakes near Bridgeport", None, None),
   ("Green Lake", 5.6, 1000, M, "Up Green Creek past aspens to a lake under the peaks", None, None)]),
 "BENT": ("Benton Hot Springs and Mono Lake", [
   ("Benton Hot Springs private tub", None, None, A, "Your campsite's own spring-fed tub; test the temperature", None, None),
   ("Mono Lake South Tufa", 1.0, None, E, "Boardwalk loop among tufa towers", None, None)]),
 "ALPINE": ("Lake Alpine, Ebbetts Pass and Calaveras Big Trees", [
   ("Lake Alpine shoreline", 1.5, 100, E, "Easy path along the lake from the campgrounds", None, None),
   ("Calaveras Big Trees North Grove", 1.7, 100, E, "Flat loop among giant sequoias near Arnold", None, None),
   ("Mosquito Lakes", None, None, A, "Roadside picnic at two little lakes near Ebbetts Pass", None, None)]),
 "LAKESB": ("Lakes Basin and the Sierra Buttes", [
   ("Frazier Falls", 1.0, 100, E, "Paved path to a 176-ft waterfall", None, None),
   ("Sand Pond Interpretive Trail", 1.0, None, E, "Boardwalk loop and swimming pond below the Sardine Lakes", None, None),
   ("Round Lake", 2.6, 400, E, "From the Gold Lake Lodge trailhead to a lake in the Lakes Basin", None, None)]),
 "PLUMAS": ("Plumas-Eureka State Park", [
   ("Madora Lake loop", 1.6, 100, E, "Flat loop around a small lake near the park entrance", None, None),
   ("Eureka Lake", 1.0, 100, E, "Short walk to a lake under Eureka Peak", None, None),
   ("Jamison Falls and Grass Lake", 4.0, 700, M, "From the Jamison Mine site past a waterfall to a lake", None, None),
   ("Plumas-Eureka museum and stamp mill", None, None, A, "Gold-mining history at the park headquarters", None, None)]),
 "LOONL": ("Loon Lake and the Crystal Basin", [
   ("Loon Lake shoreline", 1.5, 100, E, "Granite slabs and coves by the campground", None, None),
   ("Union Valley bike trail", None, None, A, "Paved path along Union Valley Reservoir", None, None)]),
 "KERNV": ("Kernville and the Kern River", [
   ("Trail of 100 Giants", 1.3, None, E, "Paved loop through giant sequoias on the Western Divide Hwy", None, None),
   ("Riverside Park, Kernville", None, None, A, "Lawn and river views in town", None, None)]),
 "BISHC": ("Bishop Creek and the White Mountains", [
   ("Bristlecone Discovery Trail", 1.0, 300, E, "Loop at Schulman Grove among 4,000-year-old bristlecone pines (10,000 ft)", None, None),
   ("Lake Sabrina to Blue Lake", 6.0, 1300, M, "Climb above Lake Sabrina to a granite lake", None, None),
   ("Fish Slough petroglyphs", None, None, A, "Rock art sites on the volcanic tableland north of Bishop", None, None),
   ("Bishop Creek aspen drive", None, None, A, "Pullouts along Hwy 168 to Lake Sabrina, North Lake and South Lake", None, None)]),
}
NEW_EXTRA = {
 "GREENC": [("Barney Lake from Twin Lakes", 8.0, 1200, M, "Up Robinson Creek to a lake below Crown Point")],
 "LAKESB": [("Sierra Buttes Fire Lookout", 5.0, 1500, H, "Steep climb and metal stairs to a lookout at 8,587 ft (exposed)")],
 "BISHC": [("Methuselah Grove trail", 4.5, 900, M, "Loop through the grove of the world's oldest known trees")],
}
NEW_STOP_AREA = {"Pinecrest Lake": "PINE", "Green Creek / Bodie": "GREENC", "Benton Hot Springs": "BENT", "Lake Alpine / Ebbetts Pass": "ALPINE",
                 "Sardine Lake / Lakes Basin": "LAKESB", "Plumas-Eureka": "PLUMAS", "Loon Lake": "LOONL", "Kernville / Kern River": "KERNV",
                 "Tuttle Creek / Lone Pine": "LONE", "Bishop Creek": "BISHC", "Convict Lake": "JUNE"}
DESC = {
 "Pinecrest Lake loop": "A mostly flat trail all the way around Pinecrest Lake, with sandy beaches near the campground and granite slabs on the far side.",
 "Trail of the Gargoyles": "A short rim trail off Herring Creek Road with viewpoints over odd volcanic formations above the South Fork Stanislaus canyon.",
 "Cleo's Bath": "Around Pinecrest Lake and up past the dam to a set of granite pools; the last stretch is a rocky scramble.",
 "Bodie ghost town": "Bodie State Historic Park preserves a gold-mining town left in 'arrested decay', with homes, a church and a stamp mill. The last 3 miles of road are gravel.",
 "Twin Lakes shoreline": "Easy walking along Twin Lakes south of Bridgeport, under the Sawtooth Ridge.",
 "Green Lake": "From Green Creek's road end, a steady climb through aspens and meadows to Green Lake.",
 "Benton Hot Springs private tub": "Each campsite at the Inn at Benton Hot Springs has its own tub fed by natural hot springs. The source is very hot; adjust the flow and supervise children closely.",
 "Mono Lake South Tufa": "A short boardwalk and trail among the limestone tufa towers on Mono Lake's south shore.",
 "Lake Alpine shoreline": "A lakeside path near the Lake Alpine campgrounds, with swimming coves and granite.",
 "Calaveras Big Trees North Grove": "A flat loop through the grove of giant sequoias that made Calaveras Big Trees famous, near Arnold on Hwy 4.",
 "Mosquito Lakes": "Two small lakes right by Hwy 4 near Ebbetts Pass, with picnic tables.",
 "Frazier Falls": "A paved path to a viewpoint of 176-ft Frazier Falls, off the Gold Lake Highway.",
 "Sand Pond Interpretive Trail": "A boardwalk loop through wetlands by Sand Pond, a warm swimming pond below the Sardine Lakes.",
 "Round Lake": "From the Gold Lake Lodge trailhead, an easy climb through the Lakes Basin to Round Lake.",
 "Madora Lake loop": "A flat loop around a small lake near the Plumas-Eureka entrance.",
 "Eureka Lake": "A short walk to a lake below Eureka Peak in Plumas-Eureka State Park.",
 "Jamison Falls and Grass Lake": "From the Jamison Mine site, a trail climbs past Jamison Falls to Grass Lake.",
 "Plumas-Eureka museum and stamp mill": "The park museum and a restored stamp mill from the Plumas-Eureka gold mine.",
 "Loon Lake shoreline": "Granite slabs and coves along Loon Lake near the campground.",
 "Union Valley bike trail": "A paved multi-use path along Union Valley Reservoir in the Crystal Basin.",
 "Trail of 100 Giants": "A paved loop through a grove of giant sequoias in Giant Sequoia National Monument, up the Western Divide Highway from Kernville.",
 "Riverside Park, Kernville": "A grassy park on the Kern River in the middle of Kernville.",
 "Bristlecone Discovery Trail": "A loop at Schulman Grove in the Ancient Bristlecone Pine Forest, at about 10,000 ft. Go slowly at that altitude.",
 "Lake Sabrina to Blue Lake": "From Lake Sabrina, a climb above the lake to Blue Lake in a granite basin.",
 "Fish Slough petroglyphs": "Petroglyph sites on the volcanic tableland north of Bishop; look but don't touch.",
 "Bishop Creek aspen drive": "Hwy 168 up Bishop Creek has pullouts with some of the Eastern Sierra's best aspen color in fall.",
 "Barney Lake from Twin Lakes": "Up Robinson Creek from Twin Lakes to Barney Lake.",
 "Sierra Buttes Fire Lookout": "A steep climb ending in metal stairs to a fire lookout perched on the Sierra Buttes; exposed.",
 "Methuselah Grove trail": "A loop through the grove that holds some of the world's oldest known trees.",
}

def install():
    HK.HIKES.update(NEW_HIKES)
    for k, v in NEW_EXTRA.items(): HK.EXTRA.setdefault(k, []).extend(v)
    HK.STOP_AREA.update(NEW_STOP_AREA)
    for n, d in DESC.items(): HD.D.setdefault(n, (d, ""))
    SE.SEASON.update(SEASON)
