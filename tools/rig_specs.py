"""Measured side-view specs (inches; x from the rear bumper, y up from the ground; facing right) for the rig builder's
non-van bases, built from traced dimensions.com side elevations (trace.py) plus a few hand-read details.
Writes mspec.json (embedded in the rig builder as MSPEC) and NAME.check.png overlays."""
import json, math
import numpy as np, cv2

R = {n: json.load(open(f'{n}.trace.json')) for n in ['4runner', 'tacoma', 'f250', 'rav4']}


def rdp(pts, eps):
    pts = [tuple(p) for p in pts]
    if len(pts) < 3: return [list(p) for p in pts]
    a, b = pts[0], pts[-1]
    if abs(a[0] - b[0]) + abs(a[1] - b[1]) < 1e-6:          # closed ring: split at the farthest point
        far = max(range(len(pts)), key=lambda i: (pts[i][0] - a[0]) ** 2 + (pts[i][1] - a[1]) ** 2)
        return rdp(pts[:far + 1], eps)[:-1] + rdp(pts[far:], eps)
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy)
    dist = [abs(dx * (p[1] - a[1]) - dy * (p[0] - a[0])) / n for p in pts[1:-1]]
    i = int(np.argmax(dist)) + 1
    if dist[i - 1] > eps: return rdp(pts[:i + 1], eps)[:-1] + rdp(pts[i:], eps)
    return [list(pts[0]), list(pts[-1])]


def poly(t, rid, eps=0.35):
    r = next(x for x in t['regions'] if x['id'] == rid)
    p = r['poly'] + [r['poly'][0]]
    return [[round(x, 1), round(y, 1)] for x, y in rdp(p, eps)[:-1]]


def edge(t, rid, side, width=2.5):
    """the region outline's points along its rear ('min') or front ('max') edge, bottom to top: a door seam"""
    r = next(x for x in t['regions'] if x['id'] == rid); xs = [p[0] for p in r['poly']]
    lim = min(xs) + width if side == 'min' else max(xs) - width
    pts = [p for p in r['poly'] if (p[0] <= lim if side == 'min' else p[0] >= lim)]
    pts.sort(key=lambda p: p[1])
    return [[round(x, 1), round(y, 1)] for x, y in rdp(pts, 0.4)]


def base(n, arch=None, tire=None):
    t = R[n]; w = t['wheels']
    return t, dict(L=t['L'], H=t['H'], wheels=[w[0]['x'], w[1]['x']], tire=tire or round(sum(x['tire'] for x in w) / 2, 1),
                   arch=arch or round(max(x['arch'] for x in w), 1), flare=round(max(x['flare'] for x in w), 1),
                   outline=[[round(x, 1), round(y, 1)] for x, y in rdp(t['outline'] + [t['outline'][0]], 0.3)[:-1]])


OUT = {}

# ---------------------------------------------------------------- 4x4 SUV: Toyota 4Runner (N380), 190.2" long
t, S = base('4runner', tire=15.9)
S.update(glass=[poly(t, 54), poly(t, 33), poly(t, 85), poly(t, 41)], ws=poly(t, 57),
         dark=[poly(t, 39), poly(t, 40), poly(t, 211), poly(t, 207), poly(t, 210), poly(t, 208), poly(t, 3), poly(t, 2), poly(t, 1), poly(t, 193), poly(t, 194), poly(t, 200), poly(t, 196)],
         mirror=[poly(t, 129), poly(t, 138)], head=[poly(t, 190)], tail=[poly(t, 150), poly(t, 187)], fog=[poly(t, 204)],
         seams=[edge(t, 159, 'min'), edge(t, 159, 'max'), edge(t, 182, 'max')],
         handles=[[52.0, 59.5, 43.0], [89.5, 97.5, 43.0]], roof=[16.0, 124.0, 70.6], belt=49.5, hood=[136.0, 50.0])
OUT['suv'] = S

# ---------------------------------------------------------------- pickup for the roof tent: Toyota Tacoma Double Cab (N400), 213"
t, S = base('tacoma', tire=16.5)
S.update(glass=[poly(t, 5), poly(t, 9), poly(t, 8)], ws=[[131.8, 69.0], [153.6, 52.4], [155.6, 52.6], [133.8, 69.6]],
         dark=[poly(t, 6), poly(t, 7), poly(t, 81), poly(t, 83), poly(t, 78), poly(t, 80), poly(t, 79), poly(t, 82), poly(t, 58), poly(t, 60), poly(t, 59), poly(t, 61), poly(t, 63), poly(t, 62)],
         mirror=[poly(t, 16)], head=[poly(t, 48)], tail=[poly(t, 44)], fog=[],
         seams=[edge(t, 74, 'min'), edge(t, 3, 'min'), edge(t, 4, 'min'), edge(t, 4, 'max')],
         handles=[[78.5, 85.5, 41.5], [112.0, 119.5, 41.5]], roof=[76.0, 134.0, 71.4], belt=52.0, hood=[156.0, 52.5],
         bed=dict(x0=2.5, x1=71.0, top=52.2))
OUT['rtt'] = S

# ---------------------------------------------------------------- pickup for the slide-in camper: Ford F-250 Crew Cab long bed (P708), 266.2"
t, S = base('f250', arch=22.5, tire=17.4)
S.update(glass=[poly(t, 12), poly(t, 13)], ws=poly(t, 11),
         dark=[poly(t, 9), poly(t, 10), poly(t, 80), poly(t, 79), poly(t, 67), poly(t, 78), poly(t, 64), poly(t, 82), poly(t, 62)],
         mirror=[poly(t, 17)], head=[poly(t, 35)], tail=[poly(t, 33), poly(t, 37), poly(t, 42)], fog=[poly(t, 70)],
         seams=[edge(t, 31, 'min'), edge(t, 31, 'max'), edge(t, 15, 'max')],
         handles=[[121.0, 128.5, 51.5], [158.5, 166.0, 51.5]], roof=[116.0, 176.0, 80.2], belt=56.5, hood=[205.0, 59.0],
         bed=dict(x0=3.0, x1=110.0, top=56.6))
OUT['camper'] = S

# ---------------------------------------------------------------- tow car for the teardrop: Toyota RAV4 (XA50), 181.1"
t, S = base('rav4', tire=15.1)
S.update(glass=[poly(t, 19), poly(t, 16), poly(t, 17), poly(t, 22)], ws=poly(t, 25),
         dark=[poly(t, 18), poly(t, 21), poly(t, 106), poly(t, 107), poly(t, 99), poly(t, 105), poly(t, 104), poly(t, 93), poly(t, 95), poly(t, 97), poly(t, 94), poly(t, 96), poly(t, 98)],
         mirror=[poly(t, 33), poly(t, 78)], head=[poly(t, 88)], tail=[poly(t, 47)], fog=[],
         seams=[edge(t, 77, 'min'), edge(t, 77, 'max'), edge(t, 81, 'max')],
         handles=[[42.5, 49.0, 42.3], [85.0, 93.5, 39.2]], roof=[30.0, 110.0, 64.6], belt=45.5, hood=[128.0, 45.0])
OUT['tow'] = S

# rocker height where each wheel opening starts (the outline's lowest point on the arch circle)
for S in OUT.values():
    rk = []
    for wx in S['wheels']:
        ys = [y for x, y in S['outline'] if abs(math.hypot(x - wx, y - S['tire']) - S['arch']) < 1.2 and y < S['tire'] + 4]
        rk.append(round(min(ys), 1) if ys else round(S['tire'] - 2, 1))
    S['rock'] = rk
    print(S['L'], 'rock', rk)
json.dump(OUT, open('mspec.json', 'w'), separators=(',', ':'))
print('mspec.json', len(json.dumps(OUT, separators=(',', ':'))), 'bytes')

# ---------------------------------------------------------------- overlay checks on the source drawings
for key, n in [('suv', '4runner'), ('rtt', 'tacoma'), ('camper', 'f250'), ('tow', 'rav4')]:
    t, S = R[n], OUT[key]
    im = cv2.imread(n + '.png', cv2.IMREAD_UNCHANGED)
    if im.shape[2] == 4: a = im[:, :, 3:4] / 255.0; im = (im[:, :, :3] * a + 255 * (1 - a)).astype(np.uint8)
    im = (im * 0.45 + 140).astype(np.uint8)
    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); ink = gray < 200
    s = t['scale']
    # recover the trace's pixel origin from the outline: bbox x0 = min outline x; ground from rows
    gy, bx0 = t['gy'], t['px0']
    P = lambda pts: np.array([[bx0 + x * s, gy - y * s] for x, y in pts], np.int32)
    ov = im.copy()
    cv2.fillPoly(ov, [P(S['outline'])], (215, 225, 230))
    for g in S['glass'] + ([S['ws']] if S['ws'] else []): cv2.fillPoly(ov, [P(g)], (120, 90, 50))
    for g in S['dark']: cv2.fillPoly(ov, [P(g)], (60, 60, 60))
    for g in S['mirror']: cv2.fillPoly(ov, [P(g)], (40, 40, 40))
    for g in S['head'] + S['fog']: cv2.fillPoly(ov, [P(g)], (150, 230, 255))
    for g in S['tail']: cv2.fillPoly(ov, [P(g)], (40, 40, 200))
    for sm in S['seams']: cv2.polylines(ov, [P(sm)], False, (0, 0, 255), 3)
    for h1, h2, hy in S['handles']: cv2.rectangle(ov, tuple(P([[h1, hy + .9]])[0]), tuple(P([[h2, hy - .9]])[0]), (0, 160, 0), -1)
    for wx in S['wheels']:
        c = tuple(P([[wx, S['tire']]])[0]); cv2.circle(ov, c, int(S['tire'] * s), (0, 140, 255), 3); cv2.circle(ov, c, int(S['arch'] * s), (0, 200, 0), 2)
    r = S['roof']; cv2.line(ov, tuple(P([[r[0], r[2]]])[0]), tuple(P([[r[1], r[2]]])[0]), (255, 0, 200), 4)
    if 'bed' in S: b = S['bed']; cv2.line(ov, tuple(P([[b['x0'], b['top']]])[0]), tuple(P([[b['x1'], b['top']]])[0]), (0, 200, 255), 4)
    out = cv2.addWeighted(ov, 0.75, im, 0.25, 0)
    h, w = out.shape[:2]; cv2.imwrite(f'{n}.check.png', cv2.resize(out, (w * 2 // 5, h * 2 // 5), interpolation=cv2.INTER_AREA))
