import json, math
def dp(pts, tol):
    if len(pts) < 4: return pts
    keep = [False]*len(pts); keep[0] = keep[-1] = True; st = [(0, len(pts)-1)]
    while st:
        a, b = st.pop(); (x1, y1), (x2, y2) = pts[a], pts[b]; dx, dy = x2-x1, y2-y1; L = math.hypot(dx, dy) or 1e-9; mx, mi = 0, -1
        for i in range(a+1, b):
            d = abs(dy*pts[i][0]-dx*pts[i][1]+x2*y1-y2*x1)/L
            if d > mx: mx, mi = d, i
        if mx > tol: keep[mi] = True; st += [(a, mi), (mi, b)]
    return [p for p, k in zip(pts, keep) if k]
def area(r): return abs(sum(r[i][0]*r[i+1][1]-r[i+1][0]*r[i][1] for i in range(len(r)-1)))/2
fc = json.load(open('states_all.json'))
out = []
for f in fc['features']:
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    nm = f['properties']['name']; tol = 0.06 if nm in ('Canada', 'Mexico', 'Alaska') else 0.03
    rings = []
    for poly in polys:
        r = poly[0]
        if nm == 'Alaska': r = [[x - 360 if x > 0 else x, y] for x, y in r]
        a = area(r); cy = sum(p[1] for p in r)/len(r)
        if a < (0.6 if nm in ('Canada', 'Mexico', 'Alaska') else 0.02): continue
        if nm == 'Canada' and cy > 66: continue
        if nm == 'Mexico' and cy < 26: continue
        h = len(r)//2; s = dp(r[:h+1], tol)[:-1] + dp(r[h:], tol)
        if len(s) >= 4: rings.append([[round(x, 3), round(y, 3)] for x, y in s])
    out.append({'name': nm, 'rings': rings})
json.dump(out, open('states_simple.json', 'w'))
print(len(out), sum(len(r) for o in out for r in o['rings']), len(json.dumps(out)))
