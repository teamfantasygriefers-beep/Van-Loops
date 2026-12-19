"""Give the 9 new Oregon stops the same Things to do / History / Fishing / Photos data the other stops have.
Input: or_feat.json (Wikidata + iNaturalist pull, Dec 2026). Descriptions are written fresh, not copied."""
import json, math, hashlib, shutil

C = json.load(open("or_feat.json"))
import plans_oregon as _O
STOPS = dict(_O.STOPS[1:10])

def mi(a, b):
    R = 3958.8; la1, la2 = math.radians(a[1]), math.radians(b[1])
    d = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin(math.radians(b[0] - a[0]) / 2) ** 2
    return 2 * R * math.asin(math.sqrt(d))

# ---------- Things to do: title -> (kind override or None, desc, flags, wiki slug). None desc = skip.
TD = {
 "Pelican Bay Light": (None, "Small private lighthouse above the Port of Brookings harbor and the Chetco River mouth; see it from the harbor walk.", "k"),
 "Lone Ranch Beach": (None, "Sheltered cove at the south end of the Boardman corridor with tidepools and an easy path from the parking lot.", "k"),
 "Pistol River State Scenic Viewpoint": (None, "Long, wild beach and dunes where the Pistol River meets the sea; a favorite windsurfing spot.", "k"),
 "Coquille River Light": (None, "1896 lighthouse at the river mouth inside Bullards Beach State Park, an easy walk from the day-use area.", "k"),
 "Cape Arago Lighthouse": (None, "Lighthouse on an islet off Charleston; best seen from the Sunset Bay and Shore Acres viewpoints.", ""),
 "Coos County Logging Museum": (None, "Small museum in Myrtle Point on the area's logging history, housed in a domed 1910 church.", ""),
 "Lighthouse Beach": (None, "Sandy cove below the Cape Arago Lighthouse near Charleston.", "k"),
 "Face Rock State Scenic Viewpoint": (None, "Bandon's famous sea stacks, with a stairway down to tidepools and sand at low tide.", "k"),
 "Bradley Lake": (None, "Dune-backed lake south of Bandon with a boat ramp; calm water for paddling and trout fishing.", "k"),
 "Beaver Creek Falls": (None, "Twin creeks joining in one waterfall on the Sweet Creek trail system east of Florence.", "k"),
 "Heceta Head Light": (None, "Bright, photogenic 1894 lighthouse above Cape Creek; short uphill walk from the beach parking.", "kf"),
 "Tahkenitch Lake": (None, "Big, branching dune lake south of Honeyman; good for paddling and bass fishing.", ""),
 "Cleawox Lake": (None, "Swimming lake inside Honeyman State Park with a sandy beach and dunes to climb right behind it.", "k"),
 "Siltcoos Lake": (None, "Largest lake on the Oregon coast; canoe trail on the Siltcoos River out to the beach.", "k"),
 "Woahink Lake": (None, "Clear, deep dune lake next to Honeyman with a swim area and a lakeside trail.", "k"),
 "Yaquina Head Light": (None, "Oregon's tallest lighthouse, with tidepools and harbor seals at Cobble Beach below. BLM day-use fee.", "kf"),
 "Drift Creek Falls": (None, "Trail through old forest to a suspension bridge facing a 75-ft waterfall; about 3 miles round trip.", "f"),
 "Whale Watching Center": (None, "Depoe Bay visitor center where rangers help you spot gray whales from the seawall windows.", "k"),
 "Oregon Coast Aquarium": (None, "Newport's big aquarium with sea otters, a shark tunnel and touch pools; plan half a day.", "kf"),
 "Otter Crest State Scenic Viewpoint": (None, "Cliff-top viewpoint over Devil's Punchbowl and the coast north of Newport.", "k"),
 "Siletz Agency Site": (None, "Historic hill in Siletz tied to the forced relocation of tribes to the Siletz Reservation in the 1850s.", ""),
 "Cape Meares Lighthouse": (None, "Short paved walk to a squat 1890 lighthouse, plus the many-trunked Octopus Tree.", "k"),
 "Short Beach": (None, "Small beach near Cape Meares reached by a staircase, with a little waterfall onto the sand.", "k"),
 "Oregon Coast Scenic Railroad": (None, "Steam train rides along Tillamook Bay from Garibaldi; seasonal, book ahead.", "kr"),
 "Klootchy Creek County Park": (None, "Riverside park on the Necanicum with picnic spots and the remains of a giant Sitka spruce.", "k"),
 "Youngs River Falls": (None, "54-ft falls a short walk from the road south of Astoria; good swimming hole in summer.", "k"),
 "Barth Falls": (None, "Small falls on the Klaskanine River with a stepped fish ladder alongside.", "k"),
 "Oregon Film Museum": (None, "Movie museum in Astoria's old county jail, the jail from The Goonies.", "kf"),
 "World Kite Museum": (None, "Kites from around the world in Long Beach, Washington, across the Columbia.", "kf"),
 "Seaside Aquarium": (None, "Old-school aquarium on the Seaside promenade where kids can feed the seals.", "kf"),
 "Waikiki Beach": (None, "Small sheltered cove inside Cape Disappointment State Park, Washington.", "k"),
 "North Head Light": (None, "Lighthouse on a windy headland above the Pacific in Cape Disappointment State Park.", "k"),
 "Cape Disappointment Light": (None, "Oldest working lighthouse on the West Coast, a short hike from the Lewis and Clark center.", ""),
 "Cullaby Lake": (None, "County park lake near Warrenton with a swim area, docks and picnic shelters.", "k"),
 "Yocum Falls": ("waterfall", "Long cascade on Camp Creek near Government Camp, reached from the Mirror Lake trail area.", ""),
 "Little Niagara Falls": ("waterfall", "One of a chain of falls on the Salmon River gorge south of Mount Hood.", ""),
 "Final Falls": (None, "Last of the Salmon River gorge falls; rough, unofficial trail.", ""),
 "Wallalute Falls": (None, "Large waterfall on Mount Hood's north side, viewed from the Cloud Cap area.", ""),
 "Ramona Falls": (None, "Tall, lacy fan of water on Mount Hood's west side; 7-mile loop with a seasonal river crossing.", ""),
 "Little Crater Lake": (None, "Tiny, ice-cold spring-fed lake with startling blue water; short flat walk.", "k"),
 "Frog Lake": (None, "Small lake off Highway 26 with Mount Hood views and an easy shoreline path.", "k"),
 "Clear Lake": (None, "Reservoir south of Government Camp for paddling and trout fishing.", "k"),
 "Burnt Lake": (None, "Forest lake under Mount Hood's west face; about 7 miles round trip.", ""),
 "Mirror Lake": (None, "Popular short hike to a lake that reflects Mount Hood; trailhead off Highway 26.", "kf"),
 "Lost Lake": (None, "Classic Mount Hood reflection lake with boat rentals and a flat 3-mile shoreline loop.", "kf"),
 "Paulina Falls": (None, "Twin 80-ft falls a short walk from the road into Newberry Crater.", "kf"),
 "Pringle Falls": (None, "Rapids on the upper Deschutes near La Pine.", ""),
 "Benham Falls": (None, "Big rapids on the Deschutes; flat riverside trail from the Benham Falls day-use area.", "kf"),
 "Paulina Lake": (None, "Caldera lake with hot springs on the far shore, a 7-mile loop trail and a lodge with boat rentals.", "kf"),
 "Whitehorse Falls": (None, "Small, pretty falls a few steps from a campground on the Clearwater River.", "k"),
 "Watson Falls": (None, "Oregon's tallest roadside waterfall at 272 ft; short steep trail. (Also on the hikes list.)", "k"),
 "National Creek Falls": (None, "Two-tier falls at the end of a short downhill trail west of Crater Lake.", "k"),
 "Toketee Falls": (None, "Two-step falls over columns of basalt; short trail with stairs to the viewing deck.", "k"),
 "Alkali Falls": (None, "Multi-step falls just west of Diamond Lake along Route 230.", ""),
 "Umpqua Hot Springs": (None, "Cliffside soaking pools above the North Umpqua; short steep trail, clothing optional, day-use fee.", "f"),
 "Miller Lake": (None, "Quiet lake east of the crest with a shoreline loop and a small campground.", "k"),
 "Maidu Lake": (None, "Wilderness lake at the source of the North Umpqua; longer hike.", ""),
 "Diamond Lake": (None, "Big lake under Mount Thielsen with a paved 11-mile bike path, boat rentals and good trout fishing.", "k"),
 "Crater Lake": (None, None, ""),  # already in things.json; reuse it
}
SKIP_NOTE = {"St. George Reef Light", "Tillamook Rock Light", "Desdemona Sands Light", "Point Adams Light",  # offshore or gone
             "West Coast Game Park Safari", "Oregon Undersea Gardens", "Garden of Surging Waves",  # closed / not open
             "Sutton Lake", "Perkins Lake", "Strome Park", "Sandy Glacier Caves", "Frustration Falls", "Vanishing Falls"}

# ---------- History: keep landmarks plus the most visit-worthy NRHP places. (name, short desc)
HSEL = {
 "Harris Beach / Brookings": [("Battery Point Light", "1856 lighthouse on a tidal islet in Crescent City; walk out at low tide"),
                               ("Brother Jonathan", "Wreck of an 1865 steamer off Crescent City, one of the West Coast's worst"),
                               ("Isaac Lee Patterson Bridge", "1932 arch bridge over the Rogue River at Gold Beach"),
                               ("Mary D. Hume", "Historic steamer wreck in the Rogue River at Gold Beach")],
 "Bullards Beach / Bandon": [("Coquille River Light", "1896 lighthouse inside the park"),
                             ("Cape Blanco Light", "Oregon's oldest standing lighthouse (1870); tours in season"),
                             ("Patrick Hughes House", "1898 ranch house at Cape Blanco, open for tours"),
                             ("Conde McCullough Memorial Bridge", "1936 cantilever bridge over Coos Bay"),
                             ("Egyptian Theatre", "1925 Egyptian Revival movie palace in Coos Bay"),
                             ("Umpqua River Light", "1894 lighthouse with a red-and-white beacon at Winchester Bay")],
 "Honeyman / Florence": [("Heceta Head Light", "1894 lighthouse and keeper's house"),
                         ("Cape Creek Bridge", "1932 arched bridge below Heceta Head"),
                         ("Umpqua River Light", "1894 lighthouse at Winchester Bay"),
                         ("Umpqua River Bridge", "1936 swing bridge at Reedsport"),
                         ("Deadwood Creek Bridge", "1932 covered bridge in the Coast Range"),
                         ("Edwin E. Benedict House", "Historic house in Florence's Old Town")],
 "Beverly Beach / Newport": [("Yaquina Bay Light", "1871 lighthouse with the keeper's rooms inside; free tours"),
                             ("Yaquina Bay Bridge", "1936 arch bridge over Newport's harbor"),
                             ("Sylvia Beach Hotel", "Literary-themed 1913 hotel on Nye Beach"),
                             ("Chitwood Bridge", "1926 covered bridge on the Yaquina River")],
 "Nehalem Bay / Manzanita": [("Cape Meares Lighthouse", "1890 lighthouse on the cape"),
                             ("Coast Guard Station Tillamook Bay", "1942 lifeboat station in Garibaldi, now a museum"),
                             ("Tillamook Rock Light", "'Terrible Tilly', 1881 lighthouse on a rock offshore; seen from Ecola"),
                             ("Allan Herschell Two-Abreast Carousel", "Restored antique carousel from Seaside")],
 "Fort Stevens / Astoria": [("Liberty Theatre", "1925 vaudeville and movie theater, still in use"),
                            ("John Jacob Astor Hotel", "1924 hotel tower in downtown Astoria"),
                            ("Shively–McClure Historic District", "Hillside Victorian houses above downtown"),
                            ("Grace Episcopal Church", "1886 Carpenter Gothic church"),
                            ("MV Tourist No. 2", "1924 Columbia River ferry"),
                            ("Union Fishermen's Cooperative Packing Company Alderbrook Station", "Salmon-cannery net loft on the river"),
                            ("Tillamook Rock Light", "'Terrible Tilly', 1881 lighthouse on a rock offshore")],
 "Trillium Lake / Mount Hood": [("Timberline Lodge", "1937 WPA ski lodge built by hand; free lobby and exhibits"),
                                ("Barlow Road", "Oregon Trail's last leg around Mount Hood; ruts and markers near Summit Meadow"),
                                ("Silcox Hut", "1939 warming hut above Timberline"),
                                ("Upper Sandy Guard Station Cabin", "1930s ranger cabin near Ramona Falls")],
 "Paulina Lake / Newberry": [("Fort Rock Cave", "Where 9,000-year-old sandals were found; guided tours only"),
                             ("Pilot Butte Inn", "Site of Bend's landmark 1917 inn"),
                             ("Downing Building", "Historic block in downtown Bend"),
                             ("Old U.S. Post Office", "1933 post office in downtown Bend")],
 "Diamond Lake": [("Crater Lake Lodge", "1915 lodge on the caldera rim"),
                  ("Rim Village Historic District", "Rustic 1920s–30s buildings on Crater Lake's rim"),
                  ("Sinnott Memorial Observation Station", "Stone overlook tucked into the rim wall with lake exhibits"),
                  ("Munson Valley Historic District", "Park headquarters buildings built for deep snow"),
                  ("Watchman Lookout Station", "1932 fire lookout atop the Watchman; short steep hike"),
                  ("Fort Klamath", "Site of the 1863 army post")],
}

GROUP = {"Canary Rockfish": "Saltwater", "Yellowtail Rockfish": "Saltwater", "Shiner Surfperch": "Saltwater", "Pacific Herring": "Saltwater"}

def main():
    for f in ("things.json", "history.json", "fishing.json", "photos.json"):
        shutil.copy(f, f.replace(".json", ".pre_or.json"))
    TT, HI, FI, PH = (json.load(open(f)) for f in ("things.json", "history.json", "fishing.json", "photos.json"))
    byurl = {t[4]: i for i, t in enumerate(TT["T"])}
    gfish = {}
    for v in FI["S"].values():
        for x in v: gfish[x[0]] = x[4]
    gfish.update(GROUP)
    hbyname = {t[0]: i for i, t in enumerate(HI["T"])}
    for stop, (lon, lat) in STOPS.items():
        c = C[stop]; S = []
        for title, kind, x, y in c["t"]:
            if title in SKIP_NOTE or title not in TD: continue
            k2, desc, flags = TD[title]
            slug = {"Whale Watching Center": "Depoe_Bay_Whale_Watching_Center", "Cape Meares Lighthouse": "Cape_Meares_Light"}.get(title, title.replace(" ", "_"))
            url = "https://en.wikipedia.org/wiki/" + slug
            i = byurl.get(url)
            if i is None and desc is None:
                i = next(j for j, t in enumerate(TT["T"]) if t[0] == title)
            if i is None:
                TT["T"].append([title, k2 or kind, desc, "", url, flags, x, y]); i = len(TT["T"]) - 1; byurl[url] = i
            S.append([i, round(mi((lon, lat), (x, y)))])
        if stop == "Diamond Lake":  # Crater Lake NPS things, 25 mi south
            S += [[i, 25] for i, m in TT["S"]["Crater Lake"] if [i, 25] not in S and i not in [s[0] for s in S]]
        S.sort(key=lambda s: s[1]); TT["S"][stop] = S
        # history
        hs = []
        src = {h[0]: h for h in c["h"]}
        for name, desc in HSEL[stop]:
            h = src.get(name)
            if not h: print("no hist", stop, name); continue
            code = "NHL" if "NHL" in h[4] else "NRHP"
            if name not in hbyname:
                HI["T"].append([name, desc, name.replace(" ", "_"), code, h[2], h[3]]); hbyname[name] = len(HI["T"]) - 1
            hs.append([hbyname[name], round(mi((lon, lat), (h[2], h[3])) * 1.609)])
        hs.sort(key=lambda s: s[1]); HI["S"][stop] = hs
        # fishing
        FI["S"][stop] = [[n, sci, cnt, tid, gfish[n]] for n, sci, cnt, tid in c["f"] if gfish.get(n)][:10]
        FI["W"][stop] = sorted([[n, "Creek" if "Creek" in n else k, round(mi((lon, lat), (x, y)), 1), y, x, "https://en.wikipedia.org/wiki/" + n.replace(" ", "_")]
                                for n, k, x, y in c["w"]], key=lambda w: w[2])[:8]
    # photos (site uses thumb URLs; 640px Commons thumbnails)
    P = json.load(open("or_photos.json")); nid = max(v.get("id", 0) for v in PH.values()) + 1
    for k, v in P.items():
        fn = v["file"][5:].replace(" ", "_"); md = hashlib.md5(fn.encode()).hexdigest()
        from urllib.parse import quote
        q = quote(fn)
        v["thumb"] = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{md[0]}/{md[:2]}/{q}/640px-{q}"
        if fn.lower().endswith((".jpg", ".jpeg", ".png")) is False: continue
        v["id"] = nid; nid += 1; PH[k] = v
    for f, d in (("things.json", TT), ("history.json", HI), ("fishing.json", FI), ("photos.json", PH)):
        json.dump(d, open(f, "w"), ensure_ascii=False, separators=(",", ":"))
    for s in STOPS: print(f"{s:28} TT {len(TT['S'][s]):2}  HI {len(HI['S'][s]):2}  FI {len(FI['S'][s]):2} W {len(FI['W'][s])}")

if __name__ == "__main__":
    main()
