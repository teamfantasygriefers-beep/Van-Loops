"""Make the big panels true and give the body a new UV atlas.

1. The side panels behind the cab and the roof of a real van are one smooth pressing. Meshy's are dented and have invented
   window and door recesses, so their vertices are snapped to a fitted surface: |z| = p(h) + q(x) for the sides (both
   sides fitted together, so they match) and h = r(x) + c(|z|) for the roof. Edges blend into the untouched body.
2. Meshy's atlas has almost no gutter, so mipmaps mix its islands into light lines. xatlas re-unwraps with wide gutters;
   bake.py then samples the old texture through the old UVs.

usage: panels.py <prefix> <vehicle key>     reads and rewrites <prefix>_{pos,nrm,uv,idx}.bin, adds <prefix>_ouv.bin (old UV per corner)
"""
import sys, json, os
import numpy as np
from scipy import ndimage
import xatlas
import shape, rear
pre, key = sys.argv[1:3]
VS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vspec.json')))[key]
rd = lambda n, t, k: np.fromfile(f'{pre}_{n}.bin', t).reshape(-1, k)
P = rd('pos', np.float32, 3).astype(float); N = rd('nrm', np.float32, 3).astype(float); UV = rd('uv', np.float32, 2); I = rd('idx', np.uint32, 3)

# a finer mesh where the panels get fitted, so the curve from side to roof isn't a few big flats (edges split the same way on both sides)
CU = UV[I].astype(float)
def split(P, N, I, CU, mask, longest):
    E = np.stack([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]], 1).astype(np.int64)
    cut = (np.linalg.norm(P[E[..., 0]] - P[E[..., 1]], axis=2) > longest) & mask[E[..., 0]] & mask[E[..., 1]]
    e = np.sort(E, 2); k = e[..., 0] * len(P) + e[..., 1]; uk, inv = np.unique(k[cut], return_inverse=True); a, b = uk // len(P), uk % len(P)
    mid = np.full(cut.shape, -1, np.int64); mid[cut] = len(P) + inv.ravel()
    P2 = np.r_[P, (P[a] + P[b]) / 2]; nn = N[a] + N[b]; N2 = np.r_[N, nn / (np.linalg.norm(nn, axis=1, keepdims=True) + 1e-12)]
    F, C = [], []
    for f in range(len(I)):
        v, c, m = I[f], CU[f], mid[f]; q = m >= 0; n_ = q.sum(); mc_ = (c + np.roll(c, -1, 0)) / 2
        if n_ == 0: F.append(v); C.append(c); continue
        if n_ == 3: t = [((0, 0), (1, 0), (1, 2)), ((1, 0), (0, 1), (1, 1)), ((1, 2), (1, 1), (0, 2)), ((1, 0), (1, 1), (1, 2))]
        elif n_ == 1: i = int(np.argmax(q)); t = [((0, i), (1, i), (0, (i + 2) % 3)), ((1, i), (0, (i + 1) % 3), (0, (i + 2) % 3))]
        else: i = int(np.argmin(q)); j, l = (i + 1) % 3, (i + 2) % 3; t = [((1, j), (0, l), (1, l)), ((0, i), (0, j), (1, j)), ((0, i), (1, j), (1, l))]
        for tri in t: F.append([m[i_] if mid_ else v[i_] for mid_, i_ in tri]); C.append([mc_[i_] if mid_ else c[i_] for mid_, i_ in tri])
    return P2, N2, np.array(F, np.int64), np.array(C, float)
for _ in range(5):
    s_ = VS['L'] / np.ptp(P[:, 0]); X_ = (P[:, 0].max() - P[:, 0]) * s_; H_ = (P[:, 1] - P[:, 1].min()) * s_
    m_ = (X_ > 2) & (X_ < np.interp(VS['fix']['bp'], VS['wheels'], VS['wheels']) + 16) & (H_ > 17) & ((np.abs(P[:, 2]) * s_ > 28) | (H_ > H_.max() - 8)) & (np.hypot(N[:, 1], N[:, 2]) > .5)
    P, N, I, CU = split(P, N, I, CU, m_ | (X_ < 14) & (H_ > 24), 5.0 / s_)
print('after splitting', len(I), 'triangles')

# inches, forward +x, passenger side +z (as in bake.py)
s = VS['L'] / np.ptp(P[:, 0]); x0, y0 = (-P[:, 0]).min(), P[:, 1].min()
X = (-P[:, 0] - x0) * s; Hh = (P[:, 1] - y0) * s; Z = -P[:, 2] * s
n = np.stack([-N[:, 0], N[:, 1], -N[:, 2]], 1); hmax = Hh.max(); sg = np.sign(Z); az = np.abs(Z)
xs = np.sort(X[Hh < 3]); cl = np.split(xs, np.where(np.diff(xs) > 8)[0] + 1); mc = [c.mean() for c in cl if len(c) > 5]; m0, m1 = mc[0], mc[-1]
w0, w1 = VS['wheels']
if 'antenna' in VS['fix']:      # take the roof antenna off: it isn't part of the body height
    a, b = VS['fix']['antenna']; nb = (np.abs(Z) > 6) & (np.abs(Z) < 16) & (X > a - 8) & (X < b + 8) & (n[:, 1] > .2) & (Hh > 60)
    g = np.arange(a - 6, b + 6, 2.); lv = np.array([np.median(Hh[nb & (np.abs(X - q) < 4)]) if (nb & (np.abs(X - q) < 4)).any() else np.nan for q in g]); ok = ~np.isnan(lv)
    line = np.interp(X, g[ok], lv[ok]); up = (np.abs(Z) < 4) & (X > a) & (X < b) & (Hh > line + 1.2); gone = up[I].all(1)
    I, CU = I[~gone], CU[~gone]; 
    Hf = np.array([X, Hh, Z]).T; _, wd = np.unique(np.round(Hf, 2), axis=0, return_inverse=True); wd = wd.ravel(); J = wd[I]      # close the hole it leaves: a fan over each open loop, in plain paint
    de = np.r_[J[:, [0, 1]], J[:, [1, 2]], J[:, [2, 0]]]; dv = np.r_[I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]; k1, k2 = de[:, 0] * 10 ** 7 + de[:, 1], de[:, 1] * 10 ** 7 + de[:, 0]
    op = ~np.isin(k1, k2) & (de[:, 0] != de[:, 1]); q_ = dv[op]; on = (np.abs(Z[q_]) < 8).all(1) & (X[q_] > a - 8).all(1) & (X[q_] < b + 10).all(1) & (Hh[q_] > 60).all(1); oe, ov = de[op][on], dv[op][on]
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    m_ = wd.max() + 1; lab = connected_components(coo_matrix((np.ones(len(oe)), (oe[:, 0], oe[:, 1])), (m_, m_)), directed=False)[1][oe[:, 0]] if len(oe) else np.zeros(0, int)
    near = np.where((np.abs(np.abs(Z[I]).mean(1) - 14) < 5) & (np.abs(X[I].mean(1) - a) < 12) & (Hh[I].mean(1) > 82))[0]; pu = CU[near[len(near) // 2]].mean(0)
    for l_ in np.unique(lab):
        ed_ = ov[lab == l_]; p_ = np.unique(ed_); c_ = len(X); X = np.r_[X, X[p_].mean()]; Hh = np.r_[Hh, Hh[p_].mean()]; Z = np.r_[Z, Z[p_].mean()]; n = np.r_[n, n[p_].mean(0)[None]]
        I = np.r_[I, np.stack([ed_[:, 1], ed_[:, 0], np.full(len(ed_), c_)], 1)]; CU = np.r_[CU, np.tile(pu, (len(ed_), 3, 1))]
    print('closed', len(np.unique(lab)), 'holes'); sg = np.sign(Z); az = np.abs(Z); line = np.interp(X, g[ok], lv[ok])
    sk = (np.abs(Z) < 5) & (X > a) & (X < b) & (Hh > line - 2.5); Hh[sk] = line[sk]          # its foot goes flush with the skin around it
    sl_ = np.gradient(np.interp(g, g[ok], lv[ok]), g); gn = np.stack([-np.interp(X, g, sl_), np.ones_like(X), np.zeros_like(X)], 1); n[sk] = (gn / np.linalg.norm(gn, axis=1, keepdims=True))[sk]
    hmax = Hh[np.unique(I)].max(); print('antenna: dropped', gone.sum(), 'faces; roof now', round(hmax, 1))
# remember where each point was in the frame the vspec "fix" boxes were read in (wheels moved, height squashed to the base roof)
R_ = VS['tire'] + 2; OX = np.interp(X, [0, m0 - R_, m0 + R_, m1 - R_, m1 + R_, VS['L']], [0, w0 - R_, w0 + R_, w1 - R_, w1 + R_, VS['L']])
OH = np.where(Hh <= VS['belt'], Hh, VS['belt'] + (Hh - VS['belt']) * (min(VS['roofs'].values()) - VS['belt']) / (hmax - VS['belt']))
X, Hh, Z, n, wheel = shape.fit(X, Hh, Z, n, key, m0, m1, VS['fix']); m0, m1 = w0, w1; bp = VS['seams']['bpillar']; hmax = Hh[np.unique(I)].max(); print('fitted to the measured outline; roof', round(hmax, 1))
ramp = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1))

def profile(t, v, w, lo, hi, sig):
    """smooth 1-D curve through scattered (t, v): binned weighted means, gaps filled, gaussian smoothing"""
    g = np.arange(lo, hi + 1e-6, .5); k = np.clip(np.round((t - lo) / .5).astype(int), 0, len(g) - 1)
    a = np.bincount(k, w * v, len(g)); b = np.bincount(k, w, len(g)); S = lambda q: ndimage.gaussian_filter1d(q, sig / .5, mode='nearest')
    a, b = S(a), S(b); ok = b > b.max() * 1e-4; c = np.interp(g, g[ok], a[ok] / b[ok]); return lambda q: np.interp(q, g, c)
def separable(u, v, val, ur, vr, su, sv, keep):
    """val = f(u) + g(v), robust to dents (inward outliers are dropped)"""
    f = lambda q: np.zeros_like(q); gfun = lambda q: np.zeros_like(q); ok = np.ones(len(u), bool)
    for it in range(12):
        f = profile(u[ok], (val - gfun(v))[ok], np.ones(ok.sum()), *ur, su); gfun = profile(v[ok], (val - f(u))[ok], np.ones(ok.sum()), *vr, sv)
        r = val - f(u) - gfun(v); ok = np.abs(r) < max(keep, 2.5 * np.median(np.abs(r)))
    return lambda a, b: f(a) + gfun(b)

def apply(sel, w, axis, new, grad):
    """move to the fitted surface by weight w along one axis; normals follow the fitted surface"""
    global n
    tgt = {'z': Z, 'h': Hh, 'x': X}[axis]; d = np.abs(new - tgt)[sel & (w > .99)]
    tgt[sel] += (w * (new - tgt))[sel]; g = grad / np.linalg.norm(grad, axis=1, keepdims=True)
    n[sel] = (n * (1 - w[:, None]) + g * w[:, None])[sel]; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    print(f'  {sel.sum()} vertices, moved median {np.median(d):.2f} in, 95% {np.percentile(d, 95):.2f} in')

arch = np.min([np.hypot(X - m, Hh - VS['tire']) for m in (m0, m1)], 0) - VS['arch']; arch[wheel] = -9
# sides
hlo, hhi = 15., hmax - 5
fit = (n[:, 2] * sg > .8) & (X > 4) & (X < bp - 2) & (Hh > hlo - 3) & (Hh < hhi + 1) & (arch > 7)
rough = separable(Hh[fit], X[fit], az[fit], (hlo - 4, hhi + 2), (0, bp), 2.5, 25, .5)
out = fit & (az > rough(Hh, X) - 2)                                   # skin only, not an inner layer
F = separable(Hh[out], X[out], az[out], (hlo - 4, hhi + 2), (0, bp), 2.0, 22, .25)
sel = (az > F(Hh, X) - 3) & (n[:, 2] * sg > -.3) & (X > 2) & (X < bp) & (Hh > hlo - 3) & (Hh < hhi + 2)
w = ramp(X, 2, 7) * ramp(bp - X, 0, 4) * ramp(Hh, hlo - 3, hlo + 2) * ramp(hhi + 2 - Hh, 0, 4) * ramp(arch, 2.5, 8)
e = .5; gr = np.stack([-(F(Hh, X + e) - F(Hh, X - e)), -(F(Hh + e, X) - F(Hh - e, X)), sg], 1)
print('sides'); apply(sel, w, 'z', sg * F(Hh, X), gr); az = np.abs(Z)
# roof
zr = 31.; xf = bp + 8
fit = (n[:, 1] > .9) & (Hh > hmax - 6) & (az < zr + 2) & (X > 5) & (X < xf)
G = separable(az[fit], X[fit], Hh[fit], (0, zr + 2), (0, xf + 2), 4, 18, .3)
sel = (np.abs(Hh - G(az, X)) < 3) & (n[:, 1] > -.2) & (az < zr) & (X > 4) & (X < xf)
w = ramp(zr - az, 0, 5) * ramp(X, 4, 10) * ramp(xf - X, 0, 10)
gr = np.stack([-(G(az, X + e) - G(az, X - e)), np.ones_like(X), -sg * (G(az + e, X) - G(np.abs(az - e), X))], 1)
print('roof'); apply(sel, w, 'h', G(az, X), gr)
# rear doors: one flat-curved pressing (the modelled dents, recesses and lumps go; rear.py draws the details)
D = rear.REAR[key]; zr, b0, t0 = D['edge'] + 1, D['bottom'], hmax - 3
fit = (n[:, 0] < -.75) & (X < 12) & (Hh > b0 + 2) & (Hh < t0) & (az < zr)
R = separable(Hh[fit], az[fit], X[fit], (b0 - 3, hmax), (0, zr + 2), 5, 9, .3)
sel = (np.abs(X - R(Hh, az)) < 4) & (X < 14) & (Hh > b0) & (Hh < t0 + 1) & (az < zr)
w = ramp(Hh, b0, b0 + 3) * ramp(t0 + 1 - Hh, 0, 2) * ramp(zr - az, 0, 2)
gr = np.stack([-np.ones_like(X), R(Hh + e, az) - R(Hh - e, az), sg * (R(Hh, az + e) - R(Hh, np.abs(az - e)))], 1)
print('rear'); apply(sel, w, 'x', R(Hh, az), gr)
# windshield and the front of the roof: one smooth surface, so the glass is even and the closed holes don't show
h0, h1 = {'sprinter': 53.8, 'promaster': 51.8}[key] + 2, hmax - 5
fit = (n[:, 0] > .3) & (X > 140) & (Hh > 74) & (Hh < h1 + 1) & (az < 28); R = separable(Hh[fit], az[fit], X[fit], (70, hmax), (0, 32), 5, 10, .4)
sel = (np.abs(X - R(Hh, az)) < 5) & (X > 140) & (Hh > 76) & (Hh < h1) & (az < 31) & (n[:, 0] > -.3); w = ramp(Hh, 76, 82) * ramp(h1 - Hh, 0, 6) * ramp(31 - az, 0, 5)
gr = np.stack([np.ones_like(X), -(R(Hh + e, az) - R(Hh - e, az)), -sg * (R(Hh, az + e) - R(Hh, np.abs(az - e)))], 1); print('front'); apply(sel, w, 'x', R(Hh, az), gr)
A = lambda h_, a_: np.stack([np.ones_like(h_), (h_ - 66) / 10, ((h_ - 66) / 10) ** 2, (a_ / 20) ** 2, (a_ / 20) ** 4, (h_ - 66) / 10 * (a_ / 20) ** 2], 1)      # the glass itself: a simple curved sheet
fit = (n[:, 0] > .3) & (X > 160) & (Hh > h0 + 1) & (Hh < 78) & (az < 32); ok = np.ones(fit.sum(), bool)
for _ in range(10): c = np.linalg.lstsq(A(Hh[fit], az[fit])[ok], X[fit][ok], rcond=None)[0]; r = X[fit] - A(Hh[fit], az[fit]) @ c; ok = np.abs(r) < max(.4, 2.5 * np.median(np.abs(r)))
Rg = lambda h_, a_: A(h_, a_) @ c; sel = (np.abs(X - Rg(Hh, az)) < 4.5) & (X > 160) & (Hh > h0) & (Hh < 84) & (az < 34.5) & (n[:, 0] > 0); w = ramp(Hh, h0, h0 + 1.5) * ramp(84 - Hh, 0, 6) * ramp(34.5 - az, 0, 2)
gr = np.stack([np.ones_like(X), -(Rg(Hh + e, az) - Rg(Hh - e, az)), -sg * (Rg(Hh, az + e) - Rg(Hh, np.abs(az - e)))], 1); print('glass'); apply(sel, w, 'x', Rg(Hh, az), gr)

X[(X < 0)] = 0; X[X > VS['L']] = VS['L']
P = np.stack([-(X / s + x0), Hh / s + y0, -Z / s], 1).astype(np.float32); N = np.stack([-n[:, 0], n[:, 1], -n[:, 2]], 1).astype(np.float32)
# re-unwrap; faces keep their order, so the old UVs stay addressable per corner
used, I = np.unique(I, return_inverse=True); I = I.reshape(-1, 3); P, N = P[used], N[used]
key3 = np.round(np.c_[P * 1e5, N * 50]).astype(np.int64); _, first, inv = np.unique(key3, axis=0, return_index=True, return_inverse=True); inv = inv.ravel()
at = xatlas.Atlas(); at.add_mesh(P[first], inv[I].astype(np.uint32), N[first])
co = xatlas.ChartOptions(); co.max_cost = 4.0; co.normal_seam_weight = 1.0; co.max_iterations = 4
po = xatlas.PackOptions(); po.resolution = 2048; po.padding = 10; po.bilinear = True; po.bruteForce = False
lo, hi = 20.0, 4000.0; best = None                                    # largest texel density that still fits one 2048 atlas
at.generate(co, po)
print('atlas', at.width, at.height, 'pages', at.atlas_count, 'charts', at.chart_count, 'use', round(float(np.mean(at.utilization)), 2))
vm, idx, uv = at[0]
np.c_[OX, OH][used][first][vm].astype(np.float32).tofile(pre + '_old.bin')
CU.astype(np.float32).tofile(pre + '_ouv.bin'); P[first][vm].tofile(pre + '_pos.bin'); N[first][vm].tofile(pre + '_nrm.bin'); uv.astype(np.float32).tofile(pre + '_uv.bin'); idx.astype(np.uint32).tofile(pre + '_idx.bin')
