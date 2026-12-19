"""Preferred ("best") campsites per campground, from camper reviews (mostly Outdoorithm's review summaries,
plus Hikespeak, The Dyrt, Campendium, Islands.com and californiasbestbeaches.com). Checked December 2026.

Each entry: sites = list of site labels as campers name them (matched to the booking system's site names by
letters + number, leading zeros ignored); loops = whole loops that count as preferred; fac = for
ReserveCalifornia parks, the facility ids the site numbers belong to; why = one short line.
"""
PREF = {
 # ---- Bay Area / Santa Cruz
 "rc:652": dict(sites=["48", "16"], why="Bluff-edge ocean views, reviewers' picks"),
 "rc:655": dict(sites=["2", "10", "12", "14", "23", "24", "33", "35", "42", "78", "103"], why="Most-recommended sites in reviews"),
 "rc:685": dict(sites=["73", "75", "76", "78", "79", "82", "87", "88", "1", "2", "3", "7", "14", "31", "35", "57", "59", "91", "92", "96"],
                why="73–88 are the premium bluff-edge ocean-view sites"),
 # ---- Big Sur / Central Coast
 "rg:233116": dict(sites=["9", "11", "15", "17", "19", "21", "22", "7", "8", "4"], why="On the bluff edge with open ocean views"),
 "rc:690": dict(sites=["174", "175", "116", "10"] + [str(n) for n in range(171, 190)], why="174/175 premium riverfront; 116 by the gorge; 10 deep forest; 171–189 on the river"),
 "rc:666": dict(sites=["1", "2", "3"], fac=[1130], why="Beach sites (ocean camp allows vans up to 24 ft)"),
 "rc:713": dict(sites=["1", "27"], fac=[789], why="Views and near showers"),
 "rg:231959": dict(sites=["13", "23", "33"], why="Best per reviews (avoid 6–8)"),
 "rc:679": dict(sites=["18", "44", "10", "16", "25", "27", "30", "39", "40", "50"], why="18 private under trees; 44 views; rest well reviewed"),
 "rc:680": dict(sites=[str(n) for n in range(118, 135)] + ["30", "61", "63", "64", "66", "71", "78", "82", "83", "84", "87", "88", "92", "94", "96", "101", "102", "106", "110", "113", "114"],
                why="The 118–134 loop is the campers' favorite"),
 "rc:691": dict(sites=["72", "8", "14", "17", "20", "26", "28", "40", "45", "50", "53", "56", "63", "68", "73", "79", "81"], fac=[616, 618],
                why="Oceano: 72 most private; others well reviewed"),
 # ---- North Coast
 "rc:703": dict(sites=["6", "7", "9", "12", "17"], fac=[648], why="Best Gerstle Cove (ocean-side) sites"),
 "rc:718": dict(sites=["65", "87", "89"], fac=[2061], why="Bodega Dunes: 65 water views; 87/89 secluded under cypress",
                extra=[dict(sites=["3", "7", "10"], fac=[706], why="Wright's Beach: 3 wind-sheltered, 7 coast view, 10 private oceanfront")]),
 "rc:657": dict(sites=["5", "9", "14", "19", "25", "26", "28", "37", "53"], fac=[509], why="Burlington: most-recommended sites"),
 "rc:668": dict(sites=["22", "30", "43", "45", "64", "65", "66", "68", "92", "88", "91"], why="Consistently praised; 88/91/92 private near the beach path"),
 "rc:701": dict(sites=["2", "5", "12", "13", "17", "25", "26", "27", "28"], why="Camper recommendations"),
 "rc:731": dict(sites=["30", "60", "64"], why="Best per reviews (avoid 66–69)"),
 "rc:660": dict(sites=["50", "52"], why="Best per reviews"),
 # ---- Shasta / Lassen
 "rg:255119": dict(sites=["15-16"], why="Best per reviews"),
 "rg:234156": dict(sites=["A27", "A38"], why="Loop A, best for vans"),
 "rg:234039": dict(sites=["B38", "A35"], why="Roomy and flat, near flush toilets"),
 # ---- Tahoe / Carson Pass / Lakes Basin
 "rc:640": dict(sites=["18", "19", "118", "145", "83", "8", "84", "87", "99", "122", "147"], why="Most private; 83 by the creek"),
 "rc:641": dict(sites=["22", "1", "7", "9"], fac=[786, 472], why="22 big and private; 1 shaded; 7 tucked away"),
 "rg:232769": dict(sites=["74", "75", "162", "184"], why="74/75 by the lake trailheads; 162/184 roomy meadow-facing"),
 "rg:232185": dict(sites=["16", "2", "4"], why="16 most praised; 2 and 4 level"),
 "rg:232070": dict(sites=["29", "5", "10"], why="29 the best (often held); 5 and 10 lake views"),
 "rg:234539": dict(sites=["5", "20"], why="Best per reviews"),
 "rg:234540": dict(sites=["33"] + [str(n) for n in range(22, 31)], why="33 big and secluded; 20s roomier"),
 # ---- Yosemite / passes
 "rg:232447": dict(sites=["182", "9", "225"], why="182 roomy and secluded; 9 North Dome view; 225 by Happy Isles and the creek"),
 "rg:232450": dict(sites=["18", "36"], why="18 on the Merced with Half Dome view; 36 sunny"),
 "rg:232449": dict(sites=["111", "113", "109"], why="River, shade and views"),
  "rg:232446": dict(sites=["31", "37", "64"], why="Loop C by the river"),
  "rg:232452": dict(sites=["523"], why="Spacious with some shade"),
 "rg:232254": dict(sites=["D17", "D30"], loops=["D"], why="Loop D is the favorite"),
 "rg:10005253": dict(sites=["25"], why="Best per reviews"),
 # ---- Eastern Sierra
 "rg:232058": dict(sites=["3", "10"], why="3 secluded; 10 closest to Robinson Creek"),
 "rg:232090": dict(sites=["32", "35", "36", "30"], why="Closest to Robinson Creek"),
 "rg:232069": dict(sites=["38", "43"], why="38 by the creek; 43 wide Whitney views"),
 "rg:232123": dict(sites=["39", "12"], why="39 secluded and spacious; 12 shady"),
 "rg:234311": dict(sites=["6", "57"], why="Views and privacy"),
 "rg:232269": dict(sites=[], loops=["BEAR"], why="Bear Loop has the best lake views"),
 "rg:233807": dict(sites=["8"], why="Right by the creek"),
 # ---- Sequoia / Kings / Kern
 "rg:232461": dict(sites=["125", "126", "132"], why="Along the Marble Fork, more privacy"),
 "rg:253917": dict(sites=["14", "19", "29", "55"], why="River or meadow, more privacy"),
 "rg:10044765": dict(sites=["11", "59", "98", "16"], why="By the river, cooler, views"),
 "rg:10124502": dict(sites=["23", "104"], why="23 private; 104 by the meadow"),
 # ---- Deserts
 "rc:2": dict(sites=["104", "107", "116", "47", "49", "50", "51", "52", "66", "68", "70", "71", "73", "75", "77", "79", "81", "83", "85", "87", "103", "105", "108", "109", "112", "113", "117"],
              why="104/107/116 have stone ramadas; the rest well reviewed"),
 "rg:272300": dict(sites=["6", "39", "84", "121"], why="6 private with shade; 39 by a big rock; 121 views"),
 "rg:232472": dict(sites=["12", "30", "42"], why="Privacy among the rock formations"),
 "rg:232473": dict(sites=["80", "45", "99"], why="80 big and secluded; 45/99 Joshua-tree views"),
 # ---- Oregon / Washington
 "rg:10337002": dict(sites=["F14", "G20"], loops=["F", "G"], why="Loops F and G are quieter and scenic"),
 "rg:259084": dict(sites=["83", "89"], why="Lake views, more space (80s)"),
 "rg:232466": dict(sites=["E22", "B35"], why="E22 Rainier view; B35 spacious and private"),
 "rg:232465": dict(sites=["A44", "D6"], why="A44 secluded; D6 by the water"),
 "rg:246855": dict(sites=["36", "9", "28", "5"], why="36 secluded; 9 private swim spot; 28 shady by the creek"),
 "rg:255201": dict(sites=["79"], why="Lakefront"),
 # ---- Nevada / Utah
 "rg:234058": dict(sites=["103", "106"], loops=["C", "D"], why="Loops C and D quieter, near trails"),
 "rg:234079": dict(sites=["B262", "C282"], why="Corner sites"),
 "rg:272245": dict(sites=["65", "71", "29", "30"], loops=["C"], why="Roomy Loop C; 29/30 by the Fremont River"),
 "rg:232445": dict(sites=[], loops=["F", "D", "B"], why="Loop F shade, D privacy, B riverside"),
 "rg:10101362": dict(sites=["3"], why="Private, by the creek"),
 "rg:10101374": dict(sites=["21", "20", "24"], why="Secluded, creek on both sides"),
 "rg:10354639": dict(sites=["15", "16", "37"], why="15/16 creek and privacy; 37 level pull-through"),
 "rg:232112": dict(sites=["31", "33"], why="31 by the creek; 33 trail access"),
 # ---- Idaho / Montana / Wyoming
 "rg:10400226": dict(sites=["B33", "I168", "D84"], why="Reviewers' favorites"),
 "rg:248586": dict(sites=["12", "29", "38"], why="12 roomy; 38 high with lava views"),
 "rg:241802": dict(sites=["6", "7", "10", "15"], why="6/7 river and privacy"),
 "rg:232493": dict(sites=["D161", "C107"], why="Recommended"),
 "rg:247661": dict(sites=["179", "359"], why="Near the river"),

 # ---- Oregon (added Dec 12 2026; reviews from Hipcamp, Wheeling It, Wanderlog, Campendium and Recreation.gov site details)
 "x:Harris Beach / Brookings": dict(sites=[f"A{n}" for n in range(10, 25, 2)] + ["A25", "C1"], why="Loop A ocean-view sites (A20, A24 and A25 are the standouts); C1 also has a view"),
 "rg:231980": dict(sites=[f"C{n}" for n in range(6, 12)] + ["G8"], loops=["M"], why="C6–C11 are a reviewer's top lake-view pick; M loop is lakeside and partly shaded; G8 looks across to Mount Bailey"),
 "rg:232831": dict(sites=["4", "9"], why="Lakefront sites; most others see the lake only partly. Sites 58–64 sit apart by the dam"),
}

import re

def norm(label):
    """'Site: 019', '019: HIKE-IN', 'A050' -> '19', '19', 'A50'."""
    t = str(label).upper().strip()
    t = re.sub(r"^SITE\s*:?\s*", "", t).split(":")[0]
    t = re.sub(r"[^A-Z0-9]", "", t)
    m = re.match(r"^([A-Z]*)0*(\d+)([A-Z]*)$", t)
    return (m.group(1) + m.group(2) + m.group(3)) if m else t

def compact():
    """Per campground: {"s": normalized site labels, "l": loop words, "f": facility ids, "w": why} for the checker."""
    out = {}
    for k, v in PREF.items():
        groups = [v] + v.get("extra", [])
        out[k] = [dict(s=[norm(x) for x in g.get("sites", [])], l=g.get("loops", []), f=g.get("fac", []), w=g["why"]) for g in groups]
    return out
