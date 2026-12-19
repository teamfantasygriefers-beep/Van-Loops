"""Every-state trip (Lower 48 + Alaska, from Milpitas) and three New England loops from Boston, built from east_data.py
and OSRM legs in /tmp/rtz/oseast.json (cached to east_osrm.json)."""
import json, os, copy, re
import east_data as ED, hikes as HK, seasons as SE

OS_FILE = "east_osrm.json"
if not os.path.exists(OS_FILE) and os.path.exists("/tmp/rtz/oseast.json"):
    import shutil; shutil.copy("/tmp/rtz/oseast.json", OS_FILE)
OS = json.load(open(OS_FILE))
HOME = (-121.90, 37.43)
BOSTON = ED.BOSTON
PACE = 0.8625

def _coords():
    raw = json.load(open("plans_raw.json")); c = {}
    for p in raw:
        for n, ll in p["stops"]: c.setdefault(n, tuple(ll))
    return c

def _find(to):
    import importlib, book
    for modname in ("plans_teton", "future_plans", "plans_jk", "plans_scrapes", "plans_sierra", "plans_rockies"):
        try: m = importlib.import_module(modname)
        except Exception: continue
        for p in getattr(m, "PLANS", []):
            for i, g in enumerate(p["legs"]):
                if isinstance(g, dict) and g.get("to") == to and g.get("camp"):
                    return g, book.BOOK.get((p["key"], i))
    return None, None

def _road(r):
    out = []
    for x in r.get("roads", []):
        x = re.sub(r"^(I|US|CA|SR|WY|CO|BC|AK|YT|AB|MN|MI|NY|NH|VT|ME|MA|RI|CT|PA|OH|IN|IL|WI|ND|SD|ID|MT|OR|WA|NV|AZ|NM|TX|OK|KS|NE|IA|MO|AR|LA|MS|AL|FL|GA|SC|NC|TN|KY|WV|VA|MD|DE|NJ) (\d+\w*)", r"\1-\2", x)
        if x and x not in out: out.append(x)
    return " → ".join(out[:5])

def _drive(r):
    h = r["s"] / 3600 * PACE; mi = r["m"] / 1609.34
    lo = round(h * 2) / 2; hi = lo + 0.5 if h - lo > 0.15 else lo
    t = f"{lo:g} hr" if lo == hi else f"{lo:g}–{hi:g} hr"
    return f"{t} · ~{int(round(mi, -1))} mi"

def _hk(lst):
    return [f"{n}, {mi:g} mi" if mi else n for (n, mi, ft, d, note) in lst]

def _hktuple(lst):
    return [(n, mi or None, ft or None, d, note, None, None) for (n, mi, ft, d, note) in lst]

NEW_HIKES, NEW_STOP_AREA, BOOK, EAT, LAB, PLANS = {}, {}, {}, {}, {}, []

def _make(key, stops, start_ll, start_name, legs_os, home_eat, home_way):
    C = _coords()
    out_stops, legs, d = [], [], 1
    prev = start_name
    for i, s in enumerate(stops):
        r = legs_os[i]
        if "reuse" in s:
            nm = s["reuse"]; ll = C[nm]; src, bk = _find(nm)
            camp, todo, hikes = (src["camp"], list(src["todo"]), list(src["hikes"])) if src else ("", [], [])
            note = s.get("note") or (src.get("note", "") if src else "")
            if bk is not None: BOOK[(key, i)] = copy.deepcopy(bk)
            else: BOOK[(key, i)] = []
        else:
            nm = s["name"]; ll = s["ll"]; camp, todo, hikes, note = s["camp"], s["todo"], _hk(s["hikes"]), s.get("note", "")
            BOOK[(key, i)] = list(s["book"])
            if s["area"] not in HK.HIKES and s["area"] not in NEW_HIKES:
                NEW_HIKES[s["area"]] = (nm, _hktuple(s["hikes"]))
            NEW_STOP_AREA[nm] = s["area"]
        n = s["n"]
        days = f"Days {d}–{d + n - 1}" if n > 1 else f"Day {d}"
        legs.append(dict(days=days, frm=prev, to=nm, drive=_drive(r), route=_road(r), way=s["way"], camp=camp, todo=todo, hikes=hikes, note=note))
        EAT[(key, i)] = list(s["eat"])
        out_stops.append((nm, tuple(ll)))
        prev = nm; d += n
    r = legs_os[len(stops)]
    legs.append(dict(days=f"Day {d}", frm=prev, to=start_name, drive=_drive(r), route=_road(r), way=home_way, camp="", todo=[], hikes=[], note=""))
    EAT[(key, len(stops))] = list(home_eat)
    LAB[key] = [("r", -10)] * len(stops)
    return out_stops, legs, d - 1

WAYFIX = {("NA", "Acadia"): "US-1 along the coast through Belfast, Bucksport and Ellsworth",
          ("NA", "White Mountains / Franconia Notch"): "US-2 west through Maine's western mountains, then the Kancamagus or Route 302",
          ("NB", "White Mountains / Franconia Notch"): "I-93 north through the Merrimack Valley to Franconia Notch",
          ("NB", "Stowe / Little River"): "I-93 to Littleton, then US-2 and I-89 to Waterbury",
          ("NC", "Cape Cod"): "Route 3 south to the Sagamore Bridge, then Route 6 down the Cape",
          ("NC", "Burlingame / Rhode Island shore"): "Route 6 and I-195 west past Providence, then US-1 along the shore",
          ("NC", "Hammonasset Beach"): "US-1 and I-95 west past Mystic and New London"}

def build():
    if PLANS: return
    L = OS["legs"]
    # every state
    st, legs, nights = _make("US", ED.US, HOME, "Home", L[:len(ED.US) + 1], ED.US_HOME_EAT, ED.US_HOME_WAY)
    states = sorted({s.get("st") for s in ED.US if s.get("st")} | {"CA", "NV", "WY", "MT", "WA", "OR"})
    PLANS.append(dict(key="US", name="Every state: Lower 48 and Alaska", group="big", color="#be123c",
        tag="An overnight in all 49 mainland states plus Alberta, BC and the Yukon, in one counterclockwise loop: Grand Canyon, the Gulf, the Smokies, Acadia, the Great Lakes, Yellowstone, Banff, the Alaska Highway, Denali and home down the coast",
        nights=f"{nights} nights", month="Early April to mid-September", chip="Book the big national parks 6 months out, in waves", warn=True,
        route=[HOME] + [s[1] for s in st] + [HOME], hl=[], stops=st, nat=True,
        why="A once-in-a-lifetime loop that touches all 48 contiguous states and Alaska with one drive over 7 hours (Pictured Rocks to the North Shore, about 7.5). It heads east through the desert Southwest in spring, along the Gulf and up the Atlantic, across the Great Lakes in early summer, through Yellowstone and Glacier, up the Icefields Parkway and the Alaska Highway to Denali and Kenai Fjords in midsummer, and home down the Cassiar Highway, the North Cascades and the Oregon coast. Two nights at most stops and three at the big parks (Grand Canyon, Moab, the Smokies, Cape Cod, Acadia, Yellowstone, Glacier, Banff, Denali and Seward). Bring passports for the Canada crossings.",
        forumTitle="From the van forums", forum=[
            "Cross-country van trips on the forums average 200–300 miles a day with rest days every few stops; plan laundry and van maintenance stops every two weeks (ProMaster Forum).",
            "Natchez Trace Parkway and the Blue Ridge Parkway are the favorite slow roads in the South; check Blue Ridge closures before you go (ProMaster Forum).",
            "Acadia: Blackwoods and Seawall fill fast; book the 60-day window and get a Cadillac Mountain sunrise vehicle permit (ProMaster Forum).",
            "Upper Peninsula and Lake Superior trip reports rate Pictured Rocks and the North Shore highly; bugs are bad in June (ProMaster Forum).",
            "Badlands' free Nomad View overlook outside the park is a favorite boondock; Black Hills campgrounds fill before the Sturgis rally in early August (iRV2).",
            "Alaska Highway: carry a spare tire and windshield chip repair; frost heaves in the Yukon are the roughest stretch; fuel up whenever you can (Expedition Portal).",
            "Canadian national parks need reservations in July; Jasper's town and some campgrounds are still rebuilding after the 2024 fire (ProMaster Forum, iRV2).",
        ], legs=legs))
    for k, v in ED.US[0:0]: pass
    # New England from Boston
    byname = {(s.get("reuse") or s["name"]): s for s in ED.US}
    off = len(ED.US) + 1
    for Lp in ED.NE:
        stops = []
        for j, s in enumerate(Lp["stops"]):
            nm0 = s if isinstance(s, str) else s["name"]
            s = copy.deepcopy(byname[s]) if isinstance(s, str) else copy.deepcopy(s)
            s["n"] = Lp["nights"][j]
            if (Lp["key"], nm0) in WAYFIX: s["way"] = WAYFIX[(Lp["key"], nm0)]
            stops.append(s)
        # first-leg food/way from Boston for borrowed stops
        if isinstance(Lp["stops"][0], str):
            stops[0]["eat"] = ["Boston: grab lunch to go", stops[0]["eat"][-1]]
        n = len(stops)
        st, legs, nights = _make(Lp["key"], stops, BOSTON, "Boston", L[off:off + n + 1], ["Lunch on the way back into Boston"], "Back into Boston")
        off += n + 1
        PLANS.append(dict(key=Lp["key"], name=Lp["name"], group="east", color=Lp["color"], tag=Lp["tag"],
            nights=f"{nights} nights", month=Lp["month"], chip="Starts and ends in Boston", warn=False,
            route=[BOSTON] + [s[1] for s in st] + [BOSTON], hl=["Maine", "New Hampshire", "Vermont", "Massachusetts", "Rhode Island", "Connecticut", "New York"],
            stops=st, nat=True, home=BOSTON, homeName="Boston",
            why=f"A New England loop that starts and ends in Boston (fly in and rent a van, or start here on the every-state trip). {Lp['tag']}.",
            forumTitle="From the van forums", forum=[
                "Acadia: book Blackwoods or Seawall the day the 60-day window opens; ride the free Island Explorer bus to skip parking (ProMaster Forum).",
                "Vermont in spring and fall: state park campgrounds close mid-October; peak color is late September to mid-October and books early (ProMaster Forum).",
                "Coastal Maine trip reports favor Camden Hills and the Schoodic side of Acadia for fewer crowds (ProMaster Forum)."],
            legs=legs))
    assert off == len(L), (off, len(L))

SEASON = {
 "US": {"spring": (2, "Start here: leave in early April so the desert and the South are mild and you reach Alaska in midsummer."),
        "june": (1, "Too late to start; you'd reach Alaska in the fall."), "summer": (0, "Too late to start."), "fall": (0, "Too late to start: the Alaska Highway sees snow by late September.")},
 "NA": {"spring": (1, "Cool and quiet; Acadia's campgrounds open in May."), "june": (2, "Good, but black flies in early June."), "summer": (3, "Best: warm days, every campground open."), "fall": (3, "Best for color through mid-October.")},
 "NB": {"spring": (1, "Mud season until late May."), "june": (2, "Green and quiet."), "summer": (3, "Great: lake swimming and mountain trails."), "fall": (3, "Best: peak color late September to mid-October.")},
 "NC": {"spring": (1, "Chilly ocean; campgrounds open in May."), "june": (3, "Great before the crowds."), "summer": (3, "Best beach weather; book early."), "fall": (2, "September is warm and quiet.")},
}
TOWNS = [("Boston", -71.06, 42.36), ("New York", -74.0, 40.71), ("Chicago", -87.63, 41.88), ("Atlanta", -84.39, 33.75),
         ("Denver", -104.99, 39.74), ("Dallas", -96.8, 32.78), ("New Orleans", -90.07, 29.95), ("Minneapolis", -93.27, 44.98),
         ("Anchorage", -149.9, 61.22), ("Fairbanks", -147.72, 64.84), ("Calgary", -114.07, 51.05), ("Washington, DC", -77.04, 38.9)]

AREA_BY_STATE = {}
for st_ in "AZ UT CO NM TX OK KS NE".split(): AREA_BY_STATE[st_] = "Southwest and the Plains"
for st_ in "IA MO AR LA MS AL FL GA SC NC TN KY WV VA".split(): AREA_BY_STATE[st_] = "The South and Appalachians"
for st_ in "MD DE NJ CT RI MA ME NH VT NY PA".split(): AREA_BY_STATE[st_] = "Mid-Atlantic and New England"
for st_ in "OH IN IL WI MI MN ND SD".split(): AREA_BY_STATE[st_] = "Great Lakes and Northern Plains"
for st_ in "WY ID".split(): AREA_BY_STATE[st_] = "Idaho, Montana and Wyoming"
for st_ in "AB BC YT AK".split(): AREA_BY_STATE[st_] = "Canada and Alaska"
NEW_AREAS = ["Southwest and the Plains", "The South and Appalachians", "Mid-Atlantic and New England", "Great Lakes and Northern Plains", "Canada and Alaska"]

def camp_areas():
    out = {}
    for s in ED.US:
        if "reuse" not in s: out[s["name"]] = AREA_BY_STATE[s["st"]]
    for Lp in ED.NE:
        for s in Lp["stops"]:
            if isinstance(s, dict): out[s["name"]] = AREA_BY_STATE[s["st"]]
    return out

def install():
    import book
    build()
    HK.HIKES.update(NEW_HIKES); HK.STOP_AREA.update(NEW_STOP_AREA); SE.SEASON.update(SEASON)
    for k, v in BOOK.items(): book.BOOK[k] = v
