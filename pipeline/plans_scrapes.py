"""Plans U–Y: five road trips picked from the van-forum scrapes (knowledge base). Imported by build_page.py."""
import hikes as HK, hike_desc as HD, seasons as SE
import vias

E, M, H = "Easy", "Moderate", "Hard"
A = "Activity"

def leg(days, frm, to, drive, route, way, camp, todo, hikes, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo, hikes=hikes, note=note)

HOME = (-121.90, 37.43)
BIGSUR = (-121.7835, 36.2507); SANSIM = (-121.1265, 35.5955); MDO = (-120.8790, 35.2735)
BODEGA = (-123.0510, 38.3400); MACK = (-123.7870, 39.4880); HENDY = (-123.4700, 39.0700)
TUTT = (-118.125, 36.565); FURN = (-116.8660, 36.4630); REDR = (-117.9875, 35.3758)
PISMO = (-120.6280, 35.1000); JUMBO = (-116.0630, 33.9920); BORR = (-116.4200, 33.2700)
HODG = (-119.8650, 37.7980); UPINES = (-119.5640, 37.7350); WAWO = (-119.6540, 37.5440)

vias.T.update(dict(Castroville=(-121.76, 36.77), Carmel=(-121.92, 36.54), Lucia=(-121.55, 36.02), RaggedPt=(-121.33, 35.78),
                   Cambria=(-121.08, 35.56), MorroBay=(-120.85, 35.37), SLO=(-120.66, 35.28), PasoRobles=(-120.69, 35.63),
                   KingCity=(-121.13, 36.21), Salinas=(-121.65, 36.68), Petaluma=(-122.64, 38.23), BodegaBay=(-123.05, 38.33),
                   Jenner=(-123.12, 38.45), Gualala=(-123.53, 38.77), PointArena=(-123.69, 38.91), Mendocino=(-123.80, 39.31),
                   Navarro=(-123.76, 39.19), Boonville=(-123.37, 39.01), Cloverdale=(-123.02, 38.80), SantaRosa=(-122.71, 38.44),
                   Tehachapi=(-118.45, 35.13), Mojave=(-118.17, 35.05), Trona=(-117.37, 35.76), Ridgecrest=(-117.67, 35.62),
                   SantaMaria=(-120.44, 34.95), NewCuyama=(-119.69, 34.95), Gorman=(-118.79, 34.80), Palmdale=(-118.12, 34.58),
                   LucerneValley=(-116.95, 34.44), YuccaValley=(-116.43, 34.11), Indio=(-116.22, 33.72), Mecca=(-116.08, 33.57),
                   Julian=(-116.60, 33.08), Temecula=(-117.15, 33.49), Hesperia=(-117.30, 34.43), Kramer=(-117.54, 35.00),
                   NewPriest=(-120.31, 37.83), ElPortal=(-119.78, 37.67), Oakhurst=(-119.65, 37.33), Mariposa=(-119.97, 37.49),
                   Merced=(-120.48, 37.30), Wawona=(-119.65, 37.54)))
vias.V.update({
 ('U', 0): 'Gilroy Castroville Carmel', ('U', 1): 'Lucia RaggedPt', ('U', 2): 'Cambria MorroBay', ('U', 3): 'SLO PasoRobles KingCity Salinas Gilroy',
 ('V', 0): 'Fairfield Petaluma', ('V', 1): 'Jenner Gualala PointArena Mendocino', ('V', 2): 'Navarro', ('V', 3): 'Boonville Cloverdale SantaRosa Petaluma Fairfield',
 ('W', 0): 'Gilroy Pacheco Chowchilla Fresno Bakersfield Tehachapi Mojave', ('W', 1): 'Ridgecrest Trona Panamint', ('W', 2): 'Stovepipe Panamint',
 ('W', 3): 'Olancha WalkerPass LakeIsabella', ('W', 4): 'Bakersfield Fresno Chowchilla Pacheco Gilroy',
 ('X', 0): 'Gilroy Salinas KingCity PasoRobles SLO', ('X', 1): 'SantaMaria NewCuyama Gorman Palmdale LucerneValley YuccaValley',
 ('X', 2): 'Indio Mecca', ('X', 3): 'Julian Temecula Hesperia Kramer', ('X', 4): 'Mojave Tehachapi Bakersfield Fresno Chowchilla Pacheco Gilroy',
 ('Y', 0): 'Livermore Tracy Manteca Oakdale NewPriest Groveland', ('Y', 1): 'CraneFlat', ('Y', 2): 'Wawona',
 ('Y', 3): 'Oakhurst Mariposa Merced Pacheco Gilroy',
})

def route_for(key, stops):
    pts = [HOME]
    for i, end in enumerate([s[1] for s in stops] + [HOME]):
        pts += [vias.T[n] for n in vias.V[(key, i)].split()] + [end]
    return pts

RR = "Red Rock Canyon"
U_STOPS = [("Big Sur", BIGSUR), ("San Simeon / Cambria", SANSIM), ("Montaña de Oro", MDO)]
V_STOPS = [("Bodega Bay", BODEGA), ("Fort Bragg / Mendocino", MACK), ("Hendy Woods / Anderson Valley", HENDY)]
KERN = (-118.430, 35.810)
W_STOPS = [(RR, REDR), ("Furnace Creek / Death Valley", FURN), ("Tuttle Creek / Lone Pine", TUTT), ("Kernville / Kern River", KERN)]
X_STOPS = [("Pismo Beach", PISMO), ("Joshua Tree", JUMBO), ("Borrego Springs / Anza-Borrego", BORR), (RR, REDR)]
Y_STOPS = [("Hodgdon Meadow / Big Oak Flat", HODG), ("Yosemite Valley", UPINES), ("Wawona / Mariposa Grove", WAWO)]

U_LEGS = [
    leg("Days 1–2", "Home", "Big Sur", "2–2.5 hr · ~110 mi", "101 south → 156 → Hwy 1 through Monterey and Carmel → Bixby Bridge → Big Sur",
        "Carmel beach; Point Lobos (park outside on Hwy 1 and walk in); Bixby Bridge pullout",
        "Pfeiffer Big Sur SP · ReserveCalifornia, 6 months ahead · redwoods along the Big Sur River · reopened Oct 16, 2026 after the Timber Fire. Backups: Kirk Creek (Recreation.gov, bluff over the ocean) or Limekiln SP (camping reopened April 2026)",
        ["Pfeiffer Beach's purple sand (narrow road; no RVs over 25 ft, you fit)", "McWay Falls overlook at Julia Pfeiffer Burns", "River play at the campground"],
        ["McWay Falls overlook, 0.6 mi", "Pfeiffer Falls, about 1.5 mi"],
        "Check Caltrans (roads.dot.ca.gov) before you go: in late 2026 Hwy 1 had one-way traffic control at Fernwood. Forum members say use Caltrans and bigsurcalifornia.org, not Google, for Big Sur closures."),
    leg("Days 3–4", "Big Sur", "San Simeon / Cambria", "2–2.5 hr · ~70 mi", "Hwy 1 south past Lucia, Gorda and Ragged Point to San Simeon",
        "Ragged Point for a coffee and view; Piedras Blancas elephant seal vista (right off Hwy 1)",
        "San Simeon Creek (or Washburn on the hill above), Hearst San Simeon SP · ReserveCalifornia · walk under Hwy 1 to the beach. Backup: Plaskett Creek (Recreation.gov) on the Big Sur coast",
        ["Elephant seals at Piedras Blancas (pups Jan–Feb)", "Moonstone Beach boardwalk in Cambria", "Hearst Castle tour (kids' tickets; book ahead)"],
        ["Moonstone Beach boardwalk, 1.5 mi", "Fiscalini Ranch bluff trail, 2 mi"],
        "This is the stretch of Hwy 1 that reopened in January 2026 after the Regent's Slide; drive it in daylight and use the turnouts."),
    leg("Days 5–6", "San Simeon / Cambria", "Montaña de Oro", "45 min–1 hr · ~35 mi", "Hwy 1 south through Cambria and Morro Bay → Los Osos → Pecho Valley Rd",
        "Morro Rock and the Morro Bay Embarcadero; Los Osos Elfin Forest boardwalk",
        "Islay Creek campground, Montaña de Oro SP · ReserveCalifornia · across the road from Spooner's Cove · no showers. Backup: Morro Bay SP (showers, walk to the harbor)",
        ["Tide pools at Spooner's Cove (low tide)", "Sea otters by Morro Rock", "Morro Bay State Park's natural history museum"],
        ["Bluff Trail, 3.4 mi, flat", "Valencia Peak (adults or carrier)"]),
    leg("Day 7", "Montaña de Oro", "Home", "3.5–4 hr · ~210 mi", "SLO → 101 north via Paso Robles, King City and Salinas", "San Luis Obispo's Mission Plaza; Paso Robles downtown park", "", [], []),
]
V_LEGS = [
    leg("Days 1–2", "Home", "Bodega Bay", "2.5–3 hr · ~140 mi", "680 → I-80 → CA-37 or CA-12/116 → Petaluma → Bodega Hwy (avoids San Francisco)",
        "Petaluma's downtown; Freestone and Occidental villages on the way in",
        "Bodega Dunes, Sonoma Coast SP · ReserveCalifornia · open all year, hot showers, boardwalk to the beach. Wright's Beach (sites on the sand) is the other loop",
        ["Bodega Head whale-watching (Dec–Apr)", "Goat Rock seals at the Russian River mouth", "Doran Beach for sand play"],
        ["Bodega Head loop, about 2 mi", "Kortum Trail from Wright's Beach"],
        "Forum route tip: from the South Bay, go 680 → 780 → I-80 → CA-37 to skip the city; if 37 is jammed, CA-12 → 116 to Petaluma works."),
    leg("Days 3–5", "Bodega Bay", "Fort Bragg / Mendocino", "3.5 hr · ~110 mi", "Hwy 1 north through Jenner, Sea Ranch, Gualala, Point Arena and Mendocino",
        "Fort Ross State Historic Park; Point Arena Lighthouse; Mendocino village",
        "MacKerricher SP, just north of Fort Bragg · ReserveCalifornia · open all year · outer-loop sites are quieter. Russian Gulch SP (Fern Canyon trail, open about May–Sept) and Van Damme SP are the other Mendocino state parks; Mendocino-area parks now cap stays at 7 days",
        ["Laguna Point boardwalk to the harbor seals", "Skunk Train rail-bike or short ride from Fort Bragg", "Point Cabrillo Light Station"],
        ["Laguna Point boardwalk, 0.5 mi", "Mendocino Headlands, 2 mi", "Russian Gulch Fern Canyon to the falls (seasonal)"],
        "Hwy 1 here is slow and curvy but fine in a 20-ft van; forum members keep big rigs on 101 and use Hwy 1 by car. Navarro Beach (about 8 first-come sites) is the no-reservation fallback."),
    leg("Days 6–7", "Fort Bragg / Mendocino", "Hendy Woods / Anderson Valley", "1 hr · ~50 mi", "Hwy 1 south to the Navarro River → Hwy 128 up the Navarro redwoods to Philo",
        "Navarro River redwoods along 128; Gowan's Oak Tree farm stand",
        "Hendy Woods SP · ReserveCalifornia · the Azalea loop is open all year · warmer and sunnier than the coast · two old-growth groves",
        ["Big Hendy Grove", "Swim or wade in the Navarro River (summer)", "Apple stands in Philo (Sept–Oct)"],
        ["Big Hendy Grove loop, 1 mi", "Little Hendy Grove, 0.5 mi"],
        "A forum member calls Hendy Woods an uncrowded redwood campground about 30 mi inland from Mendocino."),
    leg("Day 8", "Hendy Woods / Anderson Valley", "Home", "3.5–4 hr · ~200 mi", "Hwy 128 → Cloverdale → 101 south → Santa Rosa → CA-37 → I-80 → 680",
        "Boonville; Healdsburg plaza (5 min off 101)", "", [], []),
]
W_LEGS = [
    leg("Days 1–2", "Home", RR, "5.5–6 hr · ~360 mi", "101 → 152 Pacheco Pass → 99 south → Bakersfield → CA-58 over Tehachapi → Mojave → Hwy 14 north",
        "Tehachapi Loop overlook (trains spiral over themselves); Kohnen's bakery in Tehachapi",
        "Ricardo Campground, Red Rock Canyon SP · first-come, $25, 50 sites, 30-ft limit (you fit) · reopened January 2026 · tucked under red cliffs",
        ["Red cliffs and badlands walks right from camp", "Stars: almost no light pollution"],
        ["Hagen Canyon nature trail, 0.75 mi", "Red Cliffs walk"],
        "No reservations at Ricardo. Midweek in winter it usually has space; if it's full, Ridgecrest (30 min) has motels. In winter, CA-58 over Tehachapi stays open when the Grapevine closes."),
    leg("Days 3–5", RR, "Furnace Creek / Death Valley", "3 hr · ~165 mi", "Hwy 14 → Ridgecrest → Trona → Panamint Valley Rd → CA-190 east",
        "Trona Pinnacles (5 mi graded dirt; skip after rain); Father Crowley overlook; Mesquite Flat Sand Dunes",
        "Furnace Creek, Death Valley NP · Recreation.gov, reservable Oct 15–Apr 15 up to 6 months ahead · some sites with hookups · palms and shade by the visitor center",
        ["Badwater salt flat", "Sand dunes at Stovepipe Wells", "Zabriskie Point at sunrise", "Junior Ranger at the visitor center"],
        ["Golden Canyon, 2 mi", "Natural Bridge, 1 mi", "Salt Creek boardwalk, 0.5 mi"],
        "CA-190 climbs and drops long 8–9% grades on both sides of Panamint Valley; use low gear going down. Forum members say Death Valley campgrounds are nearly empty midweek in winter, and backroads close after storms."),
    leg("Days 6–7", "Furnace Creek / Death Valley", "Tuttle Creek / Lone Pine", "2–2.5 hr · ~110 mi", "CA-190 west past Stovepipe Wells and Panamint Springs → CA-136 → Lone Pine",
        "Panamint Springs for lunch; Lone Pine's film museum",
        "Tuttle Creek, BLM, under Mt. Whitney · first-come, cheap, open in winter. Lone Pine Campground (Recreation.gov) is the reservable option",
        ["Alabama Hills arches and movie-set rocks", "Interagency visitor center south of Lone Pine"],
        ["Mobius Arch Loop, 0.6 mi"],
        "Alabama Hills dispersed camping needs a free permit."),
    leg("Days 8–9", "Tuttle Creek / Lone Pine", "Kernville / Kern River", "3 hr · ~145 mi", "395 south via Olancha → Hwy 178 over Walker Pass → Lake Isabella → Kernville",
        "Fossil Falls (short walk off 395); Walker Pass",
        "Kern River campgrounds north of Kernville, Sequoia NF (Camp 3 takes Recreation.gov reservations; check which are open in winter), or first-come sites around Lake Isabella · at 2,700 ft it stays mild in winter",
        ["Riverside Park in Kernville", "Walk the Kern River trail in town"],
        ["Trail of 100 Giants (road may close for snow)"],
        "Breaks the drive home into two easy days; Tioga is closed in winter, so this is the way back."),
    leg("Day 10", "Kernville / Kern River", "Home", "5.5 hr · ~330 mi", "Hwy 178 down the Kern River Canyon → Bakersfield → 99 north → 152 Pacheco Pass → 101",
        "Kern River Canyon; Murray Family Farms by Bakersfield", "", [], []),
]
X_LEGS = [
    leg("Days 1–2", "Home", "Pismo Beach", "3.5 hr · ~210 mi", "101 south via Salinas, King City, Paso Robles and San Luis Obispo",
        "Paso Robles downtown park; San Luis Obispo's Mission Plaza and creek",
        "Oceano Campground, Pismo State Beach · ReserveCalifornia · open all year · showers, a short walk through the dunes to the beach (North Beach campground is the other option)",
        ["Monarch Butterfly Grove (Nov–Feb)", "Pismo Pier and the beach", "Oceano Dunes walk"],
        ["Oceano Dunes Natural Preserve walk"],
        "A forum note: Pismo State Beach (no hookups, open beach) is a very different stay from the RV resorts in town."),
    leg("Days 3–4", "Pismo Beach", "Joshua Tree", "6–6.5 hr · ~350 mi", "CA-166 east through New Cuyama → I-5 → CA-138 past Palmdale → CA-18 → CA-247 → Yucca Valley → Park Blvd",
        "Pioneertown (old movie-set street); Joshua Tree village",
        "Jumbo Rocks (best boulders) or Indian Cove or Black Rock, Joshua Tree NP · Recreation.gov, up to 6 months ahead · no showers, no water at Jumbo Rocks · nights near freezing in winter",
        ["Climb the boulders around camp", "Cholla Cactus Garden (stay on the path)", "Keys View at sunset"],
        ["Barker Dam loop, 1.1 mi", "Hidden Valley, 1 mi", "Skull Rock, 1.7 mi"],
        "This route skips Los Angeles. Forum members pick Jumbo Rocks for March–April; weekdays are calmer. BLM dispersed land outside the north and south entrances is the fallback."),
    leg("Days 5–6", "Joshua Tree", "Borrego Springs / Anza-Borrego", "2.5 hr · ~135 mi", "Park Blvd south through the park → Cottonwood → I-10 → Indio → CA-86 → CA-78 → Borrego Springs Rd (S3)",
        "Cholla garden and Ocotillo Patch on the park's south road; Shields Date Garden in Indio for a date shake",
        "Borrego Palm Canyon, Anza-Borrego Desert SP · ReserveCalifornia · showers, a trail to a palm oasis from camp",
        ["Galleta Meadows metal sculptures (dinosaurs, a sea serpent)", "Visitor center desert garden", "Wildflowers after a wet winter (Feb–Mar)"],
        ["Borrego Palm Canyon, 3 mi"],
        "Forum tip: come in on CA-78 and Borrego Springs Rd (S3), not the steep Montezuma grade (S22). Nights go below freezing in December–January."),
    leg("Days 7–8", "Borrego Springs / Anza-Borrego", RR, "4.5–5 hr · ~275 mi", "CA-78 up to Julian → CA-79 → I-15 → Hesperia → US-395 → Hwy 14 north",
        "Julian for apple pie; Temecula's Old Town",
        "Ricardo Campground, Red Rock Canyon SP · first-come, $25 · breaks the drive home",
        ["Red cliffs walk from camp", "Dark-sky stargazing"],
        ["Hagen Canyon nature trail, 0.75 mi"]),
    leg("Day 9", RR, "Home", "5.5 hr · ~360 mi", "Hwy 14 → Mojave → CA-58 → Bakersfield → 99 → 152 → 101", "", "", [], []),
]
Y_LEGS = [
    leg("Days 1–2", "Home", "Hodgdon Meadow / Big Oak Flat", "3–3.5 hr · ~155 mi", "680 → 580 → 205 → 120 through Oakdale → New Priest Grade → Groveland → Big Oak Flat entrance",
        "Knights Ferry covered bridge (5 min off 120); Groveland's Gold Rush main street",
        "Hodgdon Meadow, just inside the Big Oak Flat entrance · Recreation.gov (about mid-April to mid-Oct; first-come in winter) · 4,900 ft, quieter than the Valley. Crane Flat is the other option",
        ["Tuolumne Grove of giant sequoias", "Hetch Hetchy day trip", "Tunnel View on the way into the Valley"],
        ["Tuolumne Grove, 2.5 mi", "Merced Grove, 3 mi"],
        "Forum members recommend CA-120's rebuilt New Priest Grade as the easy climb to Groveland."),
    leg("Days 3–5", "Hodgdon Meadow / Big Oak Flat", "Yosemite Valley", "45 min · ~25 mi", "Big Oak Flat Rd down into the Valley",
        "Tunnel View; Bridalveil Fall",
        "Upper Pines, Yosemite Valley · Recreation.gov, released 5 months ahead on the 15th at 7 AM Pacific (gone in minutes) · walk or shuttle to Curry Village's showers and pizza deck. Lower Pines is the same deal; North Pines goes by a 2027 early-access lottery",
        ["Lower Yosemite Fall boardwalk", "Mirror Lake", "Happy Isles nature center", "Bike the Valley loop"],
        ["Lower Yosemite Fall, 1 mi", "Mirror Lake, 2.4 mi", "Mist Trail to the Vernal Fall footbridge, 1.6 mi"],
        "Waterfalls peak May–June. Forum members say Upper Pines releases sites at 7 AM on release day; a first-week-of-June site was still won. Check whether Yosemite's peak-hours entry reservation applies; a campground reservation covers entry."),
    leg("Days 6–7", "Yosemite Valley", "Wawona / Mariposa Grove", "1–1.25 hr · ~30 mi", "Wawona Rd (CA-41) south past Tunnel View",
        "Glacier Point (side road open about late May to Oct, 1 hr each way)",
        "Wawona, on the South Fork Merced · Recreation.gov (about mid-April to Sept; first-come in winter) · riverside sites near the Mariposa Grove",
        ["Mariposa Grove's Grizzly Giant", "Wawona's covered bridge and Pioneer History Center", "Swim in the South Fork (late summer)"],
        ["Mariposa Grove Big Trees loop, 0.3 mi", "Grizzly Giant loop, 2 mi"]),
    leg("Day 8", "Wawona / Mariposa Grove", "Home", "4 hr · ~210 mi", "CA-41 → Oakhurst → CA-49 → Mariposa → CA-140 → Merced → 152 Pacheco Pass → 101",
        "Mariposa's historic main street; fuel at Oakhurst", "", [], []),
]

PLANS = [
 dict(key="U", name="Big Sur and the Central Coast", tag="Big Sur · Ragged Point · elephant seals · Cambria · Morro Bay · Montaña de Oro",
      nights="6 nights", month="Sept–May (winter is quietest)", group="scrapes", chip="Check Hwy 1 status first", warn=False, color="#2b6cb0",
      route=route_for("U", U_STOPS), hl=["California"], stops=U_STOPS,
      why="The whole Big Sur coast, now that Hwy 1 is open end to end again: redwoods and the river at Pfeiffer Big Sur, the cliff road south past Ragged Point to the elephant seals at San Simeon, and tide pools at Montaña de Oro, then home fast on 101. No drive over 4 hours.",
      forumTitle="From the van forums", forum=[
        "The Big Sur and Central Coast is at its best in winter: greener, wilder and far less crowded than in summer, though storms can bring heavy rain (Expedition Portal).",
        "For Big Sur closures, check roads.dot.ca.gov and bigsurcalifornia.org rather than Google (iRV2).",
        "Hwy 1 from Monterey to Pfeiffer Big Sur is doable even in a big rig; a few stretches without guardrails feel exposed (iRV2).",
        "Central Coast state parks are the best campgrounds and the hardest to book; call the parks directly for cancellations (ProMaster Forum).",
        "San Simeon's campground and the elephant seal haul-out are owner favorites on Hwy 1 (ProMaster Forum).",
        "Hwy 1 Big Sur to San Luis Obispo reopened in 2026 after three years of closures (iRV2)."], legs=U_LEGS),
 dict(key="V", name="Sonoma and Mendocino coast", tag="Bodega Bay · Sonoma Coast · Point Arena · Mendocino · Fort Bragg · Hendy Woods redwoods",
      nights="7 nights", month="Sept–Oct", group="scrapes", chip="Slow, curvy Hwy 1; short days", warn=False, color="#3d8b6e",
      route=route_for("V", V_STOPS), hl=["California"], stops=V_STOPS,
      why="North up the Sonoma and Mendocino coast without going through San Francisco: dunes and seals at Bodega Bay, the slow cliff drive past Point Arena to Mendocino and Fort Bragg for three nights, then inland to the warm Anderson Valley redwoods at Hendy Woods. September and October have the least fog.",
      forumTitle="From the van forums", forum=[
        "Fort Bragg and Mendocino: MacKerricher (outer-rim sites) and Russian Gulch (Fern Canyon trail) are the picks; ocean-view sites are always booked; Glass Beach is picked over; Navarro Beach's first-come sites are a reliable fallback (ProMaster Forum).",
        "Hwy 1 from the Bay Area to Fort Bragg is slow and winding; locals keep big rigs on 101 and do Hwy 1 by car, but a 20-ft van is fine (iRV2).",
        "From the South Bay to north of San Francisco without the city: 680 → 780 → I-80 → CA-37, or CA-12 → 116 to Petaluma if 37 jams (iRV2).",
        "The Russian River mouth at Jenner gave perfect camping and kayaking weather in late September (iRV2).",
        "Hendy Woods, about 30 mi inland on CA-128, is an uncrowded redwood campground; the north coast curves throw loose gear around, so pack tight (Sprinter-Source).",
        "Under the redwoods, solar barely charges; plan on alternator charging (ProMaster Forum)."], legs=V_LEGS),
 dict(key="W", name="Death Valley winter loop", tag="Red Rock Canyon · Furnace Creek · Badwater · dunes · Lone Pine · Alabama Hills",
      nights="9 nights", month="Nov–Mar", group="scrapes", chip="Winter only; no Tioga", warn=True, color="#b5562c",
      route=route_for("W", W_STOPS), hl=["California"], stops=W_STOPS,
      why="A winter desert trip when the Sierra is snowed in: the red cliffs of Red Rock Canyon, three nights at Furnace Creek for the dunes, Badwater and the canyons, Lone Pine under Mt. Whitney, and the Kern River at Kernville to split the winter drive home. No day is much over 5.5 hours.",
      forumTitle="From the van forums", forum=[
        "Death Valley campgrounds are nearly empty midweek in winter, and Furnace Creek is cheap (ProMaster Forum).",
        "Death Valley's winter midday light is worth the trip (ProMaster Forum).",
        "CA-190 climbs 8–9% out of Furnace Creek and drops a long 9% grade toward Panamint Valley (iRV2).",
        "Download offline maps for Death Valley; roads close after storms and Google sometimes picks rough routes (ProMaster Forum).",
        "Racetrack, Titus Canyon and Saline Valley are high-clearance routes; skip them in a 2WD family van (ProMaster Forum, Van Living Forum).",
        "Tuttle Creek in the Alabama Hills is the cheap campground (Van Living Forum)."], legs=W_LEGS),
 dict(key="X", name="Joshua Tree and Anza-Borrego", tag="Pismo · Pioneertown · Joshua Tree boulders · Anza-Borrego palms and sculptures · Red Rock Canyon",
      nights="8 nights", month="Feb–Apr", group="scrapes", chip="Late winter/spring only; skips LA", warn=True, color="#8a5a9e",
      route=route_for("X", X_STOPS), hl=["California"], stops=X_STOPS,
      why="A late-winter desert trip timed for wildflowers: a beach night at Pismo, then east on CA-166 to skip Los Angeles, two nights among Joshua Tree's boulders, the palm oasis and giant metal sculptures at Anza-Borrego, and Red Rock Canyon to break the drive home.",
      forumTitle="From the van forums", forum=[
        "Jumbo Rocks in March–April is the Joshua Tree pick; BLM dispersed land north of the town of Joshua Tree (Sunfair Rd) is the fallback, and Anza-Borrego pairs well (iRV2).",
        "Jumbo Rocks has the most boulders and the most people; weekdays are best (Van Living Forum).",
        "Dispersed camping outside Joshua Tree's south (Cottonwood) entrance is popular with vans (ProMaster Forum).",
        "Borrego Springs is a good winter base, with the metal sculptures around town (ProMaster Forum).",
        "In late December, Anza-Borrego nights went below freezing; bring a 20°F bag (Expedition Portal).",
        "CA-58 over Tehachapi stays open in winter when the Grapevine closes (iRV2)."], legs=X_LEGS),
 dict(key="Y", name="Yosemite Valley and the big trees", tag="Groveland · Tuolumne Grove · Yosemite Valley waterfalls · Glacier Point · Mariposa Grove",
      nights="7 nights", month="May–June", group="scrapes", chip="Book the 7 AM release; no Tioga needed", warn=False, color="#4a7a2a",
      route=route_for("Y", Y_STOPS), hl=["California"], stops=Y_STOPS,
      why="Yosemite from the west side, timed for the waterfalls: a quieter first stop at Hodgdon Meadow near the Tuolumne Grove sequoias, three nights in the Valley at Upper Pines, and two at Wawona by the Mariposa Grove, home via Mariposa. The longest drive is about 4 hours.",
      forumTitle="From the van forums", forum=[
        "Upper Pines released half its sites at 7 AM Pacific on the 5-month-out release day; a first-week-of-June site was still won, when the waterfalls peak (iRV2).",
        "Upper Pines is close to Curry Village, which has hot showers (Sprinter-Source).",
        "CA-120's rebuilt New Priest Grade is the easy way up to Groveland and Yosemite (iRV2).",
        "No dispersed camping inside Yosemite; free Stanislaus NF camping just outside the Hetch Hetchy entrance and Nelder Grove south of the park are the fallbacks (Van Living Forum).",
        "A family with a 9-month-old found Yosemite overrun and liked Sequoia better; go midweek (Expedition Portal).",
        "Yosemite then required a reservation just to drive in at peak times; check the current rules for 2027 (iRV2)."], legs=Y_LEGS),
]

R, RB, L_, LB = ("r", -10), ("r", 22), ("l", -10), ("l", 22)
LAB = {"U": [L_, L_, L_], "V": [L_, L_, R], "W": [L_, R, R, L_], "X": [L_, R, L_, R], "Y": [L_, R, L_]}
TOWNS = [("Monterey", -121.89, 36.60), ("San Luis Obispo", -120.66, 35.28), ("Fort Bragg", -123.80, 39.45), ("Santa Rosa", -122.71, 38.44),
         ("Ridgecrest", -117.67, 35.62), ("Palm Springs", -116.55, 33.83), ("Mariposa", -119.97, 37.49)]
EAT = {
 ("U", 0): ["Big Sur River Inn: lunch in the chairs in the river", "Big Sur Bakery: wood-fired breakfast and pastries", "Nepenthe: terrace lunch high over the coast (veggie options)"],
 ("U", 1): ["Ragged Point Inn: espresso and a cliff-top lawn", "Sebastian's in San Simeon: old general store with a patio", "Linn's in Cambria: pot pies and olallieberry pie"],
 ("U", 2): ["Morro Bay Embarcadero: fish tacos and otter-watching", "Los Osos: Sweet Springs Nature Preserve boardwalk"],
 ("U", 3): ["San Luis Obispo: Thursday-night farmers market on Higuera St", "Paso Robles: downtown park and cafes"],
 ("V", 0): ["Wild Flour Bread in Freestone: wood-fired bakery", "Howard Station Cafe in Occidental: big breakfasts, lots of vegetarian", "Petaluma: walkable downtown by the river"],
 ("V", 1): ["Franny's Cup & Saucer in Point Arena: tiny bakery", "Good Life Cafe & Bakery in Mendocino: soups and veggie plates", "Cowlick's ice cream in Fort Bragg or Mendocino"],
 ("V", 2): ["Gowan's Oak Tree in Philo: farm stand with apples and cider", "Mosswood Market in Boonville: bakery-cafe", "Anderson Valley Brewing: lawn and disc golf"],
 ("V", 3): ["Healdsburg plaza: picnic and bakeries", "Cloverdale: quiet main street"],
 ("W", 0): ["Kohnen's Country Bakery in Tehachapi", "Murray Family Farms near Bakersfield: fruit stand and play area"],
 ("W", 1): ["Ridgecrest: groceries and a sit-down meal", "Furnace Creek's general store: date shakes and groceries"],
 ("W", 2): ["Panamint Springs Resort: lunch on the porch", "Alabama Hills Cafe in Lone Pine: big breakfasts"],
 ("W", 3): ["Kernville: riverside park and small main street"],
 ("W", 4): ["Murray Family Farms near Bakersfield: fruit stand and play area"],
 ("X", 0): ["Paso Robles downtown park", "Pismo Beach: chowder by the pier, Splash Cafe"],
 ("X", 1): ["Pappy & Harriet's in Pioneertown: patio and live music (veggie options)", "Natural Sisters Cafe in Joshua Tree village: vegetarian"],
 ("X", 2): ["Shields Date Garden in Indio: date shakes and a garden walk", "Borrego Springs: cafes around Christmas Circle park"],
 ("X", 3): ["Julian: apple pie on the main street", "Temecula Old Town"],
 ("X", 4): ["Murray Family Farms near Bakersfield: fruit stand and play area"],
 ("Y", 0): ["Knights Ferry: covered bridge and a riverside park", "Groveland: Gold Rush main street with cafes"],
 ("Y", 1): ["Curry Village: pizza deck and showers", "Degnan's Kitchen in Yosemite Village: deli and bakery", "The Ahwahnee: lounge or a look at the great room"],
 ("Y", 2): ["Wawona store: groceries for a riverside picnic"],
 ("Y", 3): ["Mariposa: historic main street with a diner and bakery", "Merced: picnic on the Bear Creek path"],
}
SEASON = {
 "U": {"spring": (3, "Green hills, wildflowers and whales; campgrounds fill on weekends."),
       "june":   (2, "Fine, but the coast is often foggy and campgrounds are booked."),
       "summer": (1, "Peak crowds, fog and full campgrounds; book the 6-month window."),
       "fall":   (3, "Clearest weather of the year on the coast, and fewer people after Labor Day.")},
 "V": {"spring": (1, "Windy and cool; Russian Gulch is closed until about May. MacKerricher and Bodega Dunes are open."),
       "june":   (2, "Good, with fog on the coast; Hendy Woods is warm and sunny."),
       "summer": (2, "Foggy coast mornings and booked campgrounds; Anderson Valley is hot."),
       "fall":   (3, "Its sweet spot: the least fog, apple season in Philo, open campgrounds.")},
 "W": {"spring": (1, "Early April works (wildflowers after a wet winter); by May Death Valley is over 100°F."),
       "june":   (0, "Too hot: Death Valley often tops 110°F."),
       "summer": (0, "Dangerous heat; skip it."),
       "fall":   (1, "October is still warm; November through March is the real season.")},
 "X": {"spring": (2, "April is good, especially after a wet winter; May gets hot."),
       "june":   (0, "Too hot in the low desert."),
       "summer": (0, "Dangerous heat; skip it."),
       "fall":   (1, "Late October starts to work; the best window is February to April.")},
 "Y": {"spring": (3, "May: waterfalls roaring, dogwoods blooming; Hodgdon and Wawona open for reservations about mid-April."),
       "june":   (3, "Waterfalls still strong and Glacier Point open; book Upper Pines 5 months ahead."),
       "summer": (2, "Crowded and hot in the Valley; falls fade by August; check peak-hours entry rules."),
       "fall":   (2, "Quiet in September and October, but most waterfalls are dry; Wawona drops to first-come.")},
}

NEW_HIKES = {
 "BIGSUR": ("Big Sur", [
   ("McWay Falls overlook", 0.6, 50, E, "Flat path at Julia Pfeiffer Burns to a waterfall that drops onto the beach", None, None),
   ("Pfeiffer Falls", 1.5, 300, E, "Up a redwood canyon from the campground (check which trails reopened after the 2026 fire)", None, None),
   ("Andrew Molera beach trail", 2.0, 50, E, "Flat walk along the Big Sur River to the beach", None, None),
   ("Pfeiffer Beach", None, None, A, "Purple sand and Keyhole Arch at the end of narrow Sycamore Canyon Rd", None, None),
   ("Point Lobos", 2.0, 100, E, "Cypress Grove and Bird Island trails near Carmel; sea otters and seals", None, None)]),
 "SANSIM": ("San Simeon and Cambria", [
   ("Piedras Blancas elephant seals", None, None, A, "Boardwalk viewing area right off Hwy 1; pups in January–February", None, None),
   ("Moonstone Beach boardwalk", 1.5, None, E, "Flat boardwalk along the bluffs in Cambria", None, None),
   ("Fiscalini Ranch bluff trail", 2.0, 50, E, "Flat ocean-bluff loop on the west side of Cambria", None, None),
   ("Hearst Castle", None, None, A, "Guided tours; book ahead", None, None)]),
 "MDO": ("Montaña de Oro and Morro Bay", [
   ("Montaña de Oro Bluff Trail", 3.4, 100, E, "Flat out-and-back along the cliffs from Spooner's Cove", None, None),
   ("Spooner's Cove tide pools", None, None, A, "Tide pools and a small beach across from camp", None, None),
   ("Los Osos Elfin Forest boardwalk", 0.8, None, E, "Boardwalk loop through pygmy oaks above Morro Bay", None, None),
   ("Morro Rock and the Embarcadero", None, None, A, "Sea otters and harbor seals by the rock", None, None)]),
 "BODEGA": ("Bodega Bay and the Sonoma Coast", [
   ("Bodega Head loop", 2.0, 200, E, "Headland loop with whale-watching in winter and spring", None, None),
   ("Kortum Trail", 4.0, 200, E, "Coastal bluff trail north from Wright's Beach (go as far as you like)", None, None),
   ("Goat Rock and the Russian River mouth", None, None, A, "Harbor seals haul out at the river mouth near Jenner", None, None),
   ("Armstrong Redwoods", 1.5, 50, E, "Flat loop through old growth near Guerneville (40 min away)", None, None)]),
 "MENDO": ("Mendocino and Fort Bragg", [
   ("Laguna Point boardwalk", 0.5, None, E, "Boardwalk at MacKerricher to a harbor seal viewpoint", None, None),
   ("Mendocino Headlands", 2.0, 50, E, "Bluff paths around Mendocino village with sea arches", None, None),
   ("Noyo Headlands Coastal Trail", 3.0, None, E, "Paved path along the bluffs in Fort Bragg, past Glass Beach", None, None),
   ("Russian Gulch Fern Canyon to the falls", 5.0, 400, M, "Paved then dirt trail up a fern canyon to a 36-ft waterfall", None, None),
   ("Point Cabrillo Light Station", 1.0, 50, E, "Walk out to a restored 1909 lighthouse", None, None)]),
 "HENDY": ("Hendy Woods and the Anderson Valley", [
   ("Big Hendy Grove loop", 1.0, None, E, "Flat loop among 300-ft old-growth redwoods", None, None),
   ("Little Hendy Grove", 0.5, None, E, "A smaller grove near the campground", None, None),
   ("Navarro River", None, None, A, "Wade and swim in summer; check flows in spring", None, None)]),
 "DEATHV": ("Death Valley NP", [
   ("Golden Canyon", 2.0, 300, E, "Out-and-back up a golden-walled canyon near Furnace Creek", None, None),
   ("Badwater Basin salt flat", 1.0, None, E, "Walk onto the salt at the lowest point in North America", None, None),
   ("Natural Bridge", 1.0, 200, E, "Short canyon walk to a rock bridge", None, None),
   ("Salt Creek boardwalk", 0.5, None, E, "Boardwalk loop; pupfish in the creek in spring", None, None),
   ("Mesquite Flat Sand Dunes", None, None, A, "Climb and slide on the dunes at Stovepipe Wells", None, None),
   ("Mosaic Canyon", 1.0, 200, E, "Polished marble narrows near Stovepipe Wells (go as far as you like)", None, None)]),
 "REDROCK": ("Red Rock Canyon SP", [
   ("Hagen Canyon nature trail", 0.75, 50, E, "Short loop among red and white badlands", None, None),
   ("Red Cliffs walk", 1.0, 50, E, "Walk below the red cliffs across Hwy 14 from camp", None, None)]),
 "PISMO": ("Pismo Beach and the Oceano Dunes", [
   ("Oceano Dunes Natural Preserve walk", None, None, A, "Walk from the campground through the dunes to the beach", None, None),
   ("Monarch Butterfly Grove", 0.3, None, E, "Eucalyptus grove with wintering monarchs (Nov–Feb)", None, None),
   ("Pismo Pier", None, None, A, "Beach and pier walk", None, None)]),
 "JTREE": ("Joshua Tree NP", [
   ("Barker Dam loop", 1.1, 50, E, "Easy loop to an old dam and petroglyphs", None, None),
   ("Hidden Valley", 1.0, 100, E, "Loop through a boulder-ringed valley", None, None),
   ("Skull Rock", 1.7, 100, E, "Loop from Jumbo Rocks past the skull-shaped boulder", None, None),
   ("Arch Rock", 1.4, 50, E, "Loop to a granite arch near White Tank", None, None),
   ("Cholla Cactus Garden", 0.25, None, E, "Boardwalk through cholla (keep little hands away)", None, None),
   ("Keys View", None, None, A, "Overlook of the Coachella Valley and Salton Sea", None, None)]),
 "ANZA": ("Anza-Borrego Desert SP", [
   ("Borrego Palm Canyon", 3.0, 600, E, "From the campground to a palm oasis; bighorn sheep are often seen", None, None),
   ("Galleta Meadows sculptures", None, None, A, "Giant metal dinosaurs and a sea serpent around Borrego Springs", None, None),
   ("Visitor center desert garden", 0.5, None, E, "Short walk with labeled desert plants and pupfish pond", None, None)]),
 "YOSW": ("Yosemite: Crane Flat, Hodgdon and Hetch Hetchy", [
   ("Tuolumne Grove", 2.5, 500, E, "Downhill to a giant sequoia grove with a walk-through tree (uphill back)", None, None),
   ("Merced Grove", 3.0, 600, M, "Quieter sequoia grove off Big Oak Flat Rd", None, None),
   ("Wapama Falls, Hetch Hetchy", 5.0, 400, M, "Across O'Shaughnessy Dam to a waterfall (spray in spring)", None, None),
   ("Tunnel View", None, None, A, "The classic view of El Capitan and Half Dome", None, None)]),
 "YOSV": ("Yosemite Valley", [
   ("Lower Yosemite Fall", 1.0, 50, E, "Paved loop to the base of the falls", None, None),
   ("Mirror Lake", 2.4, 100, E, "Paved road then trail to a seasonal lake under Half Dome", None, None),
   ("Cook's Meadow loop", 1.0, None, E, "Flat boardwalk loop with views of Half Dome and the falls", None, None),
   ("Mist Trail to the Vernal Fall footbridge", 1.6, 400, E, "Steep paved climb to a bridge with a falls view", None, None),
   ("Happy Isles nature center", None, None, A, "Small nature center and river play", None, None)]),
 "WAWONA": ("Wawona and the Mariposa Grove", [
   ("Mariposa Grove Big Trees loop", 0.3, None, E, "Accessible loop among giant sequoias", None, None),
   ("Grizzly Giant loop", 2.0, 300, E, "To the Grizzly Giant and California Tunnel Tree", None, None),
   ("Pioneer Yosemite History Center", None, None, A, "Historic buildings and a covered bridge in Wawona", None, None),
   ("Glacier Point", None, None, A, "Overlook of Half Dome and the Valley (road open about late May to Oct)", None, None)]),
}
NEW_EXTRA = {
 "MDO": [("Valencia Peak", 4.5, 1300, M, "Climb above Spooner's Cove for views of Morro Rock")],
 "YOSV": [("Mist Trail to the top of Vernal Fall", 3.0, 1000, M, "Granite stairs through the spray to the top of the falls")],
 "JTREE": [("Ryan Mountain", 3.0, 1050, M, "Steady climb to a summit with views over the park")],
 "DEATHV": [("Telescope Peak (summer only)", 14.0, 3000, H, "Long climb to the park's highest point; snowbound in winter")],
}
NEW_STOP_AREA = {"Big Sur": "BIGSUR", "San Simeon / Cambria": "SANSIM", "Montaña de Oro": "MDO", "Bodega Bay": "BODEGA",
                 "Fort Bragg / Mendocino": "MENDO", "Hendy Woods / Anderson Valley": "HENDY", "Furnace Creek / Death Valley": "DEATHV",
                 RR: "REDROCK", "Pismo Beach": "PISMO", "Joshua Tree": "JTREE", "Borrego Springs / Anza-Borrego": "ANZA",
                 "Hodgdon Meadow / Big Oak Flat": "YOSW", "Yosemite Valley": "YOSV", "Wawona / Mariposa Grove": "WAWONA"}

def install():
    HK.HIKES.update(NEW_HIKES)
    for k, v in NEW_EXTRA.items(): HK.EXTRA.setdefault(k, []).extend(v)
    HK.STOP_AREA.update(NEW_STOP_AREA)
    SE.SEASON.update(SEASON)
