# Snap geocoded must-sees / food stops (and history stops) onto each leg's road line.
# In: wp_legs.json (legs with lon/lat lines), wp_queries.json (queries), geo_res.json (Photon hits per query)
# Out: wp.json  {"KEY|L": [[kind, idx, lon, lat, frac, offMi, name], ...]}  kind: s=must see, e=food, h=history
import json, math, sys, re
# refresh wp_legs.json from the built site when trips change; queries carry a 'key' (PLAN|leg) so trip order doesn't matter
legs = json.load(open('wp_legs.json')); Q = json.load(open('wp_queries.json')); R = json.load(open('geo_res.json'))
HI = json.load(open('history.json'))
KX = math.cos(math.radians(38.5))
def snap(line, lon, lat):
    k = math.cos(math.radians(lat)); P = [((x - lon) * 111.32 * k, (y - lat) * 110.57) for x, y in line]
    cum = [0.0]
    for a, b in zip(P, P[1:]): cum.append(cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    best = (1e9, 0)
    for i, (a, b) in enumerate(zip(P, P[1:])):
        dx, dy = b[0] - a[0], b[1] - a[1]; L2 = dx * dx + dy * dy
        t = 0 if L2 == 0 else max(0, min(1, -(a[0] * dx + a[1] * dy) / L2))
        d = math.hypot(a[0] + t * dx, a[1] + t * dy)
        if d < best[0]: best = (d, cum[i] + t * math.sqrt(L2))
    tot = cum[-1] or 1
    return best[0], best[1] / tot
BYK = {f"{l['k']}|{l['L']}": l for l in legs}
out = {}; stats = {'s': [0, 0], 'e': [0, 0], 'h': [0, 0]}
for q, r in zip(Q, R):
    lg = BYK.get(q['key']) if q.get('key') else legs[q['li']]
    if not lg: continue
    key = f"{lg['k']}|{lg['L']}"; stats[q['t']][1] += 1
    if not r: continue
    if re.match(r'(monday|tuesday|wednesday|thursday|friday|saturday|sunday|weekend|morning|afternoon|evening|leave|avoid)\b', q['c'][r[0]], re.I): continue
    lon, lat = r[1], r[2]; d, f = snap(lg['ll'], lon, lat)
    lim = 45 if q['t'] == 's' else 20
    if d > lim: continue
    stats[q['t']][0] += 1
    out.setdefault(key, []).append([q['t'], q['i'], lon, lat, round(f, 3), round(d * 0.621, 1), q['c'][r[0]]])
# hand-checked lookups for items the first pass missed
import os as _o
if _o.path.exists('fix_geo.json'):
    byk = {f"{l['k']}|{l['L']}": l for l in legs}
    for key, t, i, lon, lat, nm in json.load(open('fix_geo.json')):
        if any(x[0] == t and x[1] == i for x in out.get(key, [])) or key not in byk: continue
        d, f = snap(byk[key]['ll'], lon, lat)
        if d > (60 if t == 's' else 35): print('  far', key, nm, round(d)); continue
        stats[t][0] += 1; out.setdefault(key, []).append([t, i, lon, lat, round(f, 3), round(d * 0.621, 1), nm])
for lg in legs:
    key = f"{lg['k']}|{lg['L']}"
    for i in HI['W'].get(key, []):
        t = HI['T'][i]; stats['h'][1] += 1
        if t[4] is None: continue
        d, f = snap(lg['ll'], t[4], t[5])
        if d > 45: continue
        stats['h'][0] += 1
        out.setdefault(key, []).append(['h', i, t[4], t[5], round(f, 3), round(d * 0.621, 1), t[0]])
# MICHELIN (m) and critics' picks (c): exact restaurant spots from rest_geo.json (same order as michelin.json T, then reviewers.json T)
import os
if os.path.exists('rest_geo.json'):
    MI = json.load(open('michelin.json')); RV = json.load(open('reviewers.json')); RG = json.load(open('rest_geo.json'))
    nM = len(MI['T']); pos = lambda k, i: RG[i if k == 'm' else nM + i]
    bylast = {}
    for lg in legs: bylast.setdefault(lg['to'], []).append(lg)
    for k, src in (('m', MI), ('c', RV)):
        for key, ids in src['WAY'].items():
            lg = next((l for l in legs if f"{l['k']}|{l['L']}" == key), None)
            if not lg: continue
            for i in ids:
                g = pos(k, i)
                if g[2] is None: continue
                d, f = snap(lg['ll'], g[2], g[3])
                if d > 30: continue
                stats.setdefault(k, [0, 0]); stats[k][0] += 1
                out.setdefault(key, []).append([k, i, g[2], g[3], round(f, 3), round(d * 0.621, 1), g[1], 'way', g[4]])
        for stop, ids in src['NEAR'].items():
            for i in ids:
                i = i[0] if isinstance(i, list) else i; g = pos(k, i)
                if g[2] is None: continue
                for lg in bylast.get(stop, []):
                    key = f"{lg['k']}|{lg['L']}"
                    if any(x[0] == k and x[1] == i for x in out.get(key, [])): continue
                    cx, cy = lg['ll'][-1]; km = math.hypot((g[2] - cx) * 111.32 * math.cos(math.radians(cy)), (g[3] - cy) * 110.57)
                    out.setdefault(key, []).append([k, i, g[2], g[3], 1.0, round(km * 0.621, 1), g[1], 'near', g[4]])
for v in out.values(): v.sort(key=lambda x: x[4])
json.dump(out, open('wp.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print({k: f'{a}/{b}' for k, (a, b) in stats.items()}, 'legs with points', len(out))
