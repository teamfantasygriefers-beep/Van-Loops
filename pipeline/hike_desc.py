"""Per-hike write-ups: (what it entails, what hikers say). Paraphrased from park sites, guides and reviews checked Dec 2026."""
D = {}
def add(name, entails, says): D[name] = (entails, says)

# ---------- Humboldt Redwoods ----------
add("Founders Grove Nature Trail",
    "Starts across the Avenue of the Giants from the visitor center at mile 16.5. A firm, flat self-guided loop past the Founders Tree and the 362-ft Dyerville Giant, which fell in 1991 and lies along the path.",
    "The park's most visited grove; people love walking the length of the fallen giant. Stroller- and wheelchair-friendly, so it gets busy midday.")
add("Drury-Chaney Trail",
    "A level lollipop loop at the foggy north end of the park, near Pepperwood. Thick sorrel and fern carpet under tall old growth; little elevation change.",
    "A favorite of reviewers and the volunteers at the visitor center: quieter than Founders Grove, easy for all ages, and described as enchanting.")
add("Rockefeller Loop Trail",
    "Short flat loop off Mattole Road near where Bull Creek meets the Eel River, inside the Rockefeller Forest, the largest remaining old-growth redwood forest.",
    "Reviewers describe an open, fairy-tale forest with some of the tallest trees in the park; often called the best short walk in Humboldt Redwoods.")
add("Bull Creek Flats Trail",
    "Loop on both sides of Bull Creek from Rockefeller Loop to the Big Trees area, passing the Flatiron Tree and the Giant Tree. The full loop needs the seasonal footbridges (summer–fall); otherwise do it as an out-and-back.",
    "Guidebook writers call it the trail that defines Humboldt Redwoods: total immersion in giant trees, fern canyons and side creeks.")
add("Gould Grove Nature Trail",
    "Accessible interpretive loop by the visitor center and Burlington campground, with signs about redwood ecology.",
    "Recommended as one of the best family loops; an easy first walk on arrival day.")
add("Homestead and Bull Creek Trail North Loop",
    "About 3 mi of nearly flat trail along Bull Creek through old growth and the site of an old homestead.",
    "Reviewers rate it very easy and enjoyable, good for beginners or grandparents.")
add("Grasshopper Peak Lookout",
    "Long, steady climb on trail and fire road from the Bull Creek flats to a lookout at about 3,400 ft with views over the whole redwood belt.",
    "Hikers say the climb is a grind but the view and solitude are worth it.")
add("Mountain-bike the Bull Creek fire roads",
    "Dirt fire roads climb out of the Bull Creek drainage; bring your own bikes or rent in Garberville.",
    "")

# ---------- Prairie Creek ----------
add("Fern Canyon Loop",
    "From the Fern Canyon lot at the end of 7-mile gravel Davison Road, walk up a creek between 50-ft walls covered in five-fingered ferns, crossing the creek on planks and logs, then loop back on a forest trail. Day visitors need a reservation from May 15 to Sept 15; Gold Bluffs campers don't.",
    "One of the most-loved short hikes on the coast (filmed in Jurassic Park II). Expect wet feet; reviewers call it short but magical.")
add("Big Tree via Prairie Creek and Cathedral Trees",
    "Loop from the Prairie Creek Visitor Center up the Prairie Creek Trail to Big Tree Wayside, returning on the Cathedral Trees Trail along the edge of Elk Prairie. Gentle grades.",
    "Guidebooks call it a feature-packed little loop: Big Tree plus groups of redwoods in 'cathedral' rings, and often elk in the prairie.")
add("Prairie Creek and Foothill Trail loop",
    "Starts at the visitor center on the Karl Knapp (Prairie Creek) Trail along the creek, returns on the Foothill Trail; mostly level and well signed.",
    "Travel writers pick it as the best quick 'snapshot' of the redwoods if you only have an hour or two.")
add("Brown Creek and South Fork loop",
    "From the South Fork trailhead on the Newton B. Drury Parkway, climb gently up the South Fork Trail, cross on the Rhododendron Trail and descend along Brown Creek past huge trees and many footbridges.",
    "Regularly named one of the park's best shorter walks; Gaia users give it five stars. The park suggests a ~4-mile version for a half day.")
add("Trillium Falls",
    "Loop from Elk Meadow day-use area through mixed redwood forest to a small falls and back, with some steady grades. About 15 min south of Prairie Creek.",
    "Rated highly as a family hike; best in spring when trillium bloom. Elk often graze at the trailhead.")
add("Gold Bluffs Beach loop via Miner's Ridge",
    "Climb Miner's Ridge from the visitor center through old growth, descend to Gold Bluffs Beach, walk the beach and return via the James Irvine Trail or Fern Canyon.",
    "Long but varied; reviewers love going from deep forest to an empty beach in one hike.")
add("James Irvine, Fern Canyon and Miner's Ridge loop",
    "The park's classic long day: out on the James Irvine Trail along Godwood Creek, through Fern Canyon, up the coast and back over Miner's Ridge.",
    "Often called the best extended hike in the park; one of the best-reviewed hikes in Redwood National and State Parks.")

# ---------- McCloud / Mt Shasta ----------
add("McCloud River Three Falls",
    "Paved and dirt riverside trail linking Lower Falls (by Fowlers Campground), Middle Falls (the big one, about 50 ft wide) and Upper Falls, with some stairs and a climb above Middle Falls.",
    "Locals rate Middle McCloud Falls among California's best falls; Lower Falls is the favorite swimming and cliff-jumping hole.")
add("Burney Falls Loop",
    "Paved path down to the base of 129-ft Burney Falls, then a loop up the creek and back on the other side via a footbridge. About 40 min from McCloud.",
    "A bucket-list waterfall: spring-fed, so it runs full all summer. Busy on weekends.")
add("Castle Lake to Heart Lake",
    "From the Castle Lake parking lot, cross the outlet and climb about a mile of rocky trail to small Heart Lake, which frames Mt. Shasta and Black Butte. Optional off-trail scramble to 'Castle Peak' adds views of three volcanoes.",
    "Writers call it the must-do hike if you only do one around Mt. Shasta: short but steep, with a famous reflection of the mountain.")
add("Mt. Shasta Horse Camp",
    "From Bunny Flat (6,900 ft), climb through red fir to the stone Sierra Club hut at Horse Camp, with a spring for water and views up Avalanche Gulch.",
    "Called one of the easier high-elevation hikes on Shasta; you'll meet summit climbers on their way up.")
add("Panther Meadows",
    "Short loop through a sacred alpine meadow near the end of Everitt Memorial Highway (about 7,500 ft). Stay on the path; the meadow is fragile.",
    "Visitors describe wildflowers, springs and a quiet, spiritual feel.")
add("Black Butte",
    "A relentless rocky trail spiraling up a steep volcanic plug next to I-5 to an old lookout site. Little shade; start early.",
    "Hikers love the head-on view of Shasta but warn about heat, loose rock and ankle-turning talus.")
add("Castle Dome (Castle Crags)",
    "From Castle Crags State Park, climb about 2,000 ft through forest to granite spires; the last part to the dome base is rocky.",
    "Considered one of the best hikes in the region; the crags look like the Sierra dropped into the Klamath Mountains.")
add("Mount Eddy",
    "Climb past the Deadfall Lakes to the highest peak in the Trinity Divide (9,025 ft) for a full view of Shasta.",
    "Reviewers say the lakes are worth it alone and the summit view is spectacular.")
add("Climb Mt. Shasta via Avalanche Gulch", "Two-day guided climb from Bunny Flat with a night at Helen Lake; needs a summit pass and mountaineering gear.", "")

# ---------- Butte Lake ----------
add("Cinder Cone",
    "From the Butte Lake trailhead, walk 1.2 mi on loose cinder sand along the Fantastic Lava Beds to the base, then climb a steep, sliding cinder path 700 ft to the rim. A trail loops the rim and another drops into the crater.",
    "Reviewers call it a short but tough, very rewarding hike: 360° views of Lassen Peak, the colorful Painted Dunes and the lakes. The climb feels like walking up a sand dune.")
add("Bathtub Lake",
    "The park lists it as a 2-mile loop from the Butte Lake trailhead, good for kids, over a small hill to two warm little lakes.",
    "Popular swimming spot; reviewers like it as an easy add-on after Cinder Cone.")
add("Butte Lake shore to the lava flow",
    "Follow the east shore of Butte Lake where the black Fantastic Lava Beds meet the blue water.",
    "")
add("Subway Cave (Old Station)",
    "Self-guided walk through a lava tube about a third of a mile long; the cave is pitch dark and about 46°F.",
    "Kids love it; bring a strong flashlight for everyone.")
add("Prospect Peak",
    "Strenuous climb from Butte Lake (about 3.3 mi each way, 2,300 ft) to the small summit crater of an extinct shield volcano.",
    "Rated highly by those who do it, for the view down on Cinder Cone and across to Lassen and Shasta.")
add("Cinder Cone and Snag Lake loop",
    "Past Cinder Cone and the Painted Dunes to remote Snag Lake, returning around the lava flow; long and sandy in places.",
    "A favorite long day for solitude and volcanic scenery.")

# ---------- Hope Valley / Carson Pass ----------
add("Winnemucca Lake",
    "From the Carson Pass information station, follow the PCT south past Frog Lake, then branch right through big wildflower meadows below Elephant's Back to a deep lake under the dark cliffs of Round Top. There is a parking fee.",
    "One of South Tahoe's quintessential hikes and its best July wildflower walk (lupine, mule's ears, paintbrush). Reviewers call it ideal for people new to the high country.")
add("Frog Lake",
    "The first mile of the Winnemucca trail from Carson Pass, to a small lake on a saddle.",
    "Recommended for small children; the south end has a big view down on Hope Valley and Red Lake.")
add("Lake Margaret",
    "From the Caples Lake area on Hwy 88, a rolling trail over granite slabs, past ponds and a creek crossing, to a granite-ringed lake.",
    "Reviewers give it five stars and call it quieter than Carson Pass.")
add("Round Top Lake loop from Woods Lake",
    "From Woods Lake campground, climb past old mine ruins and waterfalls to Round Top Lake, then descend past Winnemucca Lake back to Woods Lake.",
    "Hikers love the creek runoff, wildflowers and waterfalls in early summer.")
add("Grover Hot Springs waterfall",
    "From Grover Hot Springs State Park near Markleeville, an easy trail along Hot Springs Creek to a small falls.",
    "Pair it with a soak in the park's hot-spring pool.")
add("Round Top", "Continue above Round Top Lake up the gully between the Sisters and Round Top, then scramble to the summit block (10,381 ft).",
    "Reviewers say the views are spectacular but warn the route is confusing; choose the safe line up.")
add("Thunder Mountain", "Ridge trail from Hwy 88 above Kirkwood with volcanic formations and views to Caples Lake.", "Considered one of the area's top-rated harder hikes.")
add("Fly-fish the West Carson River", "Meadow stretches of the river through Hope Valley.", "")

# ---------- Tuolumne Meadows ----------
add("Cathedral Lakes",
    "From the Cathedral Lakes trailhead west of the visitor center, a steady 1,000-ft climb through lodgepole forest, with a 0.7-mi spur to Lower Cathedral Lake and the main trail on to Upper Cathedral Lake below Cathedral Peak.",
    "The park calls it the area's most popular trail and writers call it possibly the best hike in Tuolumne; wildflowers peak late June to late August.")
add("Soda Springs and Parsons Lodge",
    "Flat stroll across Tuolumne Meadows from the Lembert Dome lot to carbonated Soda Springs and the 1915 stone Parsons Memorial Lodge (exhibits, limited hours).",
    "An easy favorite with big meadow and dome views; good for an evening walk.")
add("Lembert Dome",
    "From the Dog Lake lot the trail climbs steeply for 0.75 mi to a junction; go left and up granite slabs to the top of the dome above the meadow. Stay off domes in thunderstorms.",
    "Reviewers say it feels like a big mountain for little effort, with one of the best views of the meadows and Cathedral Range.")
add("Dog Lake",
    "Same steep start as Lembert Dome, then straight on through forest to a shallow lake that warms up in summer. The NPS suggests a 4-mile combo with Lembert Dome.",
    "A popular family swim; listed on local top-10 lists combined with Lembert Dome.")
add("Lyell Canyon to Twin Bridges",
    "From near Tuolumne Meadows Lodge, follow the John Muir Trail along the Lyell Fork of the Tuolumne River to a pair of footbridges. Nearly flat.",
    "Loved for river swimming holes and an easy, scenic stretch of the JMT.")
add("Gaylor Lakes",
    "From Tioga Pass entrance (about 10,000 ft), a short but steep 500-ft climb to a ridge, then a 200-ft drop to Middle Gaylor Lake; optional ramble to Upper Gaylor Lake and an old mine.",
    "Called one of Yosemite's most underrated hikes; the thin air makes it feel harder than the miles suggest.")
add("Elizabeth Lake",
    "From the group camping area of Tuolumne Meadows Campground, climb steadily through forest to a lake under the spire of Unicorn Peak.",
    "Busy but described as magnificent, with the lake 'glistening like ice'; very photogenic.")
add("Mount Dana", "Off-trail route from Tioga Pass up a steep use trail to the 13,057-ft summit; altitude is the main challenge.", "Hikers call the summit view over Mono Lake unforgettable.")
add("Clouds Rest", "From the Sunrise trailhead at Tenaya Lake, a long climb to a narrow granite ridge looking straight across at Half Dome.", "Often called the best view in Yosemite without a permit.")
add("Young Lakes", "From the Lembert Dome area past Dog Lake to three lakes under Ragged Peak; long but moderate.", "Reviewers say push on to the upper lake for the best scenery.")
add("Guided climb of Cathedral Peak", "Technical rock climb (5.6) with a guide from Yosemite Mountaineering School.", "")

# ---------- June Lake / Lundy / Mammoth ----------
add("Lundy Canyon to the beaver ponds and falls",
    "From the end of the dirt road above Lundy Lake, the trail passes huge beaver ponds and an aspen grove, then climbs past several waterfalls (Lundy Canyon Falls) toward the headwall. Turn around at any falls.",
    "Hikers describe beaver ponds that look like lakes, waterfalls everywhere, wildflowers in summer and blazing aspens in fall, with few people.")
add("Parker Lake",
    "From a trailhead on a graded dirt road at the north end of the June Lake Loop, a mellow climb along Parker Creek through sage and aspens to a lake under the Sierra crest.",
    "The county calls it a 2–3 hour hike ending at a glorious alpine lake, with lighter traffic than trails nearer town.")
add("Rainbow Falls via Devils Postpile",
    "Ride the Reds Meadow shuttle (summer) to Devils Postpile, see the 60-ft basalt columns (climb to the top for the honeycomb view), then continue about 2 mi through a burned forest to 101-ft Rainbow Falls.",
    "Mind-boggling geology plus a waterfall that throws rainbows on sunny afternoons; little shade.")
add("Convict Lake Loop",
    "Flat trail around Convict Lake beneath the striped face of Laurel Mountain, partly on boardwalk.",
    "Writers call it one of the prettiest family-friendly hikes in the Sierra.")
add("McLeod Lake",
    "Short climb from the Horseshoe Lake parking area in the Mammoth Lakes Basin to a quiet lake below Mammoth Crest.",
    "")
add("Mono Lake South Tufa",
    "Flat path and boardwalk among limestone tufa towers on the south shore of Mono Lake; a ranger-led walk runs in summer.",
    "Otherworldly at sunrise and sunset.")
add("Gem and Agnew Lakes", "From Silver Lake, steep switchbacks beside an old tram line to Agnew Lake, then on to Gem Lake.", "")
add("Lundy Canyon to Lake Canyon and Saddlebag Lake", "Up the Lundy headwall into the Twenty Lakes Basin and out to Saddlebag Lake; a one-way hike with a car shuttle.", "Hikers say few hikes match it for variety: ponds, falls, cliffs and a granite lake basin.")
add("Mammoth Crest", "From Lake George, climb to the crest above the Mammoth Lakes Basin for views of the Ritter Range.", "")
add("Mammoth Mountain bike park or gondola", "Lift-served downhill mountain biking; the gondola takes non-riders to the summit too.", "")

# ---------- South Lake Tahoe ----------
add("Eagle Lake",
    "From the paid Eagle Falls lot on Hwy 89 above Emerald Bay, stone steps lead 0.2 mi to a bridge over Eagle Falls, then the trail climbs about 400 ft on rocky steps into Desolation Wilderness to Eagle Lake. A free self-issue wilderness permit is required.",
    "One of the most popular hikes at Tahoe: short but rewarding, with Emerald Bay views. Parking fills very early.")
add("Angora Lakes",
    "From the end of Angora Ridge Road, a wide dirt road climbs gently about 0.6 mi to two lakes in a granite bowl; the upper lake has a rustic resort with lemonade, boat rentals and a beach. Parking fee.",
    "Travel writers call it the best summer hike: easy, with swimming, wildflowers into July and cliff jumping for the bold.")
add("Cascade Falls",
    "From Bayview trailhead, a mostly level trail across granite to a waterfall above Cascade Lake, with Lake Tahoe behind.",
    "Recommended as the quieter, easier alternative to Eagle Lake.")
add("Vikingsholm and Emerald Bay",
    "A 1-mile paved path drops 400–500 ft from the Emerald Bay overlook to the 1929 Scandinavian-style mansion and beach; walk back up the same way.",
    "A must-do for the view and the castle; the climb back up is the hard part.")
add("Rainbow Trail and Stream Profile Chamber",
    "Flat loop at the Taylor Creek Visitor Center through meadow and marsh to an underground room with windows into the creek.",
    "Kids love seeing trout (and red kokanee salmon in fall) through the glass.")
add("Glen Alpine Falls to Grass Lake",
    "From the Glen Alpine trailhead at the south end of Fallen Leaf Lake, pass roaring Glen Alpine Falls early, then continue up the old road and trail to Grass Lake.",
    "The falls are best right after snowmelt; the trail continues to Lake Aloha for big days.")
add("Mount Tallac", "Long, steep climb from near Fallen Leaf Lake past Floating Island and Cathedral Lakes to the summit.", "Often called the best view in the Tahoe basin.")
add("Lake Aloha via the Echo Lake water taxi", "Take the water taxi across Echo Lakes, then hike into the granite Lake Aloha basin in Desolation Wilderness.", "")
add("Kayak Emerald Bay to Fannette Island", "Paddle into Emerald Bay to Tahoe's only island and its stone teahouse ruin.", "")

# ---------- Lone Pine ----------
add("Mobius Arch Loop",
    "Off Movie Road in the Alabama Hills, a marked 0.6-mi loop through boulders to Mobius Arch, which frames Mt. Whitney or Lone Pine Peak. No facilities; very hot at midday.",
    "Photographers come from all over for the arch; reviewers say bring water and go early or late.")
add("Lone Pine Lake", "From Whitney Portal, the first 2.8 mi of the Mt. Whitney Trail, climbing switchbacks to a lake; no permit needed this far.", "")
add("Whitney Portal falls", "Short walk from the Whitney Portal store to a pond and the cascades of Lone Pine Creek.", "")
add("Backcountry Arch Loop", "Short loop on old roads and trails among the boulders near Mobius Arch, passing smaller arches.", "")
add("Whitney Arch", "Unsigned trail from a fork in the dirt roads to a small arch framing the Sierra; fewer people than Mobius.", "")
add("Meysan Lake", "Steep climb from Whitney Portal campground to a cirque lake under the Whitney crest.", "")
add("Mt. Whitney day hike", "The full 22-mile climb to the highest peak in the lower 48; permit from the spring lottery.", "")

# ---------- Sequoia (Lodgepole / Giant Forest) ----------
add("Congress Trail and General Sherman",
    "Start at the General Sherman Tree, then follow a paved loop through Giant Forest past the House and Senate groups of sequoias.",
    "Guidebooks call it arguably the most beautiful hike in the parks; very busy at the Sherman tree, quieter on the loop.")
add("Big Trees Trail", "Flat accessible loop around Round Meadow near the Giant Forest Museum, with signs about sequoia ecology.", "Perfect first walk among giant sequoias.")
add("Tokopah Falls",
    "Starts just past the Marble Fork bridge in Lodgepole Campground and follows the river up a granite canyon to 1,200-ft Tokopah Falls. Gentle grade; watch for marmots near the end.",
    "Most impressive in early summer; a great hike right from camp.")
add("Moro Rock",
    "More than 350 steps carved into a granite dome, with railings, to a summit view over the Great Western Divide and the foothills.",
    "Many call it one of the most exciting short hikes in any national park; best at sunset. Exposed, so mind a wiggly toddler.")
add("Crescent Meadow and Tharp's Log", "From the Crescent Meadow lot, loop around the meadow John Muir called the 'gem of the Sierra' to Tharp's Log, a cabin built inside a fallen sequoia.", "")
add("Little Baldy", "From a trailhead on the Generals Highway north of Lodgepole, climb through forest to a granite dome with a 360° view.", "Recommended as the quieter alternative to Moro Rock.")
add("Lakes Trail to Pear Lake", "From Wolverton, climb past Heather and Emerald lakes to Pear Lake; the Watchtower section has a sheer drop.", "")
add("Alta Peak", "Long, steady climb from Wolverton to a summit with one of the Sierra's great views.", "")
add("Crystal Cave tour", "Guided tour of a marble cave; buy tickets in advance.", "")

# ---------- Cedar Grove ----------
add("Zumwalt Meadow Loop",
    "A mostly level loop around a grassy meadow, partly on boardwalk, beside the South Fork of the Kings River below Grand Sentinel and North Dome.",
    "One of the most popular day hikes in Cedar Grove; quiet early in the morning.")
add("Mist Falls",
    "From Roads End, follow the Paradise Valley trail 2 mi along the river (sunny, sandy), then climb through forest and granite to a broad, misty falls.",
    "Called one of Kings Canyon's most spectacular cascades; best in June when the water is high. Start early to beat the heat.")
add("Roaring River Falls", "Shady five-minute paved walk to a falls rushing through a narrow granite chute.", "")
add("General Grant Tree Trail", "Paved loop in Grant Grove to the General Grant Tree and the Fallen Monarch you can walk through.", "")
add("Don Cecil Trail to Sheep Creek Cascade", "From near the Cedar Grove visitor center, climb the cooler north-facing slope to a shady glen and cascade on Sheep Creek.", "Moderately strenuous but shady, with views of the Monarch Divide.")
add("Paradise Valley", "Continue past Mist Falls into a quiet, forested valley along the South Fork of the Kings.", "")
add("Lookout Peak via Don Cecil Trail", "The historic Don Cecil Trail climbs about 4,000 ft to a summit looking straight down Kings Canyon.", "")

# ---------- Jedediah Smith ----------
add("Stout Grove",
    "Off Howland Hill Road (or by a summer footbridge from the campground across the Smith River), a flat half-mile loop through a 44-acre grove of 300-ft redwoods beside the river, including the Stout Tree. $8 day-use parking unless you're camping.",
    "Often called the heart of the park and some reviewers' favorite hike in all the redwood parks: short, easy and astonishing.")
add("Boy Scout Tree Trail",
    "From Howland Hill Road, a narrow trail with some steep grades and switchbacks into deep old growth; a short uphill side path leads to the Boy Scout Tree (two redwoods fused together), and the main trail ends at small Fern Falls.",
    "Fodor's calls it the most challenging and most rewarding Howland Hill hike; reviewers mention mud and fallen trees after storms.")
add("Grove of Titans boardwalk",
    "From Howland Hill Road, follow the Mill Creek Trail to a 1,300–1,500-ft elevated boardwalk among some of the largest coast redwoods; the boardwalk has steps (not ADA). Parking is limited, so arrive early.",
    "A newer favorite since the boardwalk opened; reviewers say the trees are jaw-dropping.")
add("Simpson-Reed Grove", "Flat loop right off Hwy 199 near Hiouchi through big redwoods and ferns.", "Called a hidden gem; good for a quick stop.")
add("Leiffer and Ellsworth Loops", "Two quiet linked loops off Walker Road near Hiouchi, with some ups and downs.", "")
add("Little Bald Hills Trail", "Climbs out of the redwoods onto open ridges with unusual serpentine plants and views.", "")
add("Kayak or swim the Smith River", "Clear green water by the campground; rentals and guided trips from Hiouchi.", "")

# ---------- Newport / central Oregon coast ----------
add("Drift Creek Falls",
    "From a trailhead on a forest road east of Lincoln City, a wide, well-maintained trail descends through coastal forest to a 240-ft suspension bridge hanging 100 ft above Drift Creek, facing a 66–75-ft falls; a short spur goes to the base. The climb is on the way back.",
    "Locals' favorite photo hike on the coast: family-friendly, with Oregon's longest pedestrian suspension bridge. Some find the swaying bridge unnerving.")
add("Yaquina Head lighthouse and Cobble Beach",
    "Short paths at Yaquina Head Outstanding Natural Area to Oregon's tallest lighthouse and down stairs to a cobble beach with tidepools.",
    "Seabirds, seals and great tidepools at low tide.")
add("Cape Perpetua: Giant Spruce", "From the Cape Perpetua visitor center, a creekside trail to a Sitka spruce over 550 years old.", "")
add("Heceta Head Lighthouse", "From Carl G. Washburne State Park or the Heceta Head day-use area, a short climb to the lighthouse and keeper's house.", "The final climb is steep, but the views are spectacular.")
add("Captain Cook Trail (Thor's Well)", "Short, partly accessible path from the Cape Perpetua visitor center to Cook's Chasm, Thor's Well and Spouting Horn.", "Stay back from the edges; best around high tide.")
add("Surf lesson at Otter Rock", "Gentle beach break below Devil's Punchbowl State Natural Area; local surf schools rent wetsuits.", "")
add("Whale-watching boat from Depoe Bay", "One- to two-hour boat trips from the world's smallest harbor.", "")

# ---------- Kalaloch / Hoh / Quinault ----------
add("Hall of Mosses",
    "From the Hoh Rain Forest Visitor Center, a lollipop loop over Taft Creek and up a short steep rise into groves of bigleaf maples draped in club moss.",
    "The park calls it the definitive rain forest experience; WTA hikers rate it about 4.4/5. Combine with the Spruce Nature Trail for a 2-mile loop.")
add("Ruby Beach", "A short path drops to a beach of sea stacks, driftwood and tidepools, just north of Kalaloch.", "Voted one of Washington's best places to watch storms; beautiful even in rain.")
add("Spruce Nature Trail", "Flat loop from the Hoh visitor center through Sitka spruce and along the Hoh River.", "")
add("Second Beach (La Push)", "A 10–15 minute forest walk, then a log scramble down to a wide beach with sea stacks and arches.", "A classic Olympic coast beach; great at sunset.")
add("Hoh River Trail to Mineral Creek Falls", "Nearly flat trail up the Hoh valley through old growth to a small falls; elk are common.", "")
add("Quinault Rain Forest Loop", "Four-mile loop of interconnected trails near Lake Quinault Lodge through old-growth and rain forest.", "A terrific, quieter alternative to the Hoh.")
add("Hoh River Trail to Five Mile Island", "Continue up the flat river trail to a gravel bar with mountain views.", "")
add("Third Beach to Strawberry Point", "Forest trail to Third Beach, then south along wilderness coast with a rope ladder over the headland.", "")
add("Overnight on the wilderness coast", "Backpack between beaches; permit and bear canister required.", "")

# ---------- Lake Crescent ----------
add("Marymere Falls",
    "From the Storm King Ranger Station on Lake Crescent, an old-growth trail (first half-mile accessible) crosses Barnes Creek, then climbs stairs to viewpoints of a 90-ft horsetail falls.",
    "AllTrails' best-reviewed hike in Olympic (4.7 from about 13,700 reviews); easy and family-friendly.")
add("Sol Duc Falls", "From the end of Sol Duc Road, a mostly flat old-growth trail to a bridge over a canyon where the river splits into three or four falls.", "One of the peninsula's most popular spots; pair with a soak at Sol Duc Hot Springs.")
add("Hurricane Hill", "From the end of the road past Hurricane Ridge, a paved but steep trail to a summit with views of the Olympics and the Strait of Juan de Fuca. The road closed Mon–Thu for a few weeks after Memorial Day in 2026.", "You can't visit the Olympics without a Hurricane Ridge hike, say local guides.")
add("Spruce Railroad Trail to Devil's Punchbowl",
    "From the East Beach Road trailhead, a flat old railroad grade along Lake Crescent to a bridge over the Devil's Punchbowl, a deep turquoise swimming cove, and a restored tunnel.",
    "Rated 4.7 on AllTrails from about 8,000 reviews; families love the tunnel and watching people jump into the punchbowl.")
add("Ancient Groves Nature Trail", "Short loop 9 miles up Sol Duc Road through old growth.", "")
add("Madison Falls", "Paved, accessible path in the Elwha Valley to a 60-ft falls.", "")
add("Mount Storm King", "From the Marymere trailhead, a relentlessly steep trail climbing about 2,000 ft, finishing with fixed ropes.", "Hikers call the lake view incredible and the climb brutal.")
add("Pyramid Peak", "Climbs from the north shore of Lake Crescent to a WWII aircraft spotter hut.", "")
add("Kayak Lake Crescent", "Rent kayaks or paddleboards at Log Cabin Resort or Lake Crescent Lodge.", "")

# ---------- Mount Rainier: Paradise ----------
add("Skyline Trail Loop",
    "The Paradise classic: climb about 2 mi through wildflower meadows to Panorama Point (toilet), take the High Skyline section above a lingering snowfield, then descend past Golden Gate and Myrtle Falls.",
    "Rated 4.9 on AllTrails from over 11,000 reviews and called the park's best overall hike. Prime season is mid-July to early October.")
add("Skyline Trail to Panorama Point",
    "Out and back on the Skyline (or Golden Gate) Trail to a viewpoint at about 6,800 ft looking at Rainier's glaciers, and south to St. Helens, Adams and Hood.",
    "Rated 4.8 on AllTrails from about 8,200 reviews; many hikers turn around here instead of doing the full loop.")
add("Alta Vista Trail", "From the Paradise visitor center, a steep paved-then-dirt path up a knoll in the meadows with a front-row view of the mountain.", "")
add("Myrtle Falls",
    "From the upper Paradise lot, a paved section of the Skyline Trail to a viewpoint of Myrtle Falls with Rainier behind; a short steep spur goes down to the falls. Stroller-friendly.",
    "Called the best easy hike in the park; one travel writer calls Myrtle Falls the most spectacular waterfall she's seen, thanks to the mountain behind it.")
add("Comet Falls", "From a trailhead between Longmire and Paradise, climb steadily beside Van Trump Creek past Christine Falls to 320-ft Comet Falls.", "Often called the most impressive waterfall in the park; steep, with a bonus falls on the way.")
add("Pinnacle Peak saddle", "From Reflection Lakes, a steep rocky climb to a saddle in the Tatoosh Range directly facing Rainier.", "")
add("Bench and Snow Lakes", "Rolling trail off Stevens Canyon Road over low ridges to Bench Lake (0.75 mi) and Snow Lake (another 0.5 mi). Beargrass and flowers in summer; lakes may not thaw until late July.", "Less crowded than Paradise trails, with a Rainier reflection at Bench Lake.")
add("Nisqually Vista", "Easy loop from the lower Paradise lot to a view of the Nisqually Glacier.", "")
add("Carter and Madcap Falls", "From near Cougar Rock Campground, cross the Nisqually River and follow an old flume up to two falls.", "")
add("Trail of the Shadows", "Flat loop at Longmire past mineral springs and a homestead cabin.", "")
add("Van Trump Park", "Past Comet Falls into high wildflower meadows right under the mountain.", "")
add("Camp Muir", "Snowfield climb from Paradise to the climbers' camp at 10,000 ft; route-finding skills needed in clouds.", "")
add("Guided Rainier summit", "Multi-day guided climb from Paradise.", "")

# ---------- Mount Rainier: Ohanapecosh & Sunrise ----------
add("Naches Peak Loop",
    "From Tipsoo Lake at Chinook Pass, loop around Naches Peak (half on the Pacific Crest Trail) past ponds, with a view down to Dewey Lake. Hike it clockwise for the best views of Rainier.",
    "Wildflowers are its number-one draw; WTA suggests saving it for August or September. Busy on weekends.")
add("Mount Fremont Lookout", "From Sunrise, climb Sourdough Ridge, pass Frozen Lake and follow a rocky ridge to a 1930s fire lookout facing Rainier.", "Picked as the park's best moderate hike; mountain goats are often seen.")
add("Silver Falls via the Eastside Trail", "From the Grove of the Patriarchs parking lot, follow the Eastside Trail through old growth along the Ohanapecosh River to a bridge over turquoise Silver Falls. In 2026 the usual loop from the campground was closed for construction, and so was the Grove of the Patriarchs (its bridge washed out in 2021).", "Reviewers say it quietly exceeds expectations, with old growth all the way.")
add("Shadow Lake from Sunrise", "Easy meadow walk from Sunrise to Shadow Lake with big Emmons Glacier views.", "")
add("Tipsoo Lake Loop", "Short lakeside loop at Chinook Pass with Rainier reflected in the water.", "")
add("Third Burroughs Mountain", "From Sunrise across alpine tundra to the third Burroughs summit, facing the Emmons Glacier.", "")
add("Summerland", "Forest climb from the White River road to meadows under Little Tahoma.", "")

# ---------- Silver Falls ----------
add("Trail of Ten Falls",
    "Loop from the South Falls lodge down the Canyon Trail past ten waterfalls (South, Lower South, Lower North, Double, Drake, Middle North, Twin, North, Upper North and Winter), walking behind four, then back along the Rim Trail. Day-use fee.",
    "Widely called Oregon's best waterfall hike and 'the crown jewel' of the state parks. Busy, so start early.")
add("South Falls and Lower South Falls loop", "Down the paved path behind 177-ft South Falls, on to Lower South Falls (also walk-behind, with stairs), and back up the Maple Ridge Trail.", "The best short sampler: two walk-behind falls in about 1.6 miles.")
add("North Falls", "From the North Falls trailhead, down stairs to a huge grotto behind 136-ft North Falls.", "")
add("Mountain-bike the park's backcountry trails", "Singletrack and old roads away from the falls; the falls trails don't allow bikes.", "")

# ---------- Crater Lake ----------
add("Garfield Peak",
    "From the east end of Rim Village, behind Crater Lake Lodge, a steady 1,000-ft climb with almost continuous lake views to a summit overlooking the Phantom Ship. Little shade.",
    "Picked as the best overall hike in the park by several guides.")
add("Watchman Peak", "From a pullout on West Rim Drive, a short climb to a fire lookout directly above Wizard Island.", "Nearly as much scenery as Garfield in half the distance; a sunset favorite.")
add("Plaikni Falls", "From Pinnacles Road off East Rim Drive, a mostly flat, accessible trail through forest to a snowmelt falls in a wildflower meadow. Check East Rim closures.", "")
add("Mount Scott", "From East Rim Drive, switchbacks up the park's highest peak (8,929 ft); the only view of the entire lake from inside the park.", "")
add("Discovery Point", "From the west end of Rim Village, a rim trail through wind-shaped old growth to where prospectors first saw the lake in 1853.", "Rated the best easy rim hike.")
add("Castle Crest Wildflower Trail", "Short loop near park headquarters through a spring-fed meadow, best in July and August.", "")
add("Annie Creek Loop", "Loop from Mazama Campground into a canyon with volcanic spires.", "")
add("Union Peak", "Long, mostly gentle trail on the PCT, then a steep scramble to a volcanic plug south of the lake.", "")
add("Ride Rim Drive on a car-free day", "Some years the park closes East Rim Drive to cars on set weekends; check before you go.", "")

# ---------- Lassen: Manzanita Lake ----------
add("Manzanita Lake Loop",
    "Flat loop around Manzanita Lake from the camper store or Loomis Museum, with Lassen Peak and Chaos Crags reflected in the water (best in the morning).",
    "A popular easy loop and the classic Lassen photo; wheelchair-accessible paths in places.")
add("Bumpass Hell",
    "From the Bumpass Hell lot on the park highway, a gently rolling trail with a short descent to boardwalks over boiling mud pots, fumaroles and steaming pools, the park's largest hydrothermal area. Often snowbound until mid-July.",
    "Guides call it the best sampler of Lassen's volcanic features; stay on the boardwalks.")
add("Kings Creek Falls",
    "From the Kings Creek trailhead, cross meadows, then descend past the cascades (a steep stone-stair section, or the gentler horse trail) to a 30-ft falls. The climb is on the way back.",
    "One of the park's most popular hikes; take the horse trail with a carrier.")
add("Lassen Peak", "Switchbacks 2,000 ft up the volcano to the 10,457-ft summit crater; usually snow-free from mid-July.", "Rated 4.8 on AllTrails from over 5,600 reviews: tough, with huge views.")
add("Chaos Crags Lake", "From the Manzanita Lake campground road, climb along Manzanita Creek through forest to a lake below the crumbling Chaos Crags (it can be dry in late summer).", "")
add("Cliff Lake via Terrace and Shadow Lakes", "From a pullout on the park highway, descend past Terrace and big Shadow Lake to Cliff Lake under Reading Peak; the climb is on the way back.", "Called a relatively short walk past a series of beautiful alpine lakes.")
add("Brokeoff Mountain", "Steady climb from the southwest entrance to a summit facing Lassen Peak.", "")
add("Kayak Manzanita Lake", "Rentals at the Manzanita Lake camper store; no motors allowed.", "")

# ---------- Bend ----------
add("Tumalo Falls and Double Falls",
    "From the end of Skyliner Road (last miles gravel; forest pass needed), a viewpoint of 97-ft Tumalo Falls is steps from the car; the trail continues up Tumalo Creek past Double Falls and more cascades.",
    "One of the most popular hikes near Bend; go early on weekends.")
add("Smith Rock: River Trail", "From the main lot, descend into the canyon and follow the Crooked River below towering rhyolite cliffs and climbers.", "Families love the climbers, geese and cliffs; the walk back up from the river is short and steep.")
add("Lava River Cave", "A mile-long lava tube under the Newberry Volcanic Monument; it stays about 42°F. Seasonal, by timed reservation; bring lights and warm layers.", "")
add("Sparks Lake: Ray Atkeson Loop", "Partly paved loop through lava and forest along Sparks Lake with views of South Sister and Broken Top. Northwest Forest Pass needed.", "Ray Atkeson made this view famous; one of the most photographed lakes in Oregon.")
add("Deschutes River Trail: Benham and Dillon Falls", "From the Benham Falls day-use area, a short walk to Benham Falls, a churning set of rapids in a lava gorge; continue on the river trail to Dillon Falls and Lava Island Falls.", "A favorite family walk; kids love watching the whitewater.")
add("Lava Lands: Trail of the Molten Land", "Paved loop from the Lava Lands Visitor Center through a young lava flow below Lava Butte.", "")
add("Smith Rock: Misery Ridge Loop", "Steep stairs climb to the top of the rock formations, then descend past Monkey Face to the river.", "One of the most popular hikes in Oregon; hot and exposed in summer.")
add("South Sister", "Long non-technical climb to Oregon's third-highest summit.", "")
add("Float the Deschutes through town", "Rent tubes at Riverbend Park and float to Drake Park; a shuttle brings you back.", "")
add("Ride Phil's Trail network", "Bend's famous mountain bike singletrack just west of town.", "")

# ---------- Hood River / Gorge ----------
add("Multnomah Falls to Benson Bridge",
    "A short paved climb from the lodge to the bridge across Oregon's tallest falls (620 ft). From late May to early September 2026, parking in the I-84 lot needed a timed permit; the Historic Highway lots had a $10 fee.",
    "Over two million visitors a year; go early or late.")
add("Multnomah Falls to the top", "Paved switchbacks from Benson Bridge to a viewing platform at the lip of the falls.", "")
add("Latourell Falls Loop", "A short loop on the Historic Columbia River Highway past lower and upper Latourell Falls.", "Two beautiful falls on one short loop.")
add("Tamanawas Falls", "From Hwy 35 on Mt. Hood's east side, cross the East Fork of the Hood River and follow Cold Spring Creek to a 100-ft curtain falls. Forest pass needed.", "A favorite cool-off hike on hot days.")
add("Trillium Lake Loop", "Flat loop around Trillium Lake south of Government Camp, with boardwalks and the classic Mt. Hood reflection. Day-use fee.", "Reviewers call it the best view of Mt. Hood; arrive early to park.")
add("Lost Lake Loop", "Flat loop around Lost Lake below Mt. Hood. Drive in via Hood River; the Lolo Pass road is badly potholed.", "An easy, relatively flat path perfect for families.")
add("Wahkeena and Multnomah Falls Loop", "Loop climbing Wahkeena Creek past several falls, crossing to Multnomah Creek and descending past Multnomah Falls.", "Visits six waterfalls in beautiful canyons.")
add("Dog Mountain", "Very steep climb on the Washington side to wildflower meadows; weekend permits in spring.", "")
add("Windsurf or kiteboard lesson in Hood River", "The Gorge's steady summer wind; lessons at the Event Site.", "")

# ---------- North Cascades ----------
add("Thunder Knob",
    "Starts in the north loop of Colonial Creek Campground: cross a series of footbridges, then a well-built trail switchbacks gently to a knob with benches above turquoise Diablo Lake, facing Colonial, Pyramid and Jack mountains.",
    "Some hikers call it one of their favorite Washington hikes; others find the climb unremarkable but the top great.")
add("Lake Ann (first part of Maple Pass)", "From the Rainy Pass picnic area, climb 1.2 mi on the Maple Pass trail, then take a 0.6-mi spur down to a lake in a cirque. Northwest Forest Pass needed.", "")
add("Blue Lake", "From Hwy 20 near Washington Pass, a forest climb to a lake beneath the spires of Liberty Bell; snow can linger into July.", "A fairly short, family-friendly favorite; parking overflows on fall weekends.")
add("Diablo Lake Trail", "From Diablo Dam area, a trail along the north side of Diablo Lake to views of Ross Dam.", "")
add("Rainy Lake", "Paved, accessible path from the Rainy Pass picnic area to a cirque lake with a waterfall.", "One of the park's most popular family hikes.")
add("Trail of the Cedars and Ladder Creek Falls", "In Newhalem, a short loop over a suspension bridge through old cedars, plus a path to Ladder Creek Falls with its lit garden.", "")
add("Maple Pass Loop", "From Rainy Pass, climb past Lake Ann to Heather Pass and Maple Pass through meadows and larches, then descend steeply.", "Often called the best loop hike in Washington; very busy in larch season.")
add("Cascade Pass", "Switchbacks from the end of Cascade River Road to a pass among glaciers.", "")
add("Sourdough Mountain", "One of the steepest trails in the park, to a lookout over Diablo Lake.", "")
add("Paddle Diablo Lake", "Bring a kayak or join a Diablo Lake boat tour.", "")

# ---------- Mount St. Helens ----------
add("Hummocks Trail", "Loop through hill-sized chunks of the mountain left by the 1980 landslide, with views of the crater and Toutle River. Hwy 504 was closed past the Coldwater Science and Learning Center (mile 45) after a 2023 landslide; check that this trailhead is open.", "")
add("Coldwater Lake: Birth of a Lake", "Accessible boardwalk at Coldwater Lake explaining how the 1980 eruption dammed the creek and formed the lake.", "")
add("Silver Lake wetland trail", "Half-mile accessible Wetland Haven Trail behind the Mount St. Helens Visitor Center, across the road from Seaquest State Park.", "")
add("Climb Mount St. Helens", "South-side route to the crater rim; climbing permit required.", "")
add("Ape Cave: Upper Cave", "Rough lava-tube scramble over rockfalls and an 8-ft lava wall; bring two lights each.", "")

# ---------- Ashland ----------
add("Lithia Park loop", "Paths along Ashland Creek past ponds, a playground and a Japanese garden, right off the plaza.", "Komoot users rate it 5.0 from thousands of hikers.")
add("Upper Table Rock", "Shorter climb up one of two mesas above the Rogue River; best for wildflowers in April and May. Watch for poison oak and rattlesnakes.", "")
add("Lower Table Rock", "Longer climb to the other mesa with a view down to the Rogue River; also best in spring.", "")
add("Grizzly Peak Loop", "From a trailhead about 4 mi from town, climb through forest to a lollipop loop past the (viewless) summit and on to big views over a burn area to Shasta and McLoughlin.", "Locals call it one of the best hikes in the valley; wildflowers in June.")
add("Mount McLoughlin", "Long, rocky climb to a volcano summit east of Ashland.", "")
add("Raft the Rogue River", "Guided half-day or full-day trips from Grants Pass.", "")

# ---------- Great Basin ----------
add("Bristlecone and Glacier Trail",
    "From the Bristlecone trailhead at the end of Wheeler Peak Scenic Drive (9,800 ft), climb through forest to an interpretive loop among bristlecone pines thousands of years old, then continue up a rocky moraine to a view of Nevada's only glacier under Wheeler Peak.",
    "Probably the park's most popular trail; hikers love the ancient twisted trees and the glacier cirque.")
add("Alpine Lakes Loop", "From the same trailhead, an easy loop past Stella and Teresa Lakes with Wheeler Peak above. Can be combined with the bristlecone grove for about 4.1 miles.", "One of the most popular trails in the park; gets you away from the road without much strain.")
add("Bristlecone Pine Trail", "Just the bristlecone grove and its interpretive loop, from the end of the scenic drive.", "")
add("Lehman Creek Trail", "Follows Lehman Creek through aspens, firs and meadows from Upper Lehman Campground toward Wheeler Peak Campground.", "")
add("Mountain View Nature Trail", "Short loop by the Lehman Caves Visitor Center with signs about the area's plants and history.", "")
add("Wheeler Peak", "Long climb above treeline to Nevada's second-highest summit (13,063 ft).", "Komoot's most popular route in the park; altitude and afternoon storms are the main hazards.")
add("Baker Lake", "Long climb up Baker Creek to a cirque lake below the Snake Range crest.", "")

# ---------- Capitol Reef ----------
add("Hickman Bridge",
    "From a trailhead on Hwy 24 east of the visitor center, walk along the Fremont River, then climb about 400 ft past Fremont pit-house remains to a 133-ft natural bridge you can walk under.",
    "Komoot's most popular hike in the park; rangers suggest Cohab Canyon or the Fremont River Trail if you want quieter trails, so go early.")
add("Cassidy Arch",
    "From the Grand Wash trailhead off Scenic Drive, walk a bit of the wash, then climb steep switchbacks and slickrock (cairns) to a view of the arch and the chance to walk out on top of it. Exposed in places.",
    "Several guides say if you only do one hike in Capitol Reef, make it this one.")
add("Grand Wash narrows",
    "A flat, sandy wash between towering walls; the narrowest part (walls about 16 ft apart) is about a mile from either end, so an out-and-back to the Narrows works well. Not in storms.",
    "Rated an easy favorite; spectacular narrows without technical climbing.")
add("Capitol Gorge and the Tanks", "At the end of the gravel Capitol Gorge road (fine for standard vehicles under 27 ft), walk a deep canyon past the Pioneer Register of 1880s names, then climb a short spur to natural water pockets.", "Easy and historic; rangers recommend it for families.")
add("Cohab Canyon", "Starts across Hwy 24 from Fruita Campground and climbs switchbacks into a hidden canyon of small arches and narrows, with spur viewpoints over Fruita.", "A ranger pick for a quieter alternative to Hickman Bridge.")
add("Chimney Rock Loop", "Steep switchbacks from Hwy 24 to a loop on top with views of red Moenkopi cliffs and the Waterpocket Fold.", "")
add("Rim Overlook", "Continues past Hickman Bridge up slickrock to a viewpoint 1,000 ft above Fruita.", "")
add("Navajo Knobs", "Past Rim Overlook to slickrock knobs with a 360° view.", "")
add("Sulphur Creek route", "Wade and scramble down Sulphur Creek past small falls to the visitor center; needs a car shuttle and low water.", "")
add("Cathedral Valley loop", "Remote dirt loop to monoliths; high-clearance vehicles only.", "")

# ---------- Bryce ----------
add("Navajo Loop and Queen's Garden",
    "Start at Sunrise Point, descend the Queen's Garden Trail past the Queen Victoria hoodoo, then connect to the Navajo Loop and climb out through Wall Street's tight switchbacks (or Two Bridges when Wall Street is closed) to Sunset Point. About 600 ft of gain.",
    "The most popular hike at Bryce, and for good reason; going clockwise is recommended.")
add("Rim Trail: Sunset to Sunrise Point", "Paved rim walk between the two most famous viewpoints over the Bryce Amphitheater.", "")
add("Fairyland Loop", "Long loop below the rim past the Chinese Wall and Tower Bridge, then back along the rim.", "Picturesque and less crowded.")
add("Peekaboo Loop", "From Bryce Point, descend into the amphitheater and loop among the hoodoos (shared with horses; clockwise required).", "Some of the best hoodoo views in the park.")
add("Mossy Cave", "At the park's north end on Hwy 12, a short creekside walk to a moss-covered alcove and a small waterfall on an old irrigation ditch.", "Families with young kids love playing in the creek.")
add("Bristlecone Loop", "Forest loop at Rainbow Point (9,100 ft) past bristlecone pines up to about 1,800 years old, with views to the Four Corners.", "")
add("Tower Bridge", "From Sunrise Point, descend part of the Fairyland Loop to a hoodoo bridge; the climb back up is tough.", "")
add("Horseback ride into the canyon", "Guided rides from the lodge corral.", "")

# ---------- Cathedral Gorge ----------
add("Moon Caves and Cathedral Caves", "Short walks from the parking areas into narrow slots in the clay spires that feel like caves.", "If you're short on time, guides say spend it all exploring the caves.")
add("Miller Point Overlook", "Short climb with stairs to an overlook above the gorge, from the Miller Point parking area.", "Called the most scenic trail in the park.")
add("Juniper Draw Loop", "A mostly flat loop through sandy washes around the bottom of the gorge, passing the campground and the caves area.", "Recommended as the best way to see the variety of the park.")

# ---------- Valley of Fire ----------
add("Fire Wave", "From parking lot 3 on White Domes Road, a sandy trail over slickrock to a swirl of red, white and pink sandstone.", "Many visitors' favorite thing in the park, like a mini version of Arizona's Wave without a permit; go early.")
add("White Domes Loop", "From the end of White Domes Road, climb stone steps, pass an old movie set, walk through a short slot canyon and loop back.", "Short, easy and full of variety.")
add("Mouse's Tank (Petroglyph Canyon)", "A sandy canyon walk past hundreds of petroglyph panels to a natural rock basin that holds rainwater.", "Exceptionally entertaining for its length.")
add("Elephant Rock Loop", "Near the east entrance, a short walk to an arch shaped like an elephant, or a 1.25-mile loop.", "One of the best Valley of Fire walks with kids.")
add("Seven Wonders Loop", "Links Fire Wave, Fire Cave, Thunderstorm Arch, Crazy Hill, Striped Rock and Pink Canyon in one loop.", "Komoot's most popular route in the park.")
add("Prospect Trail", "Long point-to-point trail through the park's backcountry.", "")

# ---------- Zion ----------
add("Canyon Overlook",
    "Just east of the Zion–Mt. Carmel tunnel (on your drive to Bryce), a short ledge trail with railings in exposed spots, ending at a viewpoint over Pine Creek and lower Zion Canyon. Parking is very limited.",
    "Arguably one of the best short hikes in Zion; huge view for little effort.")
add("Riverside Walk", "From the last shuttle stop, a paved, mostly flat walk along the Virgin River to where the Narrows begin. Wade in if you like.", "One of the easiest and most beautiful walks in the park.")
add("Emerald Pools (Lower and Upper)", "From Zion Lodge, a paved path to Lower Emerald Pool's falls, then rockier trail to Middle and Upper pools. In 2025 a bridge closure meant hiking in via the Kayenta Trail; check status.", "One of the park's five most popular hikes.")
add("Watchman Trail", "From near the visitor center (walkable from Watchman Campground), climbs gently to a viewpoint below the Watchman.", "A nice warm-up or sunset hike.")
add("Scout Lookout (no permit needed)", "Paved but steep trail up Refrigerator Canyon and Walter's Wiggles to the saddle below Angels Landing; no permit needed this far.", "")
add("Pa'rus Trail", "Paved, flat multi-use trail along the Virgin River from the visitor center; bikes and leashed dogs allowed.", "Perfect for strollers and young children.")
add("Angels Landing", "Chain-assisted climb along a narrow fin above the canyon; permit by lottery.", "")
add("The Narrows to Big Spring", "All-day wade up the Virgin River into the slot; check flow and flash-flood risk.", "")
add("Canyoneering course in Springdale", "Guided intro to slot canyons and rappelling.", "")

# ---------- Washoe Lake / Tahoe East Shore ----------
add("Spooner Lake Loop", "Easy loop around Spooner Lake through aspens and meadows in Lake Tahoe Nevada State Park; entrance fee.", "")
add("Monkey Rock via the Tahoe Rim Trail", "Short climb from Tunnel Creek or Incline Village to a rock formation with a big Lake Tahoe view.", "")
add("Sand Harbor boardwalk", "Boardwalk and paths among granite boulders and clear water at Sand Harbor; parking fills early in summer.", "")
add("Washoe Lake dunes and shoreline", "Wander the sand dunes and lakeshore from the campground.", "")
add("Mount Rose", "Climb from Mt. Rose Summit past a waterfall to the 10,778-ft summit.", "")
add("Paddleboard at Sand Harbor", "Rentals on the beach; calm mornings are best.", "")
add("Lone Pine Lake from Whitney Portal", "From Whitney Portal, the first 2.8 mi of the Mt. Whitney Trail, climbing switchbacks to a lake; no permit needed this far.", "")
add("Paddle Butte Lake", "Calm, clear water along the edge of the Fantastic Lava Beds; bring your own boat (no motors).", "")
