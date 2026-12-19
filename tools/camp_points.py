"""Compact files for drawing every campground on the Build a route map.

data/camps/pts.json  {"st": [state codes], "n": [rows per state], "p": [lonE3, latE3, code, ...]}
                     one triple per row, in each state file's own order (so point i of a state is row i of data/camps/<ST>.json).
                     code = type index * 256 + amenity bits * 4 + 2 * on-a-Loops-trip + top pick
data/camps/top.json  the top-pick rows (not on a Loops trip) with their state and code appended (r[20], r[21]), forum tips cut to one,
                     for the "more top picks" list.

Type letters (TYPES): N national park, F national forest, B BLM, A Army Corps and other federal, S state park,
L county or city, P private or RV park, D dispersed or primitive, G group, scout and church camps, U other. The same rules are in views_snippet.html (campType).
Run by tools/score_camps.py at the end of every refresh; also runnable alone: python tools/camp_points.py
"""
import json, os, re, sys

TYPES = "NFBASLPDGU"
AMEN = "sewdr0"          # showers, hookups, water, dump station, reservations, free

NP = re.compile(r"national park|\bnps\b|park service|parks service|national monument|national seashore|national lakeshore|national recreation area|national preserve|national historical")
NF = re.compile(r"forest|usfs|usda")
BLM = re.compile(r"bureau of land|\bblm\b")
FED = re.compile(r"corps|usace|reclamation|fish and wildlife|\btva\b|federal|u\.?s\.? army|air force|navy")
PRIV = re.compile(r"\bkoa\b|rv park|rv resort|\bresort\b|thousand trails|jellystone|good sam|encore|sun outdoors|campground & rv|campground and rv|mobile home|rv village|rv campground")
STATE = re.compile(r"state park|state recreation|state beach|\bsp\b|\bsra\b|state forest|state campground|provincial park")
DISP = re.compile(r"dispersed|primitive|boondock|free camp|undeveloped|walk-in only|backcountry")
GROUP = re.compile(r"scout|\bbsa\b|church|bible|christian|baptist|methodist|lutheran|catholic|presbyterian|\bymca\b|\bywca\b|\b4-h\b|youth|ministr|retreat|\bcouncil\b|\blds\b|conference center|summer camp")
LOCAL = re.compile(r"county|city of|\bcity\b|regional park|municipal|township|borough|town park")


def ctype(kind, op, name, flags=""):
    o, n = (op or "").lower(), (name or "").lower(); t = o + " " + n
    if kind == "S": return "S"
    if kind == "L": return "L"
    if kind == "P": return "P"
    if DISP.search(t): return "D"
    if kind == "U" and (GROUP.search(t) or "g" in (flags or "")): return "G"
    if kind == "F" or kind == "U":
        if o:      # who runs it beats what it is called (a BLM "national monument" is BLM land)
            if BLM.search(o): return "B"
            if NP.search(o): return "N"
            if NF.search(o) and not STATE.search(o): return "F"
            if FED.search(o): return "A"
        if BLM.search(n): return "B"
        if NP.search(n): return "N"
        if NF.search(n) and not STATE.search(n): return "F"
        if FED.search(n): return "A"
        if kind == "F": return "A"
    if PRIV.search(t): return "P"
    if STATE.search(t): return "S"
    if LOCAL.search(t): return "L"
    return "U"


def is_top(r):
    b = r[11] or ""
    return "L" not in b and ((r[10] or 0) >= 35 or "F" in b)


def write(data):
    d = os.path.join(data, "camps")
    sts = sorted(f[:2] for f in os.listdir(d) if re.fullmatch(r"[A-Z]{2}\.json", f))
    out = {"st": [], "n": [], "p": []}; top = []
    for st in sts:
        rows = json.load(open(os.path.join(d, st + ".json")))
        out["st"].append(st); out["n"].append(len(rows))
        for r in rows:
            am = sum(1 << i for i, c in enumerate(AMEN) if c in (r[4] or ""))
            code = TYPES.index(ctype(r[3], r[9], r[0], r[4])) * 256 + am * 4 + (2 if "L" in (r[11] or "") else 0) + (1 if is_top(r) else 0)
            out["p"] += [round(r[2] * 1000), round(r[1] * 1000), code]
            if is_top(r):
                q = list(r); q[12] = (q[12] or [])[:1]; top.append(q + [st, code])
    json.dump(out, open(os.path.join(d, "pts.json"), "w"), separators=(",", ":"))
    json.dump(top, open(os.path.join(d, "top.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    return len(out["p"]) // 3, len(top)


if __name__ == "__main__":
    print(write(sys.argv[1] if len(sys.argv) > 1 else "data"))
