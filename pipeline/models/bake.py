"""Clean a Meshy van texture so it reads as a real vehicle.

Every texel is mapped to its place on the van in real inches (same mapping as the app: uniform scale to the
spec length, wheels moved onto the real wheelbase, and the height above the beltline squashed to the base roof).
Then:
  - side panels behind the cab are repainted plain paint (Meshy invents windows and door pairs there),
  - the real seams go back at their measured places (B-pillar both sides; sliding-door edge, track and handle on the
    passenger side only), plus the ProMaster's black rub strip,
  - the rear doors get two real glass panes with a centre seam,
  - grey blotches on the roof, sides and rear become paint, the underside goes dark,
  - paint is lifted to clean white (the app tints it with the rig colour).
Outputs a base colour and a mask texture: R = clear coat, G = roughness, B = paint (takes the rig colour).

usage: bake.py <prefix> <base image> <mr image> <vehicle key> <out prefix>
"""
import sys, json, os
import numpy as np
from PIL import Image
from scipy import ndimage

pre, base_p, mr_p, key, outp = sys.argv[1:6]
VS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vspec.json')))[key]
P = np.fromfile(pre + '_pos.bin', np.float32).reshape(-1, 3).astype(np.float64)
N = np.fromfile(pre + '_nrm.bin', np.float32).reshape(-1, 3).astype(np.float64)
UV = np.fromfile(pre + '_uv.bin', np.float32).reshape(-1, 2).astype(np.float64)
I = np.fromfile(pre + '_idx.bin', np.uint32).reshape(-1, 3)
base = np.asarray(Image.open(base_p).convert('RGB')).astype(np.float32) / 255
mr = np.asarray(Image.open(mr_p).convert('RGB')).astype(np.float32) / 255
H, W = base.shape[:2]

# model -> app frame (the model faces -x: turn it round so forward is +x and the passenger side is +z)
x, y, z = -P[:, 0], P[:, 1], -P[:, 2]
nx, ny, nz = -N[:, 0], N[:, 1], -N[:, 2]
L = VS['L']; s = L / (x.max() - x.min())
xu = (x - x.min()) * s; h = (y - y.min()) * s; zi = z * s
# wheels: find the model's tyre contact patches and move them onto the real wheelbase, keeping the wheels round
low = h < 3
def centres(sel):
    xs = np.sort(xu[sel]); cl = [[xs[0]]]
    for v in xs[1:]:
        (cl.append([v]) if v - cl[-1][-1] > 8 else cl[-1].append(v))
    return [float(np.mean(c)) for c in cl if len(c) > 5]
mc = centres(low)
m0, m1 = mc[0], mc[-1]; w0, w1 = VS['wheels']; R = VS['tire'] + 2
xs_ = [0, m0 - R, m0 + R, m1 - R, m1 + R, L]; xt_ = [0, w0 - R, w0 + R, w1 - R, w1 + R, L]
xi = np.interp(xu, xs_, xt_)
belt = VS['belt']; hmax = h.max(); roof0 = min(VS['roofs'].values())
f = (roof0 - belt) / (hmax - belt)
hs = np.where(h <= belt, h, belt + (h - belt) * f)          # height in the app's base-roof frame
print(f'{key}: model wheels {m0:.1f}/{m1:.1f} -> {w0}/{w1}; model height {hmax:.1f} in -> roof {roof0}')

# rasterise: every texel gets its interpolated position and normal
tri_of = np.full((H, W), -1, np.int32); bary = np.zeros((H, W, 3), np.float32)
U = UV[:, 0] * W - 0.5; V = UV[:, 1] * H - 0.5
for t, (a, b, c) in enumerate(I):
    ua, ub, uc, va, vb, vc = U[a], U[b], U[c], V[a], V[b], V[c]
    x0, x1 = int(np.floor(min(ua, ub, uc))), int(np.ceil(max(ua, ub, uc))); y0, y1 = int(np.floor(min(va, vb, vc))), int(np.ceil(max(va, vb, vc)))
    x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W - 1), min(y1, H - 1)
    if x1 < x0 or y1 < y0: continue
    den = (vb - vc) * (ua - uc) + (uc - ub) * (va - vc)
    if abs(den) < 1e-12: continue
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
    l1 = ((vb - vc) * (gx - uc) + (uc - ub) * (gy - vc)) / den; l2 = ((vc - va) * (gx - uc) + (ua - uc) * (gy - vc)) / den; l3 = 1 - l1 - l2
    m = (l1 >= -1e-3) & (l2 >= -1e-3) & (l3 >= -1e-3)
    if not m.any(): continue
    tri_of[gy[m], gx[m]] = t; bary[gy[m], gx[m]] = np.stack([l1[m], l2[m], l3[m]], -1)
got = tri_of >= 0
T = I[tri_of[got]]; B = bary[got]
def interp(arr): return (arr[T[:, 0]] * B[:, 0:1].T[0] + arr[T[:, 1]] * B[:, 1:2].T[0] + arr[T[:, 2]] * B[:, 2:3].T[0])
X = interp(xi); Hh = interp(hs); Hm = interp(h); Z = interp(zi)
NX = interp(nx); NY = interp(ny); NZ = interp(nz); nl = np.sqrt(NX ** 2 + NY ** 2 + NZ ** 2) + 1e-9; NX /= nl; NY /= nl; NZ /= nl

col = base[got].copy(); L_ = col.mean(1); S_ = col.max(1) - col.min(1)
PAINT = np.array([1, 1, 1], np.float32); SEAM = np.array([.16, .17, .18], np.float32); GLASS = np.array([.035, .04, .045], np.float32); DARK = np.array([.09, .09, .1], np.float32)
glass = np.zeros(len(col), bool); paint_force = np.zeros(len(col), bool)
# 0. paint that is merely shaded grey in the texture: lift to clean white (first, so the steps below can override it)
lift = (S_ < .08) & (L_ > .82); col[lift] = PAINT

hw_ = np.percentile(np.abs(Z[(np.abs(NZ) > .8) & (Hh > 30) & (Hh < 70) & (X < VS['seams']['bpillar'])]), 99)   # body half-width behind the cab
side = ((np.abs(NZ) > .6) & (NZ * Z > 0)) | ((np.abs(Z) > hw_ - 5) & (NZ * Z > -.2) & (np.abs(NX) < .8) & (NY < .8))
rear = (NX < -.6) & (X < 22)
roof = (NY > .6) & (Hm > hmax - 10)
under = (NY < -.5) & (Hm < 30)
bp = VS['seams']['bpillar']; sl = VS['seams']['slider']; tr = VS['seams']['track']; top_m = hmax - 2.5
# keep the wheel arches and lips as they are
arch = np.zeros(len(col), bool)
for w in VS['wheels']: arch |= np.hypot(X - w, Hh - VS['tire']) < VS['arch'] + 4
# 1. side panels behind the cab: plain paint (removes Meshy's invented windows, doors and handles)
wipe = side & (X < bp - 1.2) & (X > 1.5) & (Hh > 27) & (Hm < top_m) & ~arch & (S_ < .2)
col[wipe] = PAINT; paint_force |= wipe
# 2. measured seams and handles
def line_v(x0, h0, h1, sel, w=.65): return sel & (np.abs(X - x0) < w) & (Hh > h0) & (Hh < h1)
seam = line_v(bp, VS['rocker'] + 2, top_m, side) & (Hm < top_m)
pas = side & (Z > 0)
seam |= line_v(sl, VS['rocker'] + 2, 200, pas) & (Hm < top_m)
seam |= pas & (X > tr[0]) & (X < sl) & (np.abs(Hh - tr[2]) < .55)
for (h0, h1, hy) in VS['handles']:
    if h1 < bp: seam |= pas & (X > h0) & (X < h1) & (np.abs(Hh - hy) < 1.4)
if VS.get('strip'):
    a, b, lo, hi = VS['strip']; seam |= side & (X > a) & (X < b) & (Hh > lo) & (Hh < hi) & ~arch
col[seam] = SEAM; paint_force &= ~seam
# 3. rear doors: two glass panes with a centre seam; grey blotches around them become paint
hw = np.abs(Z[side & (np.abs(Hh - 60) < 4)]).max() if (side & (np.abs(Hh - 60) < 4)).any() else 38
rt = min(roof0 - 6, 78); rz = hw - 8
rg = rear & (Hh > 52) & (Hh < rt) & (np.abs(Z) > 2.5) & (np.abs(Z) < rz)
col[rg] = GLASS; glass |= rg
rb = rear & ~rg & (Hh > 40) & (Hm < top_m) & (S_ < .15) & (L_ > .4)
col[rb] = PAINT; paint_force |= rb
rs = rear & (np.abs(Z) < .55) & (Hh > 18) & (Hm < top_m); col[rs] = SEAM; paint_force &= ~rs
# 4. roof blotches -> paint, underside -> dark
rf = roof & (S_ < .15) & (L_ > .4); col[rf] = PAINT; paint_force |= rf
col[under] = DARK
# cab glass: dark texels above the belt, ahead of the B-pillar
cg = (X > bp - 2) & (Hh > belt) & (col.mean(1) < .2) & ~under
glass |= cg

Lf = col.mean(1); Sf = col.max(1) - col.min(1)
paintm = ((Lf > .68) & (Sf < .12) & ~glass & ~under).astype(np.float32); paintm = np.maximum(paintm, paint_force.astype(np.float32))
# paint that the mask catches is lifted to clean white too, so no grey shading is left under the rig colour
col[paintm > .5] = PAINT
rough = mr[got][:, 1].copy(); rough = np.where(paintm > .5, .3, rough); rough = np.where(glass, .06, rough)
cc = np.maximum(paintm, glass.astype(np.float32))
outb = base.copy(); outb[got] = col
outm = np.zeros_like(mr); outm[..., 1] = mr[..., 1]; outm[got, 0] = cc; outm[got, 1] = rough; outm[got, 2] = paintm
# fill the gutters between UV islands from the nearest texel inside an island, so filtering never pulls in old grey
_, (iy, ix) = ndimage.distance_transform_edt(~got, return_indices=True)
outb = outb[iy, ix]; outm = outm[iy, ix]
Image.fromarray((np.clip(outb, 0, 1) * 255).astype(np.uint8)).save(outp + '_base.png')
Image.fromarray((np.clip(outm, 0, 1) * 255).astype(np.uint8)).save(outp + '_mr.png')
json.dump({'m0': m0, 'm1': m1}, open(outp + '_wheels.json', 'w'))
print('texels', int(got.sum()), 'wiped', int(wipe.sum()), 'seams', int(seam.sum()), 'rear glass', int(rg.sum()), 'paint share', round(float((paintm > .5).mean()), 2))
