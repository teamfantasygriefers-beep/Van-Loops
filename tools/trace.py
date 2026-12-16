"""Trace a measured side-elevation raster (line art) into rig-avatar geometry, in inches.

x runs from the rear bumper forward, y up from the ground; the vehicle must face right in the image.
Usage: python3 trace.py NAME LENGTH_IN [--flip] [--wheels N]
Reads NAME.png, writes NAME.trace.json and NAME.grid.png (inch grid overlay for reading details by eye).
"""
import sys, json, math
import numpy as np, cv2

name, L = sys.argv[1], float(sys.argv[2])
flip = '--flip' in sys.argv
nwheels = int(sys.argv[sys.argv.index('--wheels') + 1]) if '--wheels' in sys.argv else 2

im = cv2.imread(name + '.png', cv2.IMREAD_UNCHANGED)
if im.ndim == 3 and im.shape[2] == 4:
    a = im[:, :, 3:4] / 255.0
    im = (im[:, :, :3] * a + 255 * (1 - a)).astype(np.uint8)
gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY) if im.ndim == 3 else im
if flip:
    gray = gray[:, ::-1].copy()
ink = (gray < 215).astype(np.uint8)
H, W = ink.shape

# ---- ground: the dashed row (many short runs)
def runs(row):
    d = np.diff(np.concatenate([[0], row, [0]]))
    return int((d == 1).sum())
rowruns = np.array([runs(ink[y]) for y in range(H)])
gy = int(np.argmax(rowruns))
ground_band = slice(max(0, gy - 6), min(H, gy + 7))
ink_ng = ink.copy(); ink_ng[ground_band] = 0

# ---- the vehicle: biggest connected blob after a small dilation (drops dimension text, marks and dashes)
dil = cv2.dilate(ink_ng, np.ones((7, 7), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(dil, 8)
best = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
veh = (ink_ng & (lab == best)).astype(np.uint8)
ys, xs = np.nonzero(veh)
bx0, bx1, by0, by1 = xs.min(), xs.max(), ys.min(), ys.max()
s = (bx1 - bx0 + 1) / L                       # px per inch
X = lambda px: (px - bx0) / s
Y = lambda py: (gy - py) / s
print(f'ground y={gy}px  bbox x {bx0}-{bx1} y {by0}-{by1}  scale {s:.2f} px/in  height {Y(by0):.1f} in')

# ---- silhouette (filled)
closed = cv2.morphologyEx(veh, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
cnts, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
sil = np.zeros_like(veh); cv2.drawContours(sil, cnts, -1, 1, -1)

# ---- wheels: columns where the silhouette reaches the ground
botcol = np.array([(np.nonzero(sil[:, x])[0].max() if sil[:, x].any() else -1) for x in range(W)])
near = np.nonzero(botcol >= gy - 0.6 * s)[0]
groups = np.split(near, np.nonzero(np.diff(near) > 2 * s)[0] + 1) if len(near) else []
groups = sorted(groups, key=len, reverse=True)[:nwheels]
wheels = []
for g in sorted(groups, key=lambda g: g.mean()):
    cx0 = (g.min() + g.max()) / 2
    # tire radius: least-squares circle through the silhouette's lower edge near the contact patch (the exposed bottom of the tire)
    xs_ = [x for x in range(int(cx0 - 14 * s), int(cx0 + 14 * s)) if 0 <= x < W and gy - 9 * s < botcol[x] <= gy + 2]
    P_ = np.array([[x, botcol[x]] for x in xs_], float)
    A_ = np.c_[2 * P_[:, 0], 2 * P_[:, 1], np.ones(len(P_))]; b_ = (P_ ** 2).sum(1)
    (cx, cy, c_), *_ = np.linalg.lstsq(A_, b_, rcond=None); r = math.sqrt(c_ + cx * cx + cy * cy)
    # arch: first ink above the tire top (skip the tire line itself), then the next line up = flare
    col = ink_ng[:, int(round(cx))]
    y = int(cy - r) - int(0.5 * s)
    while y > 0 and col[y]: y -= 1
    while y > 0 and not col[y]: y -= 1
    arch_y = y
    while y > 0 and col[y]: y -= 1
    while y > 0 and not col[y]: y -= 1
    flare_y = y
    wheels.append(dict(x=round(X(cx), 1), tire=round(r / s, 2), arch=round((cy - arch_y) / s, 2), flare=round((cy - flare_y) / s, 2), cy=round(Y(cy), 2)))
print('wheels', wheels)

# ---- body outline = silhouette minus the wheel openings (circles of the arch radius)
body = sil.copy()
for w in wheels:
    cx, cy = bx0 + w['x'] * s, gy - w['cy'] * s
    cv2.circle(body, (int(round(cx)), int(round(cy))), int(round(w['arch'] * s)), 0, -1)
body = cv2.morphologyEx(body, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
cnts, _ = cv2.findContours(body, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
c = max(cnts, key=cv2.contourArea)
ap = cv2.approxPolyDP(c, 0.22 * s, True)[:, 0, :]
outline = [[round(X(x), 1), round(Y(y), 1)] for x, y in ap]

# ---- enclosed regions (windows, lights, panels): white areas fully inside the silhouette
wall = cv2.dilate(veh, np.ones((3, 3), np.uint8))
free = ((wall == 0) & (sil == 1)).astype(np.uint8)
n2, lab2, st2, cen2 = cv2.connectedComponentsWithStats(free, 4)
regions = []
for i in range(1, n2):
    area = st2[i, cv2.CC_STAT_AREA] / s / s
    if area < 2: continue
    m = (lab2 == i).astype(np.uint8)
    cc, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    p = cv2.approxPolyDP(max(cc, key=cv2.contourArea), 0.25 * s, True)[:, 0, :]
    x, y, w_, h_ = st2[i, :4]
    regions.append(dict(id=i, area=round(area, 1), box=[round(X(x), 1), round(Y(y + h_), 1), round(X(x + w_), 1), round(Y(y), 1)],
                        fill=round(st2[i, cv2.CC_STAT_AREA] / (w_ * h_), 2), poly=[[round(X(a), 1), round(Y(b), 1)] for a, b in p]))
regions.sort(key=lambda r: -r['area'])

out = dict(L=L, H=round(Y(by0), 1), scale=round(s, 3), px0=int(bx0), gy=int(gy), wheels=wheels, outline=outline, regions=regions[:120])
json.dump(out, open(name + '.trace.json', 'w'))

# ---- grid overlay for reading details by eye (every 5 in, labels every 10 in)
vis = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
for xi in range(-10, int(L) + 15, 5):
    px = int(round(bx0 + xi * s)); colr = (60, 160, 255) if xi % 10 == 0 else (190, 220, 255)
    cv2.line(vis, (px, 0), (px, H - 1), colr, 1)
    if xi % 10 == 0: cv2.putText(vis, str(xi), (px + 2, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 90, 220), 2)
for yi in range(0, int(Y(by0)) + 10, 5):
    py = int(round(gy - yi * s)); colr = (60, 160, 255) if yi % 10 == 0 else (190, 220, 255)
    cv2.line(vis, (0, py), (W - 1, py), colr, 1)
    if yi % 10 == 0: cv2.putText(vis, str(yi), (4, py - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 90, 220), 2)
pts = np.array([[bx0 + x * s, gy - y * s] for x, y in outline], np.int32)
cv2.polylines(vis, [pts], True, (40, 170, 40), 3)
for w in wheels:
    cx, cy = int(bx0 + w['x'] * s), int(gy - w['cy'] * s)
    for rr, colr in ((w['tire'], (200, 60, 200)), (w['arch'], (40, 170, 40)), (w['flare'], (0, 140, 255))):
        cv2.circle(vis, (cx, cy), int(rr * s), colr, 2)
for r in regions[:120]:
    pts = np.array([[bx0 + x * s, gy - y * s] for x, y in r['poly']], np.int32)
    cv2.polylines(vis, [pts], True, (220, 80, 40), 2)
    cv2.putText(vis, str(r['id']), tuple(pts.mean(0).astype(int)), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200, 40, 40), 2)
cv2.imwrite(name + '.grid.png', vis)
print('outline pts', len(outline), 'regions', [(r['id'], r['area'], r['fill']) for r in regions[:16]])
