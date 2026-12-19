"""Campground catalog by area + per-plan leg timing, for the Campsites and Favorites tabs and the availability checker."""
import re

AREAS = ["Bay Area and Santa Cruz Mountains", "Big Sur and the Central Coast", "North Coast and redwoods", "Shasta and Lassen",
         "Tahoe, Carson Pass and Lakes Basin", "Yosemite and the Hwy 108/4 passes", "Eastern Sierra (Hwy 395)",
         "Sequoia, Kings Canyon and the Kern", "California deserts", "Oregon", "Washington", "Nevada and Utah",
         "Idaho, Montana and Wyoming", "Colorado Rockies"]
A = AREAS
STOP_AREA = {
 "Green River / Dinosaur": A[13], "Rifle Falls": A[13], "Moraine Park / Rocky Mountain NP": A[13], "O'Haver Lake / Salida": A[13],
 "Piñon Flats / Great Sand Dunes": A[13], "Marshall Park / Creede": A[13], "Ridgway / Ouray": A[13], "Saddlehorn / Colorado NM": A[13],
 "Henry Cowell Redwoods": A[0], "Memorial Park / Pescadero": A[0], "New Brighton State Beach": A[0], "Mount Madonna": A[0],
 "Sanborn County Park": A[0], "Half Moon Bay": A[0],
 "Big Sur": A[1], "San Simeon / Cambria": A[1], "Montaña de Oro": A[1], "Pismo Beach": A[1],
 "Burlington": A[2], "Gold Bluffs / Elk Prairie": A[2], "Bodega Bay": A[2], "Fort Bragg / Mendocino": A[2],
 "Hendy Woods / Anderson Valley": A[2], "Jedediah Smith": A[2],
 "Fowlers": A[3], "Butte Lake": A[3], "Manzanita Lake": A[3],
 "Hope Valley": A[4], "Fallen Leaf": A[4], "Sardine Lake / Lakes Basin": A[4], "Plumas-Eureka": A[4], "Loon Lake": A[4], "Donner Lake": A[4],
 "Tuolumne Meadows": A[5], "Pinecrest Lake": A[5], "Lake Alpine / Ebbetts Pass": A[5], "Hodgdon Meadow / Big Oak Flat": A[5],
 "Yosemite Valley": A[5], "Wawona / Mariposa Grove": A[5],
 "Oh! Ridge / Lundy": A[6], "June Lake": A[6], "Mammoth (optional)": A[6], "June Lake / Mammoth": A[6], "Lone Pine": A[6],
 "Tuttle Creek / Lone Pine": A[6], "Green Creek / Bodie": A[6], "Benton Hot Springs": A[6], "Bishop Creek": A[6], "Convict Lake": A[6],
 "Lodgepole": A[7], "Cedar Grove": A[7], "Kernville / Kern River": A[7],
 "Furnace Creek / Death Valley": A[8], "Red Rock Canyon": A[8], "Joshua Tree": A[8], "Borrego Springs / Anza-Borrego": A[8],
 "Harris Beach / Brookings": A[9], "Bullards Beach / Bandon": A[9], "Honeyman / Florence": A[9], "Beverly Beach / Newport": A[9],
 "Nehalem Bay / Manzanita": A[9], "Fort Stevens / Astoria": A[9], "Trillium Lake / Mount Hood": A[9], "Paulina Lake / Newberry": A[9], "Diamond Lake": A[9],
 "South Beach / Newport": A[9], "Silver Falls": A[9], "Crater Lake": A[9], "Tumalo / Bend": A[9], "Hood River": A[9],
 "Emigrant Lake / Ashland": A[9], "Clyde Holliday / John Day": A[9], "Wallowa Lake": A[9],
 "Kalaloch": A[10], "Lake Crescent": A[10], "Cougar Rock": A[10], "Ohanapecosh": A[10], "Colonial Creek": A[10], "Seaquest / St. Helens": A[10],
 "Great Basin": A[11], "Capitol Reef": A[11], "Bryce Canyon": A[11], "Cathedral Gorge": A[11], "Valley of Fire": A[11], "Zion": A[11],
 "Washoe Lake": A[11], "Bear Lake": A[11], "Lamoille Canyon / Ruby Mountains": A[11], "Water Canyon / Winnemucca": A[11],
 "Farragut": A[12], "Fish Creek / Lake McDonald": A[12], "Many Glacier": A[12], "Lake Como / Bitterroot": A[12],
 "Redfish Lake / Sawtooths": A[12], "City of Rocks": A[12], "Gros Ventre / Grand Teton": A[12], "Madison / Old Faithful": A[12],
 "Canyon Village": A[12], "Craters of the Moon": A[12], "Colter Bay / Jackson Lake": A[12], "Wood River / Ketchum": A[12],
}

def leg_timing(days):
    m = re.match(r"Days? (\d+)(?:–(\d+))?", days)
    if not m: return 0, 2          # weekend "Fri–Sun"
    a = int(m.group(1)); b = int(m.group(2) or a)
    return a - 1, b - a + 1

def camp_id(url):
    m = re.search(r"recreation\.gov/camping/campgrounds/(\d+)", url)
    if m: return "rg:" + m.group(1), "rg", int(m.group(1))
    m = re.search(r"reservecalifornia\.com/park/(\d+)", url)
    if m: return "rc:" + m.group(1), "rc", int(m.group(1))
    return "x:" + url, "x", None

def camp_key(url, stop):
    cid, kind, ref = camp_id(url)
    return (cid if kind != "x" else "x:" + stop), kind, ref

def build(plans):
    """plans: built plan dicts (key, name, stops [(name,coord)], legs with book). Returns camps, trips."""
    camps, trips = {}, {}
    for p in plans:
        tl = []
        for i, g in enumerate(p["legs"][:-1]):
            stop = p["stops"][i][0]
            area = STOP_AREA[stop]
            off, n = leg_timing(g["days"])
            ids = []
            for b in g["book"]:
                cid, kind, ref = camp_key(b["u"], stop)
                c = camps.setdefault(cid, dict(id=cid, name=b["l"], kind=kind, ref=ref, url=b["u"], area=area, stop=stop, plans=[]))
                if p["key"] not in c["plans"]: c["plans"].append(p["key"])
                if cid not in ids: ids.append(cid)
            tl.append(dict(to=g["to"], off=off, n=n, camps=ids))
        trips[p["key"]] = tl
    out = sorted(camps.values(), key=lambda c: (AREAS.index(c["area"]), c["stop"], c["name"]))
    return out, trips
