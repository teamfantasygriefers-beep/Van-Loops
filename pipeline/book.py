# Booking links for every campground on every leg: (plan, leg index) -> [(label, url)]
RG = "https://www.recreation.gov/camping/campgrounds/"
RC = "https://www.reservecalifornia.com/park/"
OR = "https://stateparks.oregon.gov/park_%d.php"
NV = "https://parks.nv.gov/reservations"
ID = "https://parksandrecreation.idaho.gov/?p=228"

def rg(name, i): return (name, RG + str(i))
def rc(name, i): return (name, RC + str(i))
def orp(name, i): return (name, OR % i)

HOPE = [rg("Hope Valley", 232185)]
OHR = [rg("Oh! Ridge", 232269)]
TUOL = [rg("Tuolumne Meadows", 232448)]
LODGE = [rg("Lodgepole", 232461)]
CEDAR = [rg("Sentinel", 253917), rg("Moraine", 10044761), rg("Sheep Creek", 10044765)]
LONEP = [rg("Whitney Portal", 232123), rg("Lone Pine Campground", 232069)]
BRYCE = [rg("North Campground", 234058), rg("Sunset Campground", 234079)]
FRUITA = [rg("Fruita", 272245)]
MAZAMA = [rg("Mazama Campground", 10337002)]
DONNER = [rc("Donner Memorial SP", 640)]
TUMALO = [orp("Tumalo SP", 45), rg("Soda Creek", 273782)]
WASHOE = [("Washoe Lake (Reserve Nevada)", NV)]
LAMOILLE = [rg("Thomas Canyon", 232112)]
MANZ = [rg("Manzanita Lake", 234039)]
FOWLERS = [rg("Fowlers", 255119)]

BOOK = {
    # weekends
    ("O", 0): [rc("Henry Cowell Redwoods SP", 655)],
    ("P", 0): [("San Mateo County Parks reservations", "https://www.smcgov.org/parks/make-reservation")],
    ("Q", 0): [rc("New Brighton SB", 685)],
    ("R", 0): [("Santa Clara County Parks camping", "https://gooutsideandplay.org/mbl/camping")],
    ("S", 0): [("Santa Clara County Parks camping", "https://gooutsideandplay.org/mbl/camping")],
    ("T", 0): [rc("Half Moon Bay SB", 652)],
    # summer 2027
    ("A", 0): [rc("Humboldt Redwoods SP", 657)],
    ("A", 1): [rc("Gold Bluffs Beach", 697), rc("Elk Prairie", 696)],
    ("A", 2): FOWLERS, ("A", 3): [rg("Butte Lake", 234156)], ("A", 4): HOPE,
    ("B", 0): TUOL, ("B", 1): OHR, ("B", 2): HOPE,
    ("B", 3): [rg("Fallen Leaf", 232769), rc("Emerald Bay (Eagle Point)", 641), rc("D.L. Bliss SP", 637)],
    ("C", 0): HOPE, ("C", 1): OHR, ("C", 2): [rg("Convict Lake", 234311), rg("Lake Mary", 233404)],
    ("C", 3): LONEP, ("C", 4): LODGE, ("C", 5): CEDAR,
    ("D", 0): TUOL, ("D", 1): OHR + [rg("Convict Lake", 234311)], ("D", 2): LONEP, ("D", 3): LODGE, ("D", 4): CEDAR[:2],
    ("E", 0): CEDAR[:2] + [rg("Azalea (Grant Grove)", 10124502)], ("E", 1): LODGE,
    # Sierra loops
    ("L", 0): [rg("Pinecrest", 232254)],
    ("L", 1): [rg("Lower Twin Lakes", 232119), rg("Honeymoon Flat", 232058), rg("Robinson Creek North", 232090)],
    ("L", 2): [("Benton Hot Springs (call the inn: 760-933-2287)", "tel:+17609332287")],
    ("L", 3): [rg("Lake Alpine West Shore", 10005253), rg("Pine Marten", 245489), rg("Silver Tip", 274410)],
    ("M", 0): [rg("Sardine Lake", 234539), rg("Salmon Creek", 234540)],
    ("M", 1): [rc("Plumas-Eureka SP", 692)],
    ("M", 2): [rg("Loon Lake", 232070)],
    ("N", 0): [rg("Fairview", 232890), rg("Camp Three", 232889)],
    ("N", 1): [rg("Lone Pine Campground (reservable, nearby)", 232069)],
    ("N", 2): [rg("Four Jeffrey", 233807), rg("Bishop Park", 10132033)],
    ("N", 3): [rg("Convict Lake", 234311)],
    # 2028 ideas
    ("F", 0): [rc("Jedediah Smith Redwoods SP", 660)],
    ("F", 1): [orp("South Beach SP", 209)],
    ("F", 2): [rg("Kalaloch", 232464)], ("F", 3): [rg("Fairholme", 259084)], ("F", 4): [rg("Cougar Rock", 232466)],
    ("F", 5): [orp("Silver Falls SP", 211)], ("F", 6): MAZAMA, ("F", 7): FOWLERS,
    ("G", 0): MANZ, ("G", 1): MAZAMA, ("G", 2): TUMALO,
    ("G", 3): [orp("Memaloose SP", 163), rg("Lost Lake Resort", 251434)],
    ("G", 4): [rg("Ohanapecosh", 232465)],
    ("G", 5): [rg("Colonial Creek North", 246855), rg("Colonial Creek South", 255201)],
    ("G", 6): [("Seaquest SP (Washington State Parks)", "https://washington.goingtocamp.com/")],
    ("G", 7): [("Emigrant Lake (Jackson County)", "https://www.jacksoncountyor.gov/departments/parks/reservations/emigrant_lake.php")],
    ("H", 0): HOPE, ("H", 1): [rg("Upper Lehman Creek", 10101374)], ("H", 2): FRUITA, ("H", 3): BRYCE,
    ("H", 4): [("Cathedral Gorge (Reserve Nevada)", NV)], ("H", 5): OHR,
    ("I", 0): [rg("Lone Pine Campground", 232069)],
    ("I", 1): [("Valley of Fire (Reserve Nevada)", NV)],
    ("I", 2): [rg("Watchman", 232445)], ("I", 3): BRYCE, ("I", 4): FRUITA,
    ("I", 5): [rg("Lower Lehman Creek", 10101362), rg("Baker Creek", 10354639)],
    ("I", 6): WASHOE,
    ("J", 0): MANZ, ("J", 1): TUMALO, ("J", 2): [orp("Clyde Holliday SRS", 11)], ("J", 3): [orp("Wallowa Lake SP", 27)],
    ("J", 4): [("Farragut SP (Idaho State Parks)", ID)],
    ("J", 5): [rg("Fish Creek", 232493)], ("J", 6): [rg("Many Glacier", 251869)], ("J", 7): [rg("Lake Como", 241802)],
    ("J", 8): [rg("Outlet", 232358), rg("Glacier View", 232050), rg("Point", 232085)],
    ("J", 9): LAMOILLE, ("J", 10): DONNER,
    ("K", 0): WASHOE, ("K", 1): LAMOILLE, ("K", 2): [("City of Rocks / Castle Rocks (Idaho State Parks)", ID)],
    ("K", 3): [rg("Gros Ventre", 247661)], ("K", 4): [rg("Madison", 10399482)], ("K", 5): [rg("Canyon", 10400226)],
    ("K", 6): [rg("Lava Flow", 248586)], ("K", 7): [], ("K", 8): DONNER,
    # new trips from the forum scrapes
    ("U", 0): [rc("Pfeiffer Big Sur SP", 690), rg("Kirk Creek", 233116), rc("Limekiln SP", 666)],
    ("U", 1): [rc("Hearst San Simeon SP", 713), rg("Plaskett Creek", 231959)],
    ("U", 2): [rc("Montaña de Oro SP", 679), rc("Morro Bay SP", 680)],
    ("V", 0): [rc("Sonoma Coast SP (Bodega Dunes, Wright's Beach)", 718), rc("Salt Point SP", 703)],
    ("V", 1): [rc("MacKerricher SP", 668), rc("Russian Gulch SP", 701), rc("Van Damme SP", 731)],
    ("V", 2): [rc("Hendy Woods SP", 654)],
    ("W", 0): [],
    ("W", 1): [rg("Furnace Creek", 232496)],
    ("W", 2): [rg("Lone Pine Campground", 232069)],
    ("W", 3): [rg("Camp Three", 232889), rg("Fairview", 232890)],
    ("X", 0): [rc("Pismo SB (Oceano)", 691)],
    ("X", 1): [rg("Indian Cove", 232472), rg("Jumbo Rocks", 272300), rg("Black Rock", 232473)],
    ("X", 2): [rc("Anza-Borrego Desert SP", 2)],
    ("X", 3): [],
    ("Y", 0): [rg("Hodgdon Meadow", 232451), rg("Crane Flat", 232452)],
    ("Y", 1): [rg("Upper Pines", 232447), rg("Lower Pines", 232450), rg("North Pines (lottery)", 232449)],
    ("Y", 2): [rg("Wawona", 232446)],
    # Plan Z: Grand Teton by way of Bear Lake
    ("Z", 0): DONNER, ("Z", 1): LAMOILLE,
    ("Z", 2): [("Bear Lake SP, Rendezvous Beach (Utah State Parks)", "https://utahstateparks.reserveamerica.com/camping/bear-lake-state-park/r/campgroundDetails.do?contractCode=UT&parkId=343061"),
               ("Bear Lake SP, East Beach (Idaho State Parks)", ID)],
    ("Z", 3): [rg("Colter Bay", 258830), rg("Signal Mountain", 247663)], ("Z", 4): [rg("Gros Ventre", 247661)],
    ("Z", 5): [rg("North Fork (ID)", 234264)], ("Z", 6): [], ("Z", 7): WASHOE,
}

# camp text corrections found while checking the booking sites
CAMPFIX = {
    ("L", 1): "Green Creek, Humboldt-Toiyabe NF, near Bridgeport · family sites are first-come (only the group site is on Recreation.gov) · up a graded dirt road; creekside · to book ahead, use the Twin Lakes campgrounds 15 min away (Lower Twin Lakes, Honeymoon Flat, Robinson Creek) on Recreation.gov",
    ("N", 2): "Bishop Creek Canyon campgrounds, Inyo NF · Four Jeffrey and Bishop Park take Recreation.gov reservations; Sabrina and Intake 2 are first-come · aspens turn gold here in late September to mid-October",
    ("F", 6): "Mazama Campground, Crater Lake NP · Recreation.gov · usually open June to late Sept · showers and camp store",
    ("G", 1): "Mazama Campground, Crater Lake NP · Recreation.gov · usually open June to late Sept · showers and camp store",
}

def apply(plans):
    for p in plans:
        for i, g in enumerate(p["legs"]):
            k = (p["key"], i)
            if k in CAMPFIX: g["camp"] = CAMPFIX[k]
            if i < len(p["legs"]) - 1:
                assert k in BOOK, k
                g["book"] = [dict(l=l, u=u) for l, u in BOOK[k]]
            else:
                g["book"] = []
