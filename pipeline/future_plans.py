"""Plans F–I: future trips to Washington and to Capitol Reef. Imported by build_page.py."""
from make_maps2 import HOME, BAY_TO_101N, HWY88_W_TO_E, HOME_TO_TIOGA, KINGS_TO_HOME, LONEPINE_TO_SEQUOIA

def leg(days, frm, to, drive, route, way, camp, todo, hikes, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo, hikes=hikes, note=note)

# ---- stop coordinates ----
JED = (-124.08, 41.80); NEWPORT = (-124.06, 44.60); KAL = (-124.37, 47.61); FAIR = (-123.92, 48.07)
COUG = (-121.79, 46.77); SILV = (-122.65, 44.88); MAZ = (-122.17, 42.87); FOWL = (-122.02, 41.24)
MANZ = (-121.56, 40.53); TUM = (-121.33, 44.13); HR = (-121.52, 45.70); OHAN = (-121.57, 46.73)
COL = (-121.10, 48.69); SEAQ = (-122.82, 46.30); EMI = (-122.62, 42.15)
HOPE = (-119.92, 38.73); GBU = (-114.25, 39.01); FRU = (-111.25, 38.28); BRY = (-112.17, 37.64)
CAT = (-114.41, 37.82); JUNE = (-119.05, 37.80)
LONE = (-118.06, 36.61); VOF = (-114.55, 36.42); ZION = (-112.99, 37.20); GBL = (-114.22, 39.01); WASH = (-119.80, 39.27)

# ---- shared segments ----
HUMBOLDT_TO_PRAIRIE = [(-124.10, 40.48), (-124.16, 40.60), (-124.16, 40.80), (-124.08, 40.87), (-124.14, 41.06), (-124.06, 41.29), (-124.02, 41.36)]
REDDING_SOUTH = [(-122.39, 40.59), (-122.24, 40.18), (-122.19, 39.75), (-122.20, 39.15), (-121.97, 38.88), (-121.98, 38.36),
                 (-122.04, 38.25), (-122.06, 37.90), (-121.93, 37.70), HOME]
SHASTA_TO_REDDING = [(-122.31, 41.31), (-122.27, 41.21), (-122.38, 40.90), (-122.37, 40.68), (-122.39, 40.59)]
I5_WA_TO_OR = [(-122.90, 46.14), (-122.68, 45.63), (-122.68, 45.52), (-123.03, 44.94)]
BAKER_TO_FRUITA = [(-114.12, 39.01), (-114.03, 39.18), (-113.40, 39.25), (-112.58, 39.35), (-112.10, 39.24), (-111.86, 38.96),
                   (-111.97, 38.85), (-111.88, 38.51), (-111.64, 38.40), (-111.42, 38.30)]
HWY12 = [(-111.42, 38.30), (-111.40, 38.10), (-111.42, 37.91), (-111.42, 37.82), (-111.60, 37.77), (-111.85, 37.68),
         (-111.99, 37.56), (-112.08, 37.62), (-112.17, 37.67)]  # Torrey -> Bryce
US50_W_TO_E = [(-119.77, 39.16), (-119.59, 39.24), (-118.78, 39.47), (-118.40, 39.30), (-118.03, 39.29), (-117.07, 39.49),
               (-115.96, 39.51), (-114.89, 39.25), (-114.55, 39.03), (-114.15, 39.11), (-114.12, 39.01)]  # Carson City -> Baker

F_ROUTE = (BAY_TO_101N + HUMBOLDT_TO_PRAIRIE + [(-124.07, 41.52), (-124.10, 41.65), (-124.20, 41.76), JED,
    (-124.20, 41.80), (-124.27, 42.05), (-124.42, 42.42), (-124.50, 42.75), (-124.40, 43.12), (-124.22, 43.37), (-124.17, 43.70),
    (-124.10, 43.97), (-124.11, 44.42), NEWPORT,
    (-124.04, 44.95), (-123.97, 45.25), (-123.84, 45.46), (-123.93, 45.90), (-123.92, 46.00), (-123.83, 46.19), (-123.87, 46.25),
    (-123.94, 46.30), (-123.82, 46.66), (-123.80, 46.97), (-123.88, 47.47), (-124.32, 47.53), KAL,
    (-124.41, 47.70), (-124.27, 47.81), (-124.38, 47.95), (-124.22, 48.07), FAIR,
    (-123.75, 48.06), (-123.43, 48.12), (-123.10, 48.08), (-122.88, 47.97), (-122.90, 47.80), (-123.05, 47.55), (-123.10, 47.21),
    (-122.90, 47.04), (-122.60, 46.94), (-122.27, 46.87), (-122.19, 46.77), (-122.03, 46.76), (-121.92, 46.74), COUG,
    (-121.92, 46.74), (-122.03, 46.76), (-122.19, 46.77), (-122.27, 46.56), (-122.70, 46.55), (-122.88, 46.47)] + I5_WA_TO_OR
    + [(-122.85, 44.92), SILV,
    (-122.80, 44.70), (-123.05, 44.60), (-123.05, 44.05), (-122.46, 43.75), (-122.04, 43.60), (-121.87, 43.50), (-121.78, 43.22),
    (-121.87, 42.85), (-121.87, 42.58), (-121.99, 42.70), MAZ,
    (-121.99, 42.70), (-121.87, 42.58), (-121.78, 42.22), (-121.92, 41.97), (-122.00, 41.83), (-122.38, 41.42), (-122.31, 41.31),
    (-122.14, 41.26), FOWL, (-122.14, 41.26)] + SHASTA_TO_REDDING + REDDING_SOUTH[1:])

G_ROUTE = (REDDING_SOUTH[::-1] + [(-122.10, 40.60), (-121.89, 40.49), MANZ,
    (-121.43, 40.67), (-121.50, 40.80), (-121.65, 41.01), (-121.86, 41.18), (-122.14, 41.26), (-122.31, 41.31), (-122.38, 41.42),
    (-122.00, 41.83), (-121.92, 41.97), (-121.78, 42.22), (-121.87, 42.58), (-121.99, 42.70), MAZ,
    (-122.10, 43.05), (-121.95, 43.17), (-121.78, 43.22), (-121.50, 43.70), (-121.32, 44.05), TUM,
    (-121.18, 44.27), (-121.13, 44.63), (-121.27, 44.76), (-121.55, 45.10), (-121.75, 45.30), (-121.65, 45.38), (-121.57, 45.55), HR,
    (-121.49, 45.73), (-121.10, 45.66), (-120.82, 45.68), (-120.82, 45.82), (-120.51, 46.60), (-120.70, 46.73), (-121.38, 46.64),
    (-121.58, 46.67), OHAN,
    (-121.55, 46.86), (-121.53, 47.00), (-121.63, 47.14), (-121.99, 47.20), (-122.20, 47.40), (-122.20, 47.75), (-122.20, 47.98),
    (-122.33, 48.48), (-122.24, 48.50), (-121.75, 48.54), (-121.44, 48.53), (-121.25, 48.67), COL,
    (-121.25, 48.67), (-121.44, 48.53), (-121.75, 48.54), (-122.24, 48.50), (-122.33, 48.48), (-122.20, 47.98), (-122.30, 47.61),
    (-122.44, 47.25), (-122.90, 47.04), (-122.95, 46.66), (-122.90, 46.28), SEAQ] + I5_WA_TO_OR
    + [(-123.10, 44.05), (-123.30, 43.22), (-123.33, 42.44), (-122.87, 42.33), (-122.71, 42.19), EMI,
    (-122.71, 42.19), (-122.60, 41.95), (-122.63, 41.73), (-122.38, 41.42)] + SHASTA_TO_REDDING + REDDING_SOUTH[1:])

H_ROUTE = (HWY88_W_TO_E + [(-119.93, 38.76), (-119.82, 38.78), (-119.77, 38.95)] + US50_W_TO_E + [GBU] + BAKER_TO_FRUITA + [FRU]
    + [(-111.42, 38.30)] + HWY12[1:] + [BRY,
    (-112.17, 37.67), (-112.32, 37.75), (-112.43, 37.65), (-112.53, 37.49), (-112.83, 37.62), (-113.06, 37.68), (-113.55, 37.67),
    (-113.92, 37.80), (-114.39, 37.79), CAT,
    (-114.51, 37.61), (-115.19, 37.46), (-115.73, 37.65), (-116.37, 38.19), (-117.23, 38.07), (-117.89, 38.03), (-118.32, 37.97),
    (-118.48, 37.82), (-118.77, 37.86), (-118.99, 37.92), (-119.10, 37.91), JUNE] + HOME_TO_TIOGA[::-1][1:])

I_ROUTE = (KINGS_TO_HOME[4:][::-1] + [(-119.35, 36.20), (-119.25, 35.77)] + LONEPINE_TO_SEQUOIA[:9][::-1] + [
    (-117.87, 36.49), (-117.47, 36.34), (-117.15, 36.61), (-116.87, 36.46), (-116.41, 36.30), (-115.98, 36.21), (-115.25, 36.06),
    (-115.10, 36.25), (-114.80, 36.45), VOF,
    (-114.80, 36.45), (-114.07, 36.80), (-113.58, 37.10), (-113.30, 37.18), (-113.00, 37.19), ZION,
    (-112.94, 37.21), (-112.68, 37.23), (-112.64, 37.28), (-112.53, 37.49), (-112.43, 37.65), (-112.32, 37.75), (-112.17, 37.67), BRY]
    + HWY12[::-1] + [FRU] + BAKER_TO_FRUITA[::-1] + [GBL, (-114.12, 39.01)] + US50_W_TO_E[::-1][1:] + [WASH,
    (-119.81, 39.53), (-120.18, 39.33), (-120.33, 39.32), (-121.08, 38.90), (-121.49, 38.58), (-121.74, 38.55), (-122.04, 38.25),
    (-122.06, 37.90), (-121.93, 37.70), HOME])

# ---- shared text ----
CRATER_CAMP = "Mazama Campground, Crater Lake NP · book through Explore Crater Lake (the park concessioner) · usually open June to late Sept · showers and camp store"
CRATER_NOTE = "The lakeshore trail at Cleetwood Cove is closed for rebuilding, so there are no boat tours or swimming in 2026–2028. Part of East Rim Drive was also closed in summer 2026; check 2027 road status before counting on the full loop."
CRATER_HIKES = ["Watchman Peak, about 1.6 mi round trip on West Rim Drive (approx.)", "Sun Notch, about 0.8 mi (approx.)", "Annie Creek loop from the campground, about 1.7 mi"]
FRUITA_CAMP = "Fruita Campground, Capitol Reef NP · Recreation.gov, every site by reservation (no first-come sites) · grassy and shaded in the historic orchards, flush toilets, no showers, no cell service"
FRUITA_HIKES = ["Grand Wash narrows, flat sand, about 2.2 mi one way", "Capitol Gorge to the Pioneer Register, about 2 mi round trip", "Hickman Bridge, 1.8 mi round trip with a 400 ft climb", "Petroglyph boardwalk on Hwy 24, a few minutes"]
BRYCE_CAMP = "North Campground, Bryce Canyon NP · Recreation.gov, 6 months ahead (Sunset Campground opens only 14 days ahead) · 8,000 ft, cool nights · free park shuttle"
BRYCE_HIKES = ["Rim Trail, Sunset to Sunrise Point, 1 mi paved", "Mossy Cave to a little waterfall, under 1 mi (approx.)", "Queen's Garden, 1.8 mi round trip (steep climb back up with the carrier)"]
MTSHASTA = "Mt. Shasta city: Seven Suns (veg wraps, closes 2 pm), Yaks (separate veg menu) or Shri Ram Indian (vegetarian owners)"
TURTLE = "Redding: Turtle Bay Exploration Park and the Sundial Bridge, a big toddler break"
WHOA = "Lee Vining: Whoa Nellie Deli in the Mobil station, with a few veg dishes and a Mono Lake view (open about late April to early October)"
HELLS = "Boulder: Hell's Backbone Grill & Farm, farm-to-table with vegetarian dishes (seasonal, book ahead); Kiva Koffeehouse on the cliffs of Hwy 12"

PLANS = [
 dict(key="F", name="Washington coast loop", tag="Oregon coast · Olympic · Mount Rainier · Crater Lake", nights="17 nights", month="July–Aug",
      group="later", chip="Cool coast; book 6 months out", warn=False, color="#2e7d4f", route=F_ROUTE, hl=["California", "Oregon", "Washington"],
      stops=[("Jedediah Smith", JED), ("South Beach / Newport", NEWPORT), ("Kalaloch", KAL), ("Lake Crescent", FAIR),
             ("Cougar Rock", COUG), ("Silver Falls", SILV), ("Crater Lake", MAZ), ("Fowlers", FOWL)],
      why="The classic Pacific Northwest loop: up the coast for tidepools, rainforest and Lake Crescent, then home inland past Mount Rainier, Silver Falls and Crater Lake. The longest day is about 6.5 hours. Every campground fits your van; Fairholme is the tightest at 21 ft.",
      forumTitle="Before you book",
      forum=["Mount Rainier did not require a timed-entry reservation anywhere in the park in 2026. Check again for 2027.",
             "Olympic: Kalaloch, Fairholme and Hoh take reservations only in summer (mid-May or June to September). Fairholme releases sites in staggered blocks by loop.",
             "Hwy 101 Hoh River Bridge: after emergency repairs in fall 2026 it runs one lane, with a signal.",
             "Oregon State Parks (South Beach, Silver Falls) open reservations 6 months ahead at 6 AM.",
             "Crater Lake: no lakeshore access 2026–2028.",
             "The hourly Sprinter-Source read-through now also saves Washington and Oregon threads, and will add owner tips here as it finds them."],
      legs=[
        leg("Days 1–2", "Home", "Jedediah Smith", "6.5–7 hr · ~370 mi", "680 → I-80 → 37 → 101 north through Humboldt → Crescent City → Hwy 199 to Hiouchi",
            "Avenue of the Giants as a scenic bypass of 101; elk in the meadow at Prairie Creek",
            "Jedediah Smith Redwoods SP · ReserveCalifornia, 6 months ahead · showers, Smith River beach · vehicles up to about 25 ft",
            ["Gravel beach and swimming hole on the Smith River by camp", "Drive Howland Hill Road (narrow gravel, fine in a van)"],
            ["Stout Grove, 0.5 mi loop", "Simpson-Reed Grove, 1 mi"],
            "Longest day of the trip. To soften it, start with 2 nights at Burlington (the North loop's first stop) and turn this into a 3-hour drive."),
        leg("Days 3–4", "Jedediah Smith", "South Beach / Newport", "5 hr · ~240 mi", "199 → 101 north along the whole southern Oregon coast",
            "Brookings, Bandon Old Town, the Coos Bay dunes, Florence Old Town",
            "South Beach State Park, Newport · Oregon State Parks, 6 months ahead at 6 AM · showers, paved path to the jetty",
            ["Oregon Coast Aquarium, a short ride from camp", "Hatfield Marine Science Center touch tanks", "Tidepools at Yaquina Head's Cobble Beach (go at low tide)"],
            ["South Jetty Trail, flat and paved", "Captain Cook Trail at Cape Perpetua, about 1 mi, for Thor's Well (40 min south)"]),
        leg("Days 5–7", "South Beach / Newport", "Kalaloch", "5.5–6 hr · ~250 mi", "101 north: Lincoln City, Tillamook, Cannon Beach, the Astoria bridge, Willapa Bay, Lake Quinault",
            "Tillamook Creamery; Cannon Beach and Haystack Rock",
            "Kalaloch, Olympic NP · Recreation.gov, reservations required mid-May to late Sept · bluff sites above the beach · no showers (nearest at Queets, 6 mi)",
            ["Ruby Beach sea stacks", "Beach 4 tidepools", "The Tree of Life, a spruce hanging over a gap in the bluff"],
            ["Hoh Rain Forest Hall of Mosses, 0.8 mi (1 hr north; arrive before 10 am or after 5 pm to skip the entrance line)", "Quinault Rain Forest Nature Trail, 0.5 mi, on the way in"],
            "Three nights here gives you a rest day after three driving legs in a row."),
        leg("Days 8–9", "Kalaloch", "Lake Crescent", "1.5–2 hr · ~75 mi", "101 north past Forks, then east along Lake Crescent",
            "Forks for groceries; the Sol Duc Valley turnoff",
            "Fairholme, Lake Crescent · Recreation.gov, released in staggered blocks by loop · vehicles up to 21 ft (your van fits) · some lakeside walk-in sites",
            ["Wade in the cold, clear lake", "Day trip to Hurricane Ridge (about 1 hr): paved meadow paths, sometimes snow into July"],
            ["Marymere Falls, 1.8 mi", "Sol Duc Falls, 1.6 mi", "Spruce Railroad Trail, paved, to the Devil's Punchbowl (about 2 mi round trip)"],
            "Alternative: Sol Duc Hot Springs campground (Recreation.gov) next to the resort's soaking pools."),
        leg("Days 10–11", "Lake Crescent", "Cougar Rock", "4.5 hr · ~190 mi", "101 east to Port Angeles and Sequim → south along Hood Canal → Olympia → Hwy 7 to Ashford → Nisqually Entrance",
            "Sequim lavender farms (peak in July); optional Port Townsend detour",
            "Cougar Rock, Mount Rainier NP · Recreation.gov · 8 mi below Paradise",
            ["Paradise wildflower meadows (late July and August)", "Longmire's historic village", "Reflection Lakes"],
            ["Myrtle Falls, 1 mi, paved", "Nisqually Vista, 1.2 mi", "Trail of the Shadows, 0.7 mi", "Carter Falls, about 2.2 mi from camp"]),
        leg("Days 12–13", "Cougar Rock", "Silver Falls", "3.5–4 hr · ~200 mi", "Hwy 7 → Hwy 12 → I-5 south through Portland → Salem → east to the park",
            "Mount St. Helens Visitor Center at Silver Lake, just off I-5 at Castle Rock",
            "Silver Falls State Park · Oregon State Parks, 6 months ahead · showers",
            ["Walk behind 177-ft South Falls", "Big lawn and playground at the South Falls day-use area"],
            ["South Falls loop, about 1 mi", "Down to Lower South Falls (steep steps; carrier only)"]),
        leg("Days 14–15", "Silver Falls", "Crater Lake", "4.5 hr · ~235 mi", "I-5 to Eugene → Hwy 58 over Willamette Pass → 97 south → Hwy 62 to Mazama Village",
            "Salt Creek Falls, a short walk off Hwy 58", CRATER_CAMP,
            ["Rim Village views and the lodge porch", "Junior Ranger booklet"], CRATER_HIKES, CRATER_NOTE),
        leg("Days 16–17", "Crater Lake", "Fowlers", "2.5–3 hr · ~140 mi", "Hwy 62 → 97 south through Klamath Falls → Weed → Hwy 89 to McCloud",
            "Klamath Basin bird refuges", "Fowlers Campground, McCloud River · Recreation.gov · water, vault toilets",
            ["Lake Siskiyou beach", "Mt. Shasta City Park, where the Sacramento River starts as a spring"],
            ["Lower → Middle McCloud Falls (approx. 3 mi round trip)"]),
        leg("Day 18", "Fowlers", "Home", "4.5–5 hr · ~300 mi", "Hwy 89 → I-5 south → I-505 → I-80 → 680", "", "", [], [])]),

 dict(key="G", name="Cascade volcanoes loop", tag="Lassen · Crater Lake · Bend · Columbia Gorge · Rainier · North Cascades", nights="17 nights", month="Late July–Aug",
      group="later", chip="High passes: snow until early July", warn=True, color="#9b3d6b", route=G_ROUTE, hl=["California", "Oregon", "Washington"],
      stops=[("Manzanita Lake", MANZ), ("Crater Lake", MAZ), ("Tumalo / Bend", TUM), ("Hood River", HR), ("Ohanapecosh", OHAN),
             ("Colonial Creek", COL), ("Seaquest / St. Helens", SEAQ), ("Emigrant Lake / Ashland", EMI)],
      why="Inland the whole way, so it's drier and sunnier than the coast, with a volcano at almost every stop and three cute towns: Bend, Hood River and Ashland. North Cascades campgrounds and high trails are only reliably snow-free from mid-July, so go late July or August.",
      forumTitle="Before you book",
      forum=["Colonial Creek releases half its sites 6 months ahead and the rest 7 days ahead; it closes for the season in mid-September.",
             "North Cascades banned all campfires and charcoal from June 29, 2026; expect similar rules in 2027.",
             "Mount Rainier: no timed entry in 2026, including at Sunrise.",
             "Crater Lake: no lakeshore access 2026–2028; check East Rim Drive status.",
             "Oregon State Parks (Tumalo, Memaloose) open reservations 6 months ahead at 6 AM.",
             "The hourly Sprinter-Source read-through now also saves Washington and Oregon threads, and will add owner tips here as it finds them."],
      legs=[
        leg("Days 1–2", "Home", "Manzanita Lake", "4.5 hr · ~270 mi", "680 → I-80 → I-505 → I-5 north → Redding → Hwy 44 east",
            "Red Bluff or Redding for lunch", "Manzanita Lake, Lassen NP · Recreation.gov · camp store, showers and kayak rentals by the lake",
            ["Paddle Manzanita Lake with Lassen Peak behind it", "Loomis Museum"],
            ["Manzanita Lake loop, 1.8 mi, flat", "Lily Pond nature trail, about 1 mi (approx.)"]),
        leg("Days 3–4", "Manzanita Lake", "Crater Lake", "4.5 hr · ~235 mi", "Hwy 89 north past Burney Falls and McCloud → Weed → 97 → Klamath Falls → Hwy 62",
            "Subway Cave in Old Station; Burney Falls overlook", CRATER_CAMP,
            ["Rim Village views and the lodge porch", "Junior Ranger booklet"], CRATER_HIKES, CRATER_NOTE),
        leg("Days 5–6", "Crater Lake", "Tumalo / Bend", "2–2.5 hr · ~110 mi", "North Entrance Road → Hwy 138 → 97 north",
            "Lava Lands Visitor Center and the road up Lava Butte",
            "Tumalo State Park on the Deschutes, 10 min from downtown Bend · Oregon State Parks, 6 months ahead · showers. Soda Creek (Recreation.gov) is the high-country pick: a small Forest Service campground by Sparks Lake under Broken Top, 30 min west on the Cascade Lakes Highway (about July–Sept)",
            ["High Desert Museum (live animals, great with kids)", "Drake Park and Mirror Pond downtown", "Wade the Deschutes at Riverbend Park"],
            ["Tumalo Falls viewpoint, a few steps (the last miles of road are gravel)", "Smith Rock rim trail, 1–2 mi (approx.)", "Lava River Cave, 2.2 mi round trip (seasonal; reservation; bring jackets)"]),
        leg("Days 7–8", "Tumalo / Bend", "Hood River", "3 hr · ~150 mi", "97 → Hwy 26 past Mt. Hood → Hwy 35 down the Hood River Valley",
            "Timberline Lodge detour, 6 mi up from Government Camp",
            "Memaloose State Park (Oregon State Parks; freeway and train noise) or Lost Lake Resort (private, 30 min up the valley, Mt. Hood reflections)",
            ["Hood River waterfront park: sandy beach and playground", "Fruit Loop farm stands (cherries in July, peaches and pears in August)"],
            ["Multnomah Falls to the bridge, 1 mi round trip", "Lost Lake loop, 3.2 mi, flat", "Latourell Falls lower viewpoint, a short walk"],
            "Check whether Oregon's summer timed-use permits for the Columbia Gorge waterfall corridor are in place for 2027."),
        leg("Days 9–10", "Hood River", "Ohanapecosh", "3.5–4 hr · ~170 mi", "Hood River bridge → Hwy 14 east → 97 north via Goldendale and Yakima → Hwy 12 over White Pass → Hwy 123",
            "Maryhill's Stonehenge replica; Yakima fruit stands",
            "Ohanapecosh, Mount Rainier NP · Recreation.gov · old-growth riverside sites, lower and warmer than Paradise. The whole Ohanapecosh area (campground, visitor center, trailhead) was closed for construction through 2026, so confirm it reopens for 2027; backup: White River campground on the Sunrise side",
            ["Day trip to Paradise via Stevens Canyon (about 1 hr)", "Day trip to Sunrise (about 1 hr)"],
            ["Silver Falls loop, 2.7 mi from camp", "Tipsoo Lake loop, 0.5 mi, at Chinook Pass", "Naches Peak loop, 3.2 mi, wildflowers in August"]),
        leg("Days 11–13", "Ohanapecosh", "Colonial Creek", "5 hr · ~230 mi", "Hwy 123 → 410 over Cayuse Pass → Enumclaw → I-405/I-5 north (avoid Seattle rush hour) → Hwy 20 east from Burlington",
            "La Conner, a small waterfront town 15 min off I-5, for lunch",
            "Colonial Creek North or South, on Diablo Lake · Recreation.gov (half the sites 6 months ahead, the rest 7 days ahead) · closes mid-September",
            ["Diablo Lake overlook", "Trail of the Cedars suspension bridge in Newhalem", "Day trip over Washington Pass to Winthrop's Old West main street"],
            ["Thunder Knob, 3.6 mi from camp", "Rainy Lake, paved, about 2 mi round trip", "Trail of the Cedars, 0.3 mi loop"],
            "Three nights here gives you a rest day."),
        leg("Days 14–15", "Colonial Creek", "Seaquest / St. Helens", "4.5 hr · ~240 mi", "Hwy 20 west → I-5 south through Seattle, Tacoma and Olympia → Castle Rock",
            "Skagit Valley farm stands near Burlington",
            "Seaquest State Park, across from the Mount St. Helens Visitor Center at Silver Lake · Washington State Parks reservations · showers",
            ["Visitor center exhibits and the Silver Lake wetland boardwalk", "Drive up Hwy 504 toward the volcano (check how far it's open; a 2023 landslide closed the last miles to Johnston Ridge)"],
            ["Silver Lake boardwalk, about 1 mi", "Coldwater Lake's short lakeside boardwalk (approx. 0.6 mi)"]),
        leg("Days 16–17", "Seaquest / St. Helens", "Emigrant Lake / Ashland", "5.5 hr · ~330 mi", "I-5 south through Portland, Salem, Eugene and Grants Pass",
            "Eugene's 5th Street Public Market for lunch",
            "Emigrant Lake County Park, 10 min from downtown Ashland · Jackson County Parks · summer waterslides",
            ["Lithia Park's creek and playground", "Swimming at Emigrant Lake"], ["Lithia Park loop, 1–2 mi"]),
        leg("Day 18", "Emigrant Lake / Ashland", "Home", "5.5–6 hr · ~355 mi", "I-5 south over the Siskiyous → Redding → I-505 → I-80 → 680", "", "", [], [])]),

 dict(key="H", name="Capitol Reef by the Loneliest Road", tag="Hope Valley · Great Basin · Capitol Reef · Hwy 12 · Bryce · June Lake", nights="13 nights", month="June",
      group="later", chip="Hot and stormy in Jul–Aug: go in June", warn=True, color="#c4661f", route=H_ROUTE, hl=["California", "Nevada", "Utah"],
      stops=[("Hope Valley", HOPE), ("Great Basin", GBU), ("Capitol Reef", FRU), ("Bryce Canyon", BRY), ("Cathedral Gorge", CAT), ("June Lake", JUNE)],
      why="Out across Nevada on US 50 and back on empty highways to the Eastern Sierra, with high, cool stops on either side of Capitol Reef. Go in June, before monsoon flash floods and the hottest weeks. In mid-August, expect highs near 90°F at Fruita and afternoon storms.",
      forumTitle="Before you book",
      forum=["Fruita (Capitol Reef) has no first-come sites any time of year; cancellations reappear, even on the same day.",
             "Great Basin: Upper Lehman Creek books 6 months ahead. Vehicles over 24 ft can't go past it on Wheeler Peak Scenic Drive (your van is under).",
             "Bryce: North Campground books 6 months ahead, Sunset only 14 days ahead.",
             "Cathedral Gorge takes no reservations; arrive by early afternoon.",
             "Capitol Reef flash floods are most common from July to September, and can hit under blue skies when it storms upstream.",
             "The hourly Sprinter-Source read-through now also saves Utah and Nevada threads, and will add owner tips here as it finds them."],
      legs=[
        None,  # filled from Plan C's Hope Valley leg in build_page.py
        leg("Days 3–4", "Hope Valley", "Great Basin", "6.5–7 hr · ~410 mi", "Hwy 88 → Minden → Carson City → US 50 east through Fallon, Austin, Eureka and Ely → Hwy 487 to Baker",
            "Sand Mountain; Austin and Eureka, tiny 1860s mining towns",
            "Upper Lehman Creek, Great Basin NP · Recreation.gov, 6 months ahead · 7,500 ft, cool nights, vault toilets",
            ["Lehman Caves tour (book on Recreation.gov)", "Ranger night-sky program", "Wheeler Peak Scenic Drive"],
            ["Bristlecone Pine Trail from Wheeler Peak Campground, about 2.8 mi round trip", "Alpine Lakes loop, about 2.7 mi (approx.)", "Lehman Creek streamside walk from camp"],
            "The longest day in any of these plans. To split it, add a night at Berlin-Ichthyosaur State Park (fossils and a ghost town, about 4.5 hr from Hope Valley)."),
        leg("Days 5–7", "Great Basin", "Capitol Reef", "4.5 hr · ~250 mi", "US 6/50 east to Delta → Salina → Hwy 24 through Loa and Torrey",
            "Delta for groceries", FRUITA_CAMP,
            ["Pick fruit in the orchards (cherries and apricots in June and July)", "Fruit pies at the Gifford Homestead", "Scenic Drive and its gravel Capitol Gorge and Grand Wash spurs (fine in 2WD when dry)"],
            FRUITA_HIKES,
            "Three nights: this is the stop you came for. Stay out of narrow washes if storms are forecast anywhere upstream."),
        leg("Days 8–9", "Capitol Reef", "Bryce Canyon", "2.5–3 hr · ~120 mi", "Scenic Byway 12 over Boulder Mountain and the Hogsback to Escalante and Tropic",
            "Boulder, Escalante and the Hogsback ridge", BRYCE_CAMP,
            ["Sunrise or sunset at Sunset Point", "Junior Ranger program"], BRYCE_HIKES),
        leg("Days 10–11", "Bryce Canyon", "Cathedral Gorge", "3.5 hr · ~180 mi", "Hwy 12 → US 89 → Hwy 14 past Cedar Breaks → Cedar City → Hwy 56 west into Nevada",
            "Cedar Breaks rim overlooks at 10,000 ft",
            "Cathedral Gorge State Park, Panaca NV · first-come, first-served · free hot showers, shade ramadas, playground",
            ["Explore the Moon Caves, narrow clay passages kids love", "Pioche, an old mining town 15 min north"],
            ["Moon Caves, under 1 mi (approx.)", "Miller Point overlook, about 1 mi (approx.)"]),
        leg("Days 12–13", "Cathedral Gorge", "June Lake", "6 hr · ~335 mi", "US 93 → Hwy 375 → Tonopah → US 6 → Benton → Hwy 120 to 395",
            "Tonopah's restored Mizpah Hotel and Historic Mining Park; Benton Hot Springs",
            "Oh! Ridge, June Lake · Recreation.gov, 6 months ahead · sandy beach on the lake",
            ["June Lake beach", "Mono Lake South Tufa boardwalk"], ["Parker Lake, about 3.8 mi round trip (approx.)", "Panorama Dome, short"]),
        leg("Day 14", "June Lake", "Home", "5 hr · ~260 mi", "395 → Tioga Pass through Yosemite → Hwy 120 → 580/680",
            "Tuolumne Meadows picnic", "", [], [],
            "If Tioga is still closed (it can stay shut into June after a big winter), go home over Sonora Pass (Hwy 108) or Carson Pass (Hwy 88), each about 5.5 hr.")]),

 dict(key="I", name="Utah parks fall loop", tag="Death Valley · Valley of Fire · Zion · Bryce · Capitol Reef · Great Basin", nights="15 nights", month="Late Sept–mid Oct",
      group="later", chip="Fall (or spring) trip; too hot in summer", warn=False, color="#7b5a3a", route=I_ROUTE, hl=["California", "Nevada", "Utah"],
      stops=[("Lone Pine", LONE), ("Valley of Fire", VOF), ("Zion", ZION), ("Bryce Canyon", BRY), ("Capitol Reef", FRU), ("Great Basin", GBL), ("Washoe Lake", WASH)],
      why="All the big desert stops in their comfortable season: highs in the 60s to 80s, apples in the Fruita orchards and aspens turning at Great Basin. Zion, Bryce and Capitol Reef are a short chain, so the middle legs are only 2–3 hours.",
      forumTitle="Before you book",
      forum=["Zion: Watchman books 6 months ahead and is reservation-only. South Campground reopened in May 2026 with 14-day reservations.",
             "Zion–Mt. Carmel tunnel: size limits enforced since June 2026 (7'10\" wide, 11'4\" tall, 35'9\" long). Your van is well under them, so no escort is needed.",
             "Valley of Fire: Atlatl Rock has hot showers. Some sites are reservable on ReserveNevada; others are first-come. Several trails close for heat from mid-May each year.",
             "Great Basin in October: Lower Lehman Creek is open all year and reservable 4 days ahead. Baker Creek stays open until weather closes it.",
             "Fruita has no first-come sites; book the day the window opens.",
             "The hourly Sprinter-Source read-through now also saves Utah and Nevada threads, and will add owner tips here as it finds them."],
      legs=[
        leg("Days 1–2", "Home", "Lone Pine", "6.5 hr · ~390 mi", "101 → 152 → 99 south → Bakersfield → Hwy 178 over Walker Pass → 395 north",
            "Kernville about halfway, by the river",
            "Lone Pine Campground (Recreation.gov) or Tuttle Creek (BLM, first-come) · both below Whitney Portal",
            ["Alabama Hills arches and movie-set boulders", "Museum of Western Film History"],
            ["Mobius Arch loop, 0.6 mi", "Whitney Portal falls, a short walk"],
            "If Tioga is still open in late September, you can go through Yosemite and down 395 instead: about 7 hr, and much prettier."),
        leg("Days 3–4", "Lone Pine", "Valley of Fire", "5 hr · ~270 mi", "Hwy 190 across Death Valley (Panamint Springs, Stovepipe Wells, Furnace Creek) → Pahrump → Las Vegas → I-15 north",
            "Mesquite Flat Sand Dunes; Zabriskie Point",
            "Atlatl Rock, Valley of Fire State Park · some sites reservable on ReserveNevada, others first-come · hot showers",
            ["Climb the stairs to the Atlatl Rock petroglyphs", "Elephant Rock", "Lost City Museum in Overton"],
            ["Mouse's Tank, 0.75 mi", "Fire Wave, 1.5 mi", "White Domes loop, 1.1 mi"],
            "Death Valley is often still in the 90s in early October; cross it in the morning."),
        leg("Days 5–6", "Valley of Fire", "Zion", "2.5 hr · ~140 mi", "I-15 north via Mesquite and St. George → Hwy 9 to Springdale",
            "St. George for groceries",
            "Watchman Campground, Zion NP · Recreation.gov, 6 months ahead, reservation only · walk to the shuttle at the visitor center",
            ["Free canyon shuttle", "Wade the Virgin River at the end of the Riverside Walk"],
            ["Pa'rus Trail, paved, from camp", "Riverside Walk, 2.2 mi round trip, paved", "Lower Emerald Pool, about 1.2 mi round trip (approx.)"]),
        leg("Days 7–8", "Zion", "Bryce Canyon", "2 hr · ~85 mi", "Zion–Mt. Carmel Highway through the tunnel → US 89 north → Hwy 12 through Red Canyon",
            "Checkerboard Mesa; Red Canyon's arches over the road", BRYCE_CAMP,
            ["Sunrise or sunset at Sunset Point", "Junior Ranger program"], BRYCE_HIKES,
            "Bryce sits at 8,000 ft, so October nights drop below freezing. Bring warm layers for the kid."),
        leg("Days 9–11", "Bryce Canyon", "Capitol Reef", "2.5–3 hr · ~120 mi", "Scenic Byway 12 via Escalante, the Hogsback and Boulder Mountain",
            "Aspens turning on Boulder Mountain", FRUITA_CAMP,
            ["Pick apples in the orchards (fall)", "Fruit pies at the Gifford Homestead", "Scenic Drive and its gravel spurs"], FRUITA_HIKES,
            "Three nights: the reason for the trip."),
        leg("Days 12–13", "Capitol Reef", "Great Basin", "4.5 hr · ~250 mi", "Hwy 24 → Salina → US 50/6 west via Delta → Baker",
            "Delta for groceries",
            "Lower Lehman Creek (open all year, reservable 4 days ahead) or Baker Creek (gravel road, until weather closes it), Great Basin NP",
            ["Lehman Caves tour (book on Recreation.gov)", "Wheeler Peak Scenic Drive if it isn't closed by snow", "Golden aspens along Lehman Creek"],
            ["Lehman Creek streamside walk", "Bristlecone Pine Trail, about 2.8 mi round trip, if the upper road is open"]),
        leg("Days 14–15", "Great Basin", "Washoe Lake", "6.5 hr · ~395 mi", "US 50 west across Nevada → Carson City → I-580 north",
            "Austin and Eureka mining towns; Sand Mountain",
            "Washoe Lake State Park, between Carson City and Reno · Nevada State Parks (check reservations and dates)",
            ["Virginia City's wooden-sidewalk main street (30 min)", "Nevada State Railroad Museum in Carson City"],
            ["Washoe Lake shoreline and dunes"]),
        leg("Day 16", "Washoe Lake", "Home", "4.5 hr · ~250 mi", "Reno → I-80 west over Donner Pass → Sacramento → I-80 → 680", "", "", [], [])]),
]

R, RB, L_, LB = ("r", -10), ("r", 22), ("l", -10), ("l", 22)
LAB = {"F": [R, L_, L_, ("r", -16), R, R, R, R], "G": [R, L_, R, R, R, R, L_, RB], "H": [L_, R, R, RB, ("r", -16), RB], "I": [R, LB, LB, RB, ("r", -14), LB, R]}

TOWNS = [("Portland", -122.68, 45.52), ("Seattle", -122.33, 47.61), ("Bend", -121.31, 44.06), ("Medford", -122.87, 42.33),
         ("Eugene", -123.09, 44.05), ("Yakima", -120.51, 46.60), ("Port Angeles", -123.43, 48.12), ("Astoria", -123.83, 46.19),
         ("Las Vegas", -115.14, 36.17), ("St. George", -113.58, 37.10), ("Ely", -114.89, 39.25), ("Tonopah", -117.23, 38.07),
         ("Cedar City", -113.06, 37.68), ("Fallon", -118.78, 39.47), ("Klamath Falls", -121.78, 42.22), ("Crescent City", -124.20, 41.76),
         ("Delta", -112.58, 39.35)]

SUTTER = ["Sutter Creek: walkable Gold Rush Main Street; Hotel Sutter restaurant for a sit-down lunch", "Jackson: historic downtown next door for a stroll and a coffee"]
EAT = {
 ("F",0): ["Healdsburg plaza (about 1.5 hr in): Little Saint is fully plant-based; Costeaux bakery is on your saved list",
           "Arcata (about 4.5 hr in): Wildflower Cafe, all-vegetarian (closed Tue), then the town plaza for a run-around"],
 ("F",1): ["Bandon Old Town: harbor boardwalk and shops, about halfway", "Florence Old Town on the Siuslaw River, a walkable bayfront for a late lunch",
           "Newport's Nye Beach district for dinner and a beach walk"],
 ("F",2): ["Tillamook Creamery: free self-guided tour, grilled cheese and ice cream, an easy toddler stop", "Cannon Beach: walkable village; Haystack Rock tidepools at low tide",
           "Astoria: hillside downtown and riverwalk; Fort George Brewery has vegetarian options"],
 ("F",3): ["Forks: groceries and laundry", "Picnic at the Lake Crescent Lodge lawn"],
 ("F",4): ["Port Townsend (about a 30-min detour): Victorian brick downtown on the water", "Olympia: Percival Landing boardwalk and the farmers market (Thu–Sun in summer)",
           "Northwest Trek Wildlife Park near Eatonville: a tram ride past bison and elk, a big toddler break", "Ashford: Copper Creek Inn for berry pie near the park entrance"],
 ("F",5): ["Portland has lots of vegetarian food, but time it around rush hour", "Silverton, 15 min from camp: small downtown and the Oregon Garden"],
 ("F",6): ["Eugene: 5th Street Public Market for lunch", "Picnic at Salt Creek Falls on Hwy 58"],
 ("F",7): ["Klamath Falls: lakeside Veterans Memorial Park", MTSHASTA],
 ("F",8): [TURTLE, "Red Bluff: small downtown near the Sacramento River"],
 ("G",0): ["Red Bluff: small historic downtown by the Sacramento River", TURTLE],
 ("G",1): ["Picnic at Burney Falls", MTSHASTA],
 ("G",2): ["Bend downtown and the Old Mill District for food, a walk by the river, and lots of vegetarian-friendly options", "Sisters (30 min): Western-front little town with a good bakery"],
 ("G",3): ["Timberline Lodge or Government Camp for a hot chocolate with Mt. Hood views", "Hood River downtown: walkable, steep little main street; pFriem Family Brewers on the waterfront is kid-friendly with vegetarian dishes"],
 ("G",4): ["Maryhill Museum of Art and its lawn above the Columbia", "Yakima Valley fruit stands along Hwy 12"],
 ("G",5): ["Picnic at Tipsoo Lake at Chinook Pass", "La Conner, a small waterfront town 15 min off I-5, for lunch"],
 ("G",6): ["Skip Seattle at rush hour; Pike Place Market if you want one big-city stop", "Mount St. Helens Visitor Center across from camp"],
 ("G",7): ["Eugene: 5th Street Public Market", "Ashland: very walkable downtown next to Lithia Park; Morning Glory is a breakfast favorite with vegetarian dishes"],
 ("G",8): [MTSHASTA, TURTLE],
 ("H",1): ["Carson City: small downtown and the Nevada State Railroad Museum", "Fallon: last big grocery stop; pack a picnic for US 50",
           "Ely: Nevada Northern Railway museum and vintage train rides, 1 hr before camp"],
 ("H",2): ["Torrey, 15 min from camp: a few cafes and a small grocery", "Gifford Homestead in Fruita for fruit pies (seasonal)"],
 ("H",3): [HELLS, "Escalante: small main street to stretch your legs"],
 ("H",4): ["Cedar City: walkable main street and parks; good for groceries", "Picnic at the Cedar Breaks visitor area at 10,000 ft"],
 ("H",5): ["Tonopah: lunch at the restored Mizpah Hotel; Historic Mining Park", WHOA],
 ("H",6): ["Tuolumne Meadows Grill, if open", "Groveland: Gold Rush-era Main Street; Cellar Door at the Groveland Hotel lists vegetarian dishes"],
 ("I",0): ["Kernville (about halfway): Kern River Brewing has a vegetarian section and outdoor seating; riverside park across the street",
           "Lone Pine: Alabama Hills Cafe & Bakery, many vegetarian items (breakfast and lunch, closed Wed)"],
 ("I",1): ["Furnace Creek: date shakes and a shady picnic spot", "Las Vegas: easy grocery restock off I-15"],
 ("I",2): ["St. George: historic downtown and the Town Square splash pad", "Springdale: walkable town on the shuttle line with plenty of vegetarian-friendly cafes"],
 ("I",3): ["Red Canyon visitor center and paved bike path, just before Bryce", "Ruby's Inn general store for supplies"],
 ("I",4): [HELLS],
 ("I",5): ["Torrey cafes before you leave", "Delta for groceries"],
 ("I",6): ["Ely: Nevada Northern Railway (vintage train rides)", "Austin and Eureka: tiny 1860s mining towns on US 50", "Carson City: Nevada State Railroad Museum"],
 ("I",7): ["Truckee: historic downtown for lunch", "Auburn Old Town, just off I-80"],
}
