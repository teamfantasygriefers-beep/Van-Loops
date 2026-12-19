"""Rank the nationwide campgrounds so the best ones come first.

Inputs (all in data/): camps/<ST>.json (OpenStreetMap, from osm_camps.py), kb_bullets.json (paraphrased forum
findings with their region, from the project knowledge base), loops_camps.json (campgrounds on Loops trips),
national_parks.json. Adds to each campground record:
  r[10] score 0-100, r[11] badges ("L" on a Loops trip, "B" best sites known, "F" forum favorite, "N" near a
  national park), r[12] up to 3 forum tips [text, year, forum, url], r[13] nearest national park name (if <= 40 mi),
  r[14] Loops camp page slug (if on a trip), r[15..18] Recreation.gov id / max vehicle ft / fit histogram / sites,
  r[19] access road code "2WD" / "HC" / "4x4" or None (from data/access/<ST>.json, written by tools/access_roads.py)
Run: python tools/score_camps.py  (also run by the nationwide refresh workflow after each fetch)."""
import difflib, json, math, os, re, sys

DATA = "data"
REGION = {"CA": "California", "WA": "Pacific Northwest", "OR": "Pacific Northwest", "NV": "Great Basin", "AZ": "Desert Southwest", "NM": "Desert Southwest", "UT": "Utah", "HI": "Hawaii"}
for s in "ID MT WY CO ND SD NE KS".split(): REGION[s] = "Rockies"
for s in "TX OK AR LA MS".split(): REGION[s] = "South Central"
for s in "MN WI MI IL IN IA MO OH".split(): REGION[s] = "Great Lakes"
for s in "TN NC SC GA AL FL".split(): REGION[s] = "Southeast"
for s in "NY PA NJ MD DE VA WV KY DC".split(): REGION[s] = "Mid-Atlantic"
for s in "ME NH VT MA CT RI".split(): REGION[s] = "New England"
REGION["AK"] = "Alaska"
EXTRA = {"UT": ["Desert Southwest"], "AZ": ["Utah"], "NM": ["Utah"], "CO": ["Utah"], "ID": ["Pacific Northwest"], "OH": ["Mid-Atlantic"], "KY": ["Southeast"]}

SUFFIX = re.compile(r"\b(?:campgrounds?|campsites?|camping area|camp(?:ing)?|cg|rv park|rv resort|rv campground|recreation area|state recreation area|"
                    r"state park|state beach|county park|regional park|park|group|family|loop|area|and|&|the|day use|rv|resort|sites?)\b", re.I)
GENERIC = set("""lake river creek pine pines oak oaks cedar cedars cottonwood cottonwoods willow willows aspen aspens sunset sunrise riverside lakeside
lakeview lake view spring springs big little north south east west upper lower main forest meadow meadows valley canyon point beach bay island
falls rock rocks hill hills ridge mountain mountains view vista trail trails fork forks bridge mill station county city state national
juniper pinecrest fir firs spruce birch maple elk deer bear eagle hawk bluff bluffs flat flats prairie desert cove harbor shady grove
rim ocean views dispersed rocky black white green blue red golden silver hot cold crystal buffalo christmas dunes sand camper camping primitive
vista san santa los las del de la el sierra mesa rio grande pacific coast country lakes rivers creeks pass gap gulch wash hollow""".split())
POS = re.compile(r"\b(best|favou?rite|great|beautiful|gorgeous|stunning|quiet|peaceful|lovely|excellent|recommend\w*|superb|gem|spectacular|loved?|"
                 r"wonderful|perfect|clean|shady|shaded|lakefront|lakeside|riverside|ocean[- ]view|views?|praised|top pick|highlight)\b", re.I)
NEG = re.compile(r"\b(avoid|crowded|noisy|dirty|rowdy|trashy|loud|cramped|packed|disappoint\w*|unsafe|run[- ]down|filthy|overpriced|skip it|terrible|awful)\b", re.I)

CHAIN = re.compile(r"thousand trails|\\bkoa\\b|kampgrounds of america|jellystone|yogi bear|encore|sun outdoors|sun rv|good sam|rv resorts? of america|holiday rambler|escapees|elks lodge|moose lodge|walmart|cracker barrel|harvest host", re.I)
def mi(a, b, c, d): return math.hypot((c - a) * 69.17 * math.cos(math.radians(b)), (d - b) * 69.0)
def core(n):
    c = SUFFIX.sub(" ", n.lower()); c = re.sub(r"[^a-z0-9' ]+", " ", c); return re.sub(r"\s+", " ", c).strip()
STATENAMES = set("alabama alaska arizona arkansas california colorado connecticut delaware florida georgia hawaii idaho illinois indiana iowa kansas kentucky louisiana maine maryland massachusetts michigan minnesota mississippi missouri montana nebraska nevada ohio oklahoma oregon pennsylvania tennessee texas utah vermont virginia washington wisconsin wyoming".split())
PLACEISH = set()
def specific(c):
    w = c.split()
    if not w or c in PLACEISH or any(x in STATENAMES for x in w): return False
    if len(w) == 1: return len(w[0]) >= 6 and w[0] not in GENERIC
    return not all(x in GENERIC for x in w) and len(c) >= 7

def merge_ridb(st, rows):
    """Attach Recreation.gov facilities (data/ridb/<ST>.json) to matching campgrounds; add ones OpenStreetMap lacks.
    Returns {id(row): [recgov_id, max_vehicle_ft, fit_hist, n_sites]}."""
    p = f"{DATA}/ridb/{st}.json"
    if not os.path.exists(p): return {}
    extra = {}
    for f in json.load(open(p)):
        fid, name, lat, lon, ag, res, n, mx, hist, url, _ = f
        fc = core(name); best, bd = None, 9e9
        for r in rows:
            d = mi(lon, lat, r[2], r[1])
            if d > 2.5: continue
            rc = core(r[0])
            same = fc and rc and (fc == rc or (len(fc) > 4 and (fc in rc or rc in fc)))
            close = fc and rc and r[3] != "P" and difflib.SequenceMatcher(None, fc.replace(" ", ""), rc.replace(" ", "")).ratio() >= 0.8
            if (same and d < bd) or (close and d < 0.5 and d < bd and not best): best, bd = r, d
        if best is None:
            best = [name, lat, lon, "F", "", url, mx, str(n or ""), "R" + str(fid), ag]; rows.append(best)
        else:
            best[3] = "F"
            if not best[9] and ag: best[9] = ag
            if not best[5]: best[5] = url
            if mx and not best[6]: best[6] = mx
        if res and "r" not in best[4]: best[4] += "r"
        extra[id(best)] = [str(fid), mx, hist, n]
    return extra

def main():
    kb = json.load(open(f"{DATA}/kb_bullets.json"))           # [[section, text, year, forum, url], ...]
    byreg = {}
    for b in kb: byreg.setdefault(b[0], []).append(b)
    loops = json.load(open(f"{DATA}/loops_camps.json"))       # [[name, lon, lat, best(0/1), slug, state], ...]
    nps = json.load(open(f"{DATA}/national_parks.json"))      # [[short name, lon, lat], ...]
    PLACEISH.update(n[0].lower() for n in nps)
    idx = json.load(open(f"{DATA}/camps/index.json"))
    spots = {}
    for st in [k for k in idx if len(k) == 2]:
        p = f"{DATA}/camps/{st}.json"
        if os.path.exists(p):
            for r in json.load(open(p)): spots.setdefault(core(r[0]), []).append((r[2], r[1]))
    ambiguous = {k for k, v in spots.items() if len(v) > 1 and any(mi(a[0], a[1], b[0], b[1]) > 10 for a in v for b in v)}
    ridb_states = [f[:2] for f in os.listdir(f"{DATA}/ridb") if re.fullmatch(r"[A-Z]{2}\.json", f)] if os.path.isdir(f"{DATA}/ridb") else []
    for st in sorted({k for k in idx if len(k) == 2} | {k for k in ridb_states if k.isupper() and len(k) == 2}):
        p = f"{DATA}/camps/{st}.json"
        rows = [r for r in json.load(open(p)) if not str(r[8]).startswith("R")] if os.path.exists(p) else []   # drop last run's Recreation.gov-only rows
        for r in rows: r[:] = r[:10]
        rid = merge_ridb(st, rows)
        ap = f"{DATA}/access/{st}.json"
        acc = json.load(open(ap)) if os.path.exists(ap) else {}          # {osm_ref or name: [code, source]}
        regs = [REGION.get(st, "")] + EXTRA.get(st, [])
        pool = [b for r in regs if r for sec, bl in byreg.items() if sec.startswith(r) for b in bl]
        low = [(b, b[1].lower()) for b in pool]
        for r in rows:
            name, lat, lon, kind, flags = r[0], r[1], r[2], r[3], r[4]
            c = core(name); s = 0; badges = ""; tips = []
            # 1. on a Loops trip (same core name within 30 mi of a trip stop)
            slug = ""
            for L in loops:
                if mi(lon, lat, L[1], L[2]) < 30 and c and (c == core(L[0]) or (specific(c) and c in core(L[0])) or (specific(core(L[0])) and core(L[0]) in c)):
                    s += 40 + (10 if L[3] else 0); badges += "L" + ("B" if L[3] else ""); slug = L[4]; break
            # 2. forum mentions in this state's region (full name, or a specific core name followed by a campground word)
            if specific(c) and c not in ambiguous and not CHAIN.search(name):
                pat = re.compile(r"(?<![a-z])" + re.escape(c) + r"(?:'s)?\s+(?:campgrounds?|camp\b|cg\b|campsites?|rv park|state park|sp\b|state beach|state recreation area|sra\b|county park|recreation area|lake campground|resort)", re.I)
                full = re.compile(r"(?<![a-z])" + re.escape(name.lower()) + r"(?![a-z])")
                bare = re.compile(r"(?:camp|site|loop|campground|camped|camping|rv park)[^.;]{0,60}(?<![a-z])" + re.escape(c) + r"(?![a-z])|(?<![a-z])" + re.escape(c) + r"(?![a-z])[^.;]{0,60}(?:camp|site|loop|campground|camped|camping)") if len(c.split()) >= 2 and len(c) >= 9 and kind != "P" else None
                hits = [b for b, t in low if full.search(t) or pat.search(t) or (bare and bare.search(t))]
                if hits:
                    seen = set(); uniq = []
                    for b in hits:
                        if b[4] not in seen: seen.add(b[4]); uniq.append(b)
                    pos = sum(len(POS.findall(b[1])) > 0 for b in uniq); neg = sum(len(NEG.findall(b[1])) > 0 for b in uniq)
                    s += min(30, 10 * math.log2(1 + len(uniq))) + min(15, 5 * pos) - min(15, 5 * neg)
                    if len(uniq) >= 2 and pos > neg: badges += "F"
                    uniq.sort(key=lambda b: (-(len(POS.findall(b[1])) - len(NEG.findall(b[1]))), -b[2]))
                    tips = [[b[1][:280], b[2], b[3], b[4]] for b in uniq[:3]]
            # 3. near a national park
            near = min(nps, key=lambda n: mi(lon, lat, n[1], n[2])); d = mi(lon, lat, near[1], near[2])
            npn = near[0] if d <= 25 else ""
            if d <= 15: s += 10; badges += "N"
            elif d <= 40: s += 5
            # 4. public land and a well-described listing
            if kind in "FS": s += 5
            if "r" in flags or r[5]: s += 3
            if "w" in flags or "t" in flags: s += 2
            if name.startswith("Campsite ("): s -= 10
            r += [max(0, min(100, round(s))), badges, tips, npn, slug] + rid.get(id(r), [None, None, None, None])
            r.append((acc.get(str(r[8])) or acc.get(r[0]) or [None])[0])   # r[19] access road
        json.dump(rows, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
        top = sum(1 for r in rows if r[10] >= 35)
        e = idx.setdefault(st, {})                 # a state with only Recreation.gov data so far has no "at": the OpenStreetMap fetch still treats it as missing
        e.update(n=len(rows), top=top, kinds={k: sum(1 for r in rows if r[3] == k) for k in "FSLPU"},
                 bb=[min(r[2] for r in rows), min(r[1] for r in rows), max(r[2] for r in rows), max(r[1] for r in rows)] if rows else None)
        if "_meta" in idx: idx["_meta"]["total"] = sum(v["n"] for k, v in idx.items() if len(k) == 2)
        print(st, len(rows), "top picks", top, "forum-matched", sum(1 for r in rows if r[12]), "on trips", sum(1 for r in rows if "L" in r[11]))
    json.dump(idx, open(f"{DATA}/camps/index.json", "w"), indent=1)
    # compact files for the Build a route map (every campground as a dot, top picks with names)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import camp_points
    print("route-map points, top picks:", camp_points.write(DATA))

if __name__ == "__main__":
    main()
