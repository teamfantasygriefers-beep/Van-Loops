"""Clean a Meshy van texture so it reads as a real vehicle.

Every texel is mapped to its place on the van in real inches (same mapping as the app: uniform scale to the
spec length, wheels moved onto the real wheelbase, and the height above the beltline squashed to the base roof).
Then:
  - side panels behind the cab are repainted plain paint (Meshy invents windows and door pairs there),
  - the real seams go back at their measured places (B-pillar both sides; sliding-door edge, track and handle on the
    passenger side only), plus the ProMaster's black rub strip,
  - the rear doors get two real glass panes with a centre seam,
  - grey blotches on the roof, sides and rear become paint, the underside goes dark,
  - badges, number plates, smears and cab-glass reflections are cleaned with the boxes in vspec.json ("fix").
Outputs a base colour with the paint taken out (black where painted) and a mask: R = clear coat, G = roughness, B = paint.
The shader adds them: colour = base + rig colour * B.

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
# panels.py has already fitted the body to the measured outline, so these are real inches; the frame the "fix" boxes were read in comes along
xi, hs = xu, h; m0, m1 = VS['wheels']; hmax = h.max(); roof0 = max(VS['roofs'].values()); belt = VS['belt']
OLD = np.fromfile(pre + '_old.bin', np.float32).reshape(-1, 2).astype(np.float64)
print(f'{key}: roof {hmax:.1f} in')

# rasterise: every texel gets its interpolated position and normal
def raster(tri_uv, H, W):
    """tri_uv: (faces, 3, 2) UVs -> face index and barycentrics per texel"""
    tri_of = np.full((H, W), -1, np.int32); bary = np.zeros((H, W, 3), np.float32)
    TU = tri_uv[..., 0] * W - 0.5; TV = tri_uv[..., 1] * H - 0.5
    for t in range(len(tri_uv)):
        (ua, ub, uc), (va, vb, vc) = TU[t], TV[t]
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
    return tri_of, bary
def spread(img, inside):
    """fill everything outside the islands from the nearest texel inside one"""
    _, (iy, ix) = ndimage.distance_transform_edt(~inside, return_indices=True); return img[iy, ix]
if os.path.exists(pre + '_ouv.bin'):     # re-unwrapped by panels.py: carry the old textures over to the new atlas
    OUV = np.fromfile(pre + '_ouv.bin', np.float32).reshape(-1, 3, 2).astype(np.float64)
    oin = raster(OUV, H, W)[0] >= 0; base = spread(base, oin); mr = spread(mr, oin); H0, W0 = H, W; H = W = 2048
    tri_of, bary = raster(UV[I], H, W); got = tri_of >= 0
    q = (OUV[tri_of[got]] * bary[got][..., None]).sum(1); at = [q[:, 1] * H0 - .5, q[:, 0] * W0 - .5]
    def carry(img):
        o = np.zeros((H, W, 3), np.float32)
        for c in range(3): o[got, c] = ndimage.map_coordinates(img[..., c], at, order=1, mode='nearest')
        return o
    base, mr = carry(base), carry(mr)
else: tri_of, bary = raster(UV[I], H, W)
got = tri_of >= 0
T = I[tri_of[got]]; B = bary[got]
def interp(arr): return (arr[T[:, 0]] * B[:, 0:1].T[0] + arr[T[:, 1]] * B[:, 1:2].T[0] + arr[T[:, 2]] * B[:, 2:3].T[0])
OX = interp(OLD[:, 0]); OH = interp(OLD[:, 1])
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
under = (NY < -.5) & (Hm < 30) & ~((np.abs(Z) > hw_ - 4) & (NY > -.85))
bp = VS['seams']['bpillar']; sl = VS['seams']['slider']; tr = VS['seams']['track']; top_m = hmax - 2.5
# keep the wheel arches and lips as they are
arch = np.zeros(len(col), bool)
for w in VS['wheels']: arch |= np.hypot(X - w, Hh - VS['tire']) < VS['arch'] + 3
# 1. side panels behind the cab: plain paint (removes Meshy's invented windows, doors and handles)
wipe = side & (X < bp - 1.2) & (X > 1.5) & (Hh > VS['rocker'] + 6) & (Hm < top_m) & ~arch & ((S_ < .2) | (X > 10))
for a, b, lo, hi in VS['fix'].get('side', []): wipe |= side & (OX > a) & (OX < b) & (OH > lo) & (OH < hi) & ~arch    # cladding we don't want
col[wipe] = PAINT; paint_force |= wipe
if key != 'transit':      # bits of dark wheel liner that stick out past the real arch (the Transit has black arch trim there)
    for w in VS['wheels']:
        r_ = np.hypot(X - w, Hh - VS['tire']); m = (np.abs(Z) > hw_ - 7) & (r_ > VS['arch'] + 1) & (r_ < VS['arch'] + 10) & (Hh > VS['rocker'] + 1) & (Hh < 32) & (X > VS['wheels'][0] - VS['arch'] - 7) & (X < VS['wheels'][1]); col[m] = PAINT; paint_force |= m
# 2. measured seams and handles
FX = VS['fix']; seam = np.zeros(len(col), np.float32)
def soft(d, w, sel):
    """anti-aliased line or patch: d = distance in inches, w = half width"""
    global seam
    seam = np.maximum(seam, np.where(sel & (Hm < top_m), np.clip((w - d) / .45 + .5, 0, 1), 0).astype(np.float32))
lowr = VS['rocker'] + 2
soft(np.abs(X - bp), .4, side & (Hh > lowr))
pas = side & (Z > 0)
soft(np.abs(X - sl), .4, pas & (Hh > lowr))
soft(np.abs(Hh - tr[2]), .5, pas & (X > tr[0]) & (X < sl))
for (h0, h1) in [(bp - 13, bp - 5)]:
    soft(np.maximum(np.abs(X - (h0 + h1) / 2) - (h1 - h0) / 2, np.abs(Hh - 45) - .8), 0, pas)
if VS.get('strip'):
    a, b, lo, hi = VS['strip']; soft(np.abs(Hh - (lo + hi) / 2), (hi - lo) / 2, side & (X > a) & (X < b) & ~arch)
# 3. rear doors: two glass panes with a centre seam; grey blotches around them become paint
hw = np.abs(Z[side & (np.abs(Hh - 60) < 4)]).max() if (side & (np.abs(Hh - 60) < 4)).any() else 38
rt = min(roof0 - 6, 78); rz = hw - 8
rg = rear & (Hh > 52) & (Hh < rt) & (np.abs(Z) > 2.5) & (np.abs(Z) < rz)
col[rg] = GLASS; glass |= rg
rb = rear & ~rg & (OH > 40) & (Hm < top_m) & (S_ < .15) & (L_ > .4)
col[rb] = PAINT; paint_force |= rb
soft(np.abs(Z), .4, rear & (OH > 27))
# 4. roof blotches -> paint, underside -> dark
rf = roof & (S_ < .15) & (L_ > .4); col[rf] = PAINT; paint_force |= rf
col[under] = DARK
# cab glass: one clean dark tint, without the reflections and faces Meshy painted into it
cg = (col.mean(1) < .42) & (S_ < .12) & ~under & (((NX > .2) & (NY > .1) & (OH > belt + 5) & (np.abs(Z) < hw_ - 2) & (X > bp + 8)) | ((X > bp + 1) & (OH > belt + 2) & side & (np.abs(Z) < hw_ + .6)))
if 'wsTop' in FX:      # windshield top edge, straight across where the antenna stood
    m = (np.abs(Z) < 24) & (NX > .2) & (OX > 160) & (OH > FX['wsTop'] - 8) & (OH < FX['wsTop'] + 14); t = m & (OH >= FX['wsTop']); col[t] = PAINT; paint_force |= t; cg = (cg | (m & (OH < FX['wsTop']))) & ~t
col[cg] = GLASS; glass |= cg
# 5. boxes measured on the flat views (vspec "fix"): smears back to paint, badges off, blank plate, headlamps kept as lamps
keep = np.zeros(len(col), bool)
def boxes(k):
    m = np.zeros(len(col), bool)
    for end, z0, z1, h0, h1 in FX[k]: m |= ((NX > .2) & (X > 190) & (Z > z0) & (Z < z1) if end == 'front' else ((NX < -.3) | ((NY > .2) & (X < 14))) & (X < 22) & (-Z > z0) & (-Z < z1)) & (OH > h0) & (OH < h1)
    return m
m = boxes('paint'); col[m] = PAINT; paint_force |= m
m = (OX > FX['lamp'][0] - 3) & (L_ > .3) & (NX > -.3) & (((OH >= FX['lamp'][2] - .5) & (OH < FX['lamp'][2] + 5) & (S_ < .12)) | ((OH > 34) & (OH < FX['lamp'][1]) & (key == 'transit') & (np.abs(Z) > 16))); col[m] = PAINT; paint_force |= m    # smears round the headlamps
m = boxes('dark') & ~paint_force & (L_ < .97); col[m] = np.array([.05, .052, .056]); keep |= m
m = boxes('plate'); col[m] = np.array([.78, .79, .8]); keep |= m; paint_force &= ~m
lx, l0, l1, lz = FX['lamp']; m = (OX > lx) & (OH > l0) & (OH < l1) & (np.abs(Z) > lz) & (L_ < .9) & (L_ > .2) & (NX > -.2) & ~paint_force; keep |= m; lamp = m

Lf = col.mean(1); Sf = col.max(1) - col.min(1)
paintm = ((Lf > .68) & (Sf < .12) & ~glass & ~under & ~keep).astype(np.float32); paintm = np.maximum(paintm, paint_force.astype(np.float32))
# the half-grey texels where paint meets a dark line belong partly to the paint: share them instead of leaving a pale halo
pim = np.zeros((H, W), bool); pim[got] = paintm > .5; near = ndimage.binary_dilation(pim, iterations=3)[got]
edge = near & (paintm < .5) & (Sf < .12) & ~glass & ~keep & ~under
share = np.clip((Lf - .2) / .5, 0, 1); paintm = np.where(edge, share, paintm).astype(np.float32)
paintm *= 1 - seam; col = col * (1 - seam[:, None]) + SEAM * seam[:, None]
own = np.where(edge[:, None], np.minimum(col, .12), col)            # what is left once the paint is taken out
rough = mr[got][:, 1].copy(); rough = rough * (1 - paintm) + .3 * paintm; rough = np.where(lamp, .12, rough); rough = np.where(glass, .06, rough)
cc = np.maximum(paintm, (glass | lamp).astype(np.float32))
# colour is stored with the paint taken out (black under paint), so colour = texture + rig colour * mask.B filters without halos
lin = np.clip(own, 0, 1) ** 2.2 * (1 - paintm[:, None]); col = lin ** (1 / 2.2)
outb = base.copy(); outb[got] = col
outm = np.zeros_like(mr); outm[..., 1] = mr[..., 1]; outm[got, 0] = cc; outm[got, 1] = rough; outm[got, 2] = paintm
# fill the gutters between UV islands from the nearest texel inside an island, so filtering never pulls in old grey
outb = spread(outb, got); outm = spread(outm, got)
Image.fromarray((np.clip(outb, 0, 1) * 255).astype(np.uint8)).save(outp + '_base.png')
Image.fromarray((np.clip(outm, 0, 1) * 255).astype(np.uint8)).save(outp + '_mr.png')
json.dump({'m0': m0, 'm1': m1}, open(outp + '_wheels.json', 'w'))
print('texels', int(got.sum()), 'wiped', int(wipe.sum()), 'seams', int((seam > .5).sum()), 'rear glass', int(rg.sum()), 'paint share', round(float((paintm > .5).mean()), 2))
