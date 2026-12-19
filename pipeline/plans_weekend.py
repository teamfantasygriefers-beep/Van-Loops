"""Plans O–T: Friday-to-Sunday weekend trips close to home (Santa Cruz Mountains and nearby coast). Imported by build_page.py."""
import hikes as HK, hike_desc as HD, seasons as SE
import vias

E, M, H = "Easy", "Moderate", "Hard"
A = "Activity"
HOME = (-121.90, 37.43)

def leg(days, frm, to, drive, route, way, camp, todo, hikes, note=""):
    return dict(days=days, frm=frm, to=to, drive=drive, route=route, way=way, camp=camp, todo=todo, hikes=hikes, note=note)

COWELL = (-122.048, 37.053); MEMO = (-122.2912, 37.2763); BRIGHT = (-121.9349, 36.9807)
MADONNA = (-121.7092, 37.0029); SANB = (-122.062, 37.2349); HMB = (-122.4457, 37.4663)

vias.T.update(dict(LosGatos=(-121.98, 37.23), ScottsValley=(-122.01, 37.05), Woodside=(-122.25, 37.43), LaHonda=(-122.27, 37.32),
                   Capitola=(-121.95, 36.98), Saratoga=(-122.03, 37.26), Hwy92=(-122.40, 37.49), MorganHill=(-121.65, 37.13)))
vias.V.update({
 ('O', 0): 'LosGatos ScottsValley', ('O', 1): 'ScottsValley LosGatos',
 ('P', 0): 'Woodside LaHonda', ('P', 1): 'LaHonda Woodside',
 ('Q', 0): 'LosGatos ScottsValley Capitola', ('Q', 1): 'Capitola ScottsValley LosGatos',
 ('R', 0): 'MorganHill Gilroy', ('R', 1): 'Gilroy MorganHill',
 ('S', 0): 'Saratoga', ('S', 1): 'Saratoga',
 ('T', 0): 'Hwy92', ('T', 1): 'Hwy92',
})

def route_for(key, stops):
    pts = [HOME]
    for i, end in enumerate([s[1] for s in stops] + [HOME]):
        pts += [vias.T[n] for n in vias.V[(key, i)].split()] + [end]
    return pts

HOME_LEG = lambda frm, drive, route, note="": leg("Sunday", frm, "Home", drive, route, "", "", [], [], note)

O_STOPS = [("Henry Cowell Redwoods", COWELL)]
O_LEGS = [
    leg("Fri–Sun", "Home", "Henry Cowell Redwoods", "1 hr · ~40 mi", "680/280 → Hwy 17 over the hill → Scotts Valley → Graham Hill Rd",
        "Leave by 2 pm or after 7 pm: Hwy 17 jams on Friday afternoons",
        "Graham Hill campground, Henry Cowell Redwoods SP · ReserveCalifornia, 6 months ahead · open April through October · pine-and-oak loops, 35-ft limit (you fit)",
        ["Roaring Camp steam train up Bear Mountain, next to the park in Felton", "Santa Cruz Beach Boardwalk and wharf (20 min)",
         "Big Basin day trip: book day-use parking ahead"],
        ["Redwood Grove Loop, 0.8 mi, flat", "Garden of Eden swimming hole (summer)"],
        "Two nights in the redwoods, 40 minutes from home. In winter the campground is closed; New Brighton (the Capitola beach weekend) or Sanborn are open year-round."),
    HOME_LEG("Henry Cowell Redwoods", "1 hr · ~40 mi", "Graham Hill Rd → Scotts Valley → Hwy 17 → 280/680",
             "Leave by noon Sunday to beat the beach traffic back over 17."),
]
P_STOPS = [("Memorial Park / Pescadero", MEMO)]
P_LEGS = [
    leg("Fri–Sun", "Home", "Memorial Park / Pescadero", "1–1.25 hr · ~45 mi", "280 north → Hwy 84 through Woodside → La Honda → Pescadero Creek Rd",
        "Woodside's Robert's Market for supplies; the drive over Skyline is twisty but fine in the van",
        "Memorial County Park, San Mateo County · reservations through the county · old-growth redwoods along Pescadero Creek · the Azalea Flat loop stays open off-season · 35-ft limit. Backup: Portola Redwoods SP up the road (small rigs only).",
        ["Pescadero: Arcangeli Grocery's artichoke bread, Harley Farms goat dairy", "Pescadero and Bean Hollow state beaches, tidepools at low tide",
         "Año Nuevo elephant seals (mid-Dec to March: guided walk only, book ahead)", "Pigeon Point Lighthouse grounds"],
        ["Memorial Park creek and nature trails", "Portola Redwoods: Sequoia Nature Trail"],
        "No cell service in the canyon; download maps before you leave."),
    HOME_LEG("Memorial Park / Pescadero", "1–1.25 hr · ~45 mi", "Pescadero Creek Rd → La Honda → Hwy 84 → 280"),
]
Q_STOPS = [("New Brighton State Beach", BRIGHT)]
Q_LEGS = [
    leg("Fri–Sun", "Home", "New Brighton State Beach", "1 hr · ~50 mi", "680/280 → Hwy 17 → Hwy 1 south → Park Ave, Capitola",
        "Same Hwy 17 rule: leave early or late on Friday",
        "New Brighton State Beach, Capitola · ReserveCalifornia, 6 months ahead · open all year · bluff-top sites above the beach, 36-ft limit · bluff sites cost more",
        ["Beach below the campground (steep trail down)", "Capitola Village and esplanade", "Natural Bridges: monarch butterflies (roughly Oct–Feb) and tidepools",
         "Santa Cruz Boardwalk"],
        ["Forest of Nisene Marks: Aptos Creek to the Loma Prieta epicenter", "West Cliff Drive path"],
        "The best winter weekend on this list: open all year, mild, and the monarchs are in Natural Bridges."),
    HOME_LEG("New Brighton State Beach", "1 hr · ~50 mi", "Hwy 1 → Hwy 17 → 280/680"),
]
R_STOPS = [("Mount Madonna", MADONNA)]
R_LEGS = [
    leg("Fri–Sun", "Home", "Mount Madonna", "1 hr · ~50 mi", "680 → 101 south → Gilroy → Hwy 152 up Hecker Pass to Pole Line Rd",
        "Avoids Hwy 17 entirely; Gilroy for groceries",
        "Mount Madonna County Park, Santa Clara County · reserve with Santa Clara County Parks · open all year · four campgrounds, hookups in Valley View 1, yurts too · 30-ft limit (you fit) · above the fog most of the year",
        ["Henry Miller's old summer estate ruins in the redwoods", "Uvas Canyon waterfalls day trip (30 min; book parking ahead)", "Gilroy Gardens (seasonal)"],
        ["Mount Madonna redwood loops", "Uvas Canyon Waterfall Loop, 1.5 mi"],
        "No Hwy 17 traffic, a dozen-plus miles of trails, and campground loops flat enough for a kid on a bike."),
    HOME_LEG("Mount Madonna", "1 hr · ~50 mi", "Hwy 152 → Gilroy → 101 → 680"),
]
S_STOPS = [("Sanborn County Park", SANB)]
S_LEGS = [
    leg("Fri–Sun", "Home", "Sanborn County Park", "35 min · ~22 mi", "680/280 → Saratoga → Hwy 9 → Sanborn Rd",
        "Saratoga Village for dinner on the way",
        "Sanborn County Park RV campground, Saratoga · Santa Clara County Parks · open all year · 15 sites with water and electric in a parking-lot setting, 30-ft limit · no campfires",
        ["Billy Jones Wildcat Railroad at Oak Meadow Park, Los Gatos (weekends)", "Hakone Gardens, Saratoga", "Castle Rock State Park up Hwy 9"],
        ["Castle Rock Falls overlook", "Sanborn redwood trails from camp"],
        "The 30-minute escape: good for a first test run with the toddler, or when you'd rather not drive."),
    HOME_LEG("Sanborn County Park", "35 min · ~22 mi", "Hwy 9 → Saratoga → 85/280 → 680"),
]
T_STOPS = [("Half Moon Bay", HMB)]
T_LEGS = [
    leg("Fri–Sun", "Home", "Half Moon Bay", "1 hr · ~40 mi", "880 → Hwy 92 over the San Mateo Bridge → Hwy 92 over the hill → Hwy 1 south",
        "Hwy 92 into Half Moon Bay backs up on weekend mornings; Friday evening is usually fine",
        "Francis Beach, Half Moon Bay State Beach · ReserveCalifornia · open all year · grassy bluff by the beach, 40-ft limit",
        ["Half Moon Bay Coastal Trail (paved, flat, good for a stroller or bike)", "Fitzgerald Marine Reserve tidepools at low tide",
         "Pillar Point Harbor for fish and chips"],
        ["Half Moon Bay Coastal Trail", "Purisima Creek Redwoods: Redwood Trail"],
        "Can be foggy and windy; bring layers."),
    HOME_LEG("Half Moon Bay", "1 hr · ~40 mi", "Hwy 92 → San Mateo Bridge → 880"),
]

def P_(key, name, tag, month, chip, color, why, forum, stops, legs):
    return dict(key=key, name=name, tag=tag, nights="2 nights (Fri–Sun)", month=month, group="weekend", chip=chip, warn=False, color=color,
                route=route_for(key, stops), hl=["California"], stops=stops, why=why, forumTitle="Good to know", forum=forum, legs=legs)

PLANS = [
 P_("O", "Henry Cowell redwoods and the steam train", "Redwood Grove · Roaring Camp train · Santa Cruz Boardwalk · Big Basin", "April–Oct", "Campground closed Nov–March",
    "#3f7d4e", "Two nights at Henry Cowell's Graham Hill campground: the flat Redwood Grove Loop, the Roaring Camp steam train next door in Felton, and the Boardwalk 20 minutes away. Big Basin works as a day trip.",
    ["The Graham Hill campground is seasonal (April through October); its reopening after accessibility work slipped from 2025 to April 2026.",
     "Big Basin has no drive-in camping since the 2020 fire; visit as a day trip and reserve day-use parking ahead.",
     "Hwy 17 is the bottleneck: on Friday afternoons leave early or after the commute.",
     "Poison oak is common around the park and campground."], O_STOPS, O_LEGS),
 P_("P", "Old-growth redwoods and Pescadero", "Memorial Park · Portola Redwoods · Pescadero · Año Nuevo seals", "All year (seals mid-Dec–March)", "Elephant seal walks need booking",
    "#7a5c2e", "A redwood canyon on the San Mateo coast side: camp under old growth at Memorial Park, then spend Saturday in Pescadero for artichoke bread, goats and tidepools, or see the elephant seals at Año Nuevo in winter.",
    ["Memorial Park's Azalea Flat loop stays open off-season for tents and camper vans; other loops are summer only.",
     "Año Nuevo: Dec 15 to March 31 you can only see the seals on a docent-led walk, about 3 miles over sand dunes (about 2.5 hours), so plan on the carrier.",
     "Butano State Park's campground is still closed after the 2020 fire; Portola Redwoods is the backup and can close briefly in severe winter storms.",
     "There's essentially no free dispersed camping near San Jose (Van Living Forum), so book a site."], P_STOPS, P_LEGS),
 P_("Q", "Capitola beach weekend", "New Brighton bluff · Capitola Village · Natural Bridges monarchs · Nisene Marks", "All year", "Open year-round; best winter pick",
    "#2c7fb8", "Bluff-top camping above Monterey Bay at New Brighton, a walk from Capitola Village. Beach time, monarchs at Natural Bridges in winter, and a forest walk in Nisene Marks.",
    ["New Brighton is open all year and books on ReserveCalifornia up to 6 months ahead.",
     "Hwy 1 construction near Park Ave can mean detours; northbound, exit at Bay Ave/Porter St.",
     "Bluff sites cost more than the interior ones."], Q_STOPS, Q_LEGS),
 P_("R", "Mount Madonna and Uvas Canyon waterfalls", "Mount Madonna redwoods · Miller ruins · Uvas Canyon falls · Gilroy", "All year (falls best Jan–April)", "No Hwy 17; hookups available",
    "#8c3b5a", "A ridgetop county park between Gilroy and Watsonville with redwoods, four campgrounds and yurts, reached without Hwy 17. Pair it with Uvas Canyon's waterfall loop, which is best after winter rain.",
    ["Mount Madonna is open all year; Valley View 1 has water and electric hookups; sites fit rigs up to 30 ft.",
     "Uvas Canyon requires a parking reservation; the road in narrows to one lane before the entrance.",
     "Fog rolls in and out quickly, so bring layers."], R_STOPS, R_LEGS),
 P_("S", "Sanborn: the 30-minute escape", "Saratoga · Sanborn redwoods · Castle Rock · Billy Jones railroad", "All year", "Hookups; no campfires",
    "#5a6e2c", "The closest overnight in the Santa Cruz Mountains: Sanborn's RV loop has water and electric 3 miles above Saratoga. Easy for a first test run, with the little Los Gatos railroad and Castle Rock nearby.",
    ["The RV section is open all year; walk-in tent sites close mid-October to mid-March.",
     "Sites are close together in a parking-lot layout, and fires aren't allowed.",
     "Reviewers mention ticks; check the toddler after trail time."], S_STOPS, S_LEGS),
 P_("T", "Half Moon Bay on the bluff", "Francis Beach · Coastal Trail · Fitzgerald tidepools · Pillar Point", "All year", "Fog and wind likely",
    "#4b6ea8", "Camp a few steps from the beach at Half Moon Bay State Beach, with a flat paved coastal trail for walks or a bike, tidepools at Fitzgerald, and fish and chips at Pillar Point Harbor.",
    ["Half Moon Bay State Beach fits rigs up to 40 ft and is open all year.",
     "To get to the coast, cut across on Hwy 92 and time it to miss commute traffic (Van Living Forum).",
     "Check a tide chart for Fitzgerald; the tidepools are best at a minus tide."], T_STOPS, T_LEGS),
]

LAB = {k: [("r", -10)] for k in "OPQRST"}
TOWNS = [("Santa Cruz", -122.03, 36.97), ("Half Moon Bay", -122.43, 37.46), ("Gilroy", -121.57, 37.00), ("Los Gatos", -121.98, 37.23), ("Watsonville", -121.76, 36.91)]
EAT = {
 ("O", 0): ["Felton: Roaring Camp and a small main street", "Santa Cruz Wharf and Boardwalk"],
 ("P", 0): ["Pescadero: Arcangeli Grocery (artichoke bread), Duarte's Tavern", "Woodside: Robert's Market"],
 ("Q", 0): ["Capitola Village: beach, esplanade, cafes", "Aptos Village farmers market (Saturday)"],
 ("R", 0): ["Gilroy for groceries", "Watsonville's plaza"],
 ("S", 0): ["Saratoga Village", "Los Gatos: Oak Meadow Park and downtown"],
 ("T", 0): ["Half Moon Bay's Main Street", "Pillar Point Harbor seafood"],
}
for k in "OPQRST": EAT[(k, 1)] = []

SEASON = {
 "O": {"spring": (2, "Campground opens April 1; redwoods are green and the creek is up."), "june": (3, "Best: warm, the campground's open, the Garden of Eden is swimmable."),
       "summer": (3, "Great, but book early and expect beach traffic on 17."), "fall": (2, "Quiet in September and October; closes October 31.")},
 "P": {"spring": (3, "Green and quiet, wildflowers on the coast."), "june": (3, "All Memorial Park loops open; foggy coast, warm canyon."),
       "summer": (2, "Busy weekends; fog at the beach."), "fall": (3, "Clear coastal days; winter brings the elephant seals (book walks).")},
 "Q": {"spring": (3, "Mild and uncrowded."), "june": (2, "Can be foggy (June gloom)."), "summer": (2, "Warm but very busy; book 6 months ahead."),
       "fall": (3, "Its sweet spot: the warmest beach weather, and monarchs arrive.")},
 "R": {"spring": (3, "Waterfalls at Uvas still flowing, hills green."), "june": (2, "Warm; Uvas falls fading."), "summer": (2, "Above the fog but can be hot; falls dry."),
       "fall": (2, "Quiet; the falls come back once the rain starts.")},
 "S": {"spring": (3, "Green and close to home."), "june": (2, "Warm and fine."), "summer": (2, "Warm, no campfires; fine for a quick night."),
       "fall": (3, "Cool and quiet; a good winter fallback too.")},
 "T": {"spring": (3, "Clearest coast weather, wildflowers."), "june": (1, "Often fogged in."), "summer": (2, "Fog likely; busy."),
       "fall": (3, "Sunniest season on the coast.")},
}

NEW_HIKES = {
 "COWELL": ("Henry Cowell Redwoods and Big Basin", [
   ("Redwood Grove Loop", 0.8, None, E, "Flat loop through old growth past the Fremont Tree; stroller-friendly", None, None),
   ("Garden of Eden swimming hole", 2.0, 300, E, "Via the Ox Trail to a San Lorenzo River pool (summer)", None, None),
   ("Observation Deck from the campground", 2.0, 300, E, "Sandy Pine Trail to a deck with Monterey Bay views", None, None),
   ("Big Basin: Redwood Loop and Sempervirens Falls", None, None, A, "Day trip; reserve day-use parking ahead", None, None),
   ("Roaring Camp steam train", None, None, A, "Narrow-gauge steam train up Bear Mountain from Felton", None, None)]),
 "MEMO": ("Memorial Park, Portola Redwoods and Pescadero", [
   ("Memorial Park creek and nature trails", None, None, A, "Short trails under old growth along Pescadero Creek", None, None),
   ("Portola Redwoods: Sequoia Nature Trail", 0.8, 100, E, "Loop along Peters Creek; seasonal bridges are removed in winter", None, None),
   ("Pescadero State Beach and marsh", None, None, A, "Beach walk and marsh birds across Hwy 1", None, None),
   ("Año Nuevo elephant seal walk", 3.0, None, M, "Docent-led walk over dunes, about 2.5 hours; book ahead Dec 15–Mar 31", None, None)]),
 "BRIGHT": ("New Brighton, Capitola and Santa Cruz", [
   ("New Brighton beach", None, None, A, "Steep trail from the campground to the beach", None, None),
   ("Natural Bridges monarch boardwalk and tidepools", 1.0, None, E, "Boardwalk to the monarch grove (about Oct–Feb), tidepools at low tide", None, None),
   ("Forest of Nisene Marks: Aptos Creek to the Loma Prieta epicenter", 4.5, 400, E, "Mostly gentle fire road and trail through second-growth redwoods", None, None),
   ("West Cliff Drive path", None, None, A, "Paved oceanfront path to Lighthouse Point and the surfers", None, None)]),
 "MADON": ("Mount Madonna and Uvas Canyon", [
   ("Mount Madonna redwood loops", None, None, A, "Short loops from the day-use area past the Miller estate ruins", None, None),
   ("Uvas Canyon Waterfall Loop", 1.5, 460, E, "Several small falls on a short loop; best after winter rain; parking reservation needed", None, None)]),
 "SANB": ("Sanborn County Park and Castle Rock", [
   ("Sanborn redwood trails from camp", None, None, A, "Shaded trails and a creek by the campground", None, None),
   ("Castle Rock Falls overlook", 1.6, 300, E, "Saratoga Gap Trail to a viewing deck over the falls; best in winter and spring", None, None),
   ("Billy Jones Wildcat Railroad", None, None, A, "Small steam train in Oak Meadow Park, Los Gatos", None, None)]),
 "HMB": ("Half Moon Bay coast", [
   ("Half Moon Bay Coastal Trail", None, None, A, "Paved, flat bluff path from the campground", None, None),
   ("Fitzgerald Marine Reserve tidepools", None, None, A, "Tidepools at Moss Beach; go at a minus tide", None, None),
   ("Purisima Creek Redwoods: Redwood Trail", 0.6, None, E, "Short, accessible trail under redwoods off Hwy 35", None, None)]),
}
NEW_EXTRA = {
 "COWELL": [("Fall Creek trails, Felton", 4.0, 700, M, "Creekside redwoods past old lime kilns")],
 "BRIGHT": [("Nisene Marks: Maple Falls", 7.0, 1000, M, "Long creek walk to a seasonal waterfall; crossings in winter")],
 "SANB": [("Castle Rock: Saratoga Gap–Ridge Trail loop", 5.5, 1000, M, "Sandstone outcrops and big valley views")],
}
NEW_STOP_AREA = {"Henry Cowell Redwoods": "COWELL", "Memorial Park / Pescadero": "MEMO", "New Brighton State Beach": "BRIGHT",
                 "Mount Madonna": "MADON", "Sanborn County Park": "SANB", "Half Moon Bay": "HMB"}
DESC = {
 "Redwood Grove Loop": "Henry Cowell's best-known walk: a flat loop through old-growth redwoods, including the Fremont Tree, near the day-use visitor center off Hwy 9.",
 "Garden of Eden swimming hole": "A deep, calm pool on the San Lorenzo River reached by the Ox Trail. Popular on hot days; no lifeguards.",
 "Observation Deck from the campground": "Up the sandy Pine Trail from the Graham Hill campground to a deck in the pines with views over Monterey Bay.",
 "Big Basin: Redwood Loop and Sempervirens Falls": "California's oldest state park is recovering from the 2020 fire. Walk the old-growth Redwood Loop and see Sempervirens Falls from the Sequoia Trail; day-use parking must be reserved.",
 "Roaring Camp steam train": "A narrow-gauge steam train that climbs through the redwoods to Bear Mountain, next to Henry Cowell in Felton.",
 "Memorial Park creek and nature trails": "Short trails from the campground through old-growth redwoods along Pescadero Creek.",
 "Portola Redwoods: Sequoia Nature Trail": "A short loop along Peters Creek in Portola Redwoods State Park. The seasonal creek bridges come out in winter.",
 "Pescadero State Beach and marsh": "A wide beach with tidepools at its south end, and a marsh across Hwy 1 for herons and egrets.",
 "Año Nuevo elephant seal walk": "From mid-December through March, docent naturalists lead walks to one of the largest mainland elephant seal colonies. The walk is about 3 miles over varied terrain and dunes and takes about 2.5 hours.",
 "New Brighton beach": "A steep trail drops from the bluff-top campground to a sheltered beach on Monterey Bay.",
 "Natural Bridges monarch boardwalk and tidepools": "A boardwalk leads into a eucalyptus grove where monarchs cluster in winter; tidepools and the last natural rock arch are at the beach.",
 "Forest of Nisene Marks: Aptos Creek to the Loma Prieta epicenter": "A gentle walk up Aptos Creek through second-growth redwoods to a sign marking the epicenter of the 1989 earthquake.",
 "West Cliff Drive path": "A paved oceanfront path past Lighthouse Point and the Steamer Lane surf break in Santa Cruz.",
 "Mount Madonna redwood loops": "Short loops from the day-use area through redwoods to the ruins of cattle baron Henry Miller's summer estate.",
 "Uvas Canyon Waterfall Loop": "A short loop along Swanson Creek past several small waterfalls; it's at its best after winter rains. Day-use parking reservations are required.",
 "Sanborn redwood trails from camp": "Trails leave the campground through redwoods and along the creek.",
 "Castle Rock Falls overlook": "From the main Castle Rock lot, the Saratoga Gap Trail descends to a viewing deck above Castle Rock Falls.",
 "Billy Jones Wildcat Railroad": "A small steam railroad that loops through Oak Meadow and Vasona parks in Los Gatos, with a carousel.",
 "Half Moon Bay Coastal Trail": "A paved, mostly flat trail along the bluffs that starts at the state beach campground.",
 "Fitzgerald Marine Reserve tidepools": "Some of the Bay Area's best tidepools, at Moss Beach. Check the tide chart and go at a minus tide.",
 "Purisima Creek Redwoods: Redwood Trail": "A short, accessible trail through redwoods at the Hwy 35 entrance of Purisima Creek Redwoods Preserve.",
 "Fall Creek trails, Felton": "Creekside trails in the Fall Creek unit past old lime kilns.",
 "Nisene Marks: Maple Falls": "A long walk up Aptos Creek and Bridge Creek to Maple Falls, with creek crossings in winter.",
 "Castle Rock: Saratoga Gap–Ridge Trail loop": "A loop past sandstone outcrops with big views over the Santa Cruz Mountains.",
}

def install():
    HK.HIKES.update(NEW_HIKES)
    for k, v in NEW_EXTRA.items(): HK.EXTRA.setdefault(k, []).extend(v)
    HK.STOP_AREA.update(NEW_STOP_AREA)
    for n, d in DESC.items(): HD.D.setdefault(n, (d, ""))
    SE.SEASON.update(SEASON)
