"""Clean a Meshy car (SUV, truck): fit it to the measured outline (MSPEC in ../preview_snippet.html), new UV atlas, paint taken out of the texture.

Simpler than the vans (panels.py + bake.py): made from a reference picture, its windows, doors and seams are already right, so they stay.
Shading comes from the full-detail mesh (src/<key>.hi.npz: its points and normals), averaged over about an inch, so slimming the mesh leaves no dents; the panes are snapped to
smooth surfaces. Same output as bake.py: base colour without the paint + mask (R clear coat, G roughness, B paint).

usage: car.py <prefix> <base image> <mr image> <key> <out prefix>     needs <prefix>_{pos,nrm,uv,idx}.bin from dump.mjs
"""
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
import xatlas
import rear
from panelfit import ramp, split, separable
from texlib import raster, spread
pre, base_p, mr_p, key, outp = sys.argv[1:6]
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', 'preview_snippet.html'), encoding='utf8').read(); C = json.load(open(os.path.join(HERE, 'cars.json')))[key]; VAN = C.get('van'); i = src.index('{', src.index('const VSPEC' if VAN else 'const MSPEC')); S = json.JSONDecoder().raw_decode(src[i:])[0][VAN['spec'] if VAN else key]
if VAN: HT = max(p[1] for p in S['roofs'][VAN['roof']])
rd = lambda n, t, k: np.fromfile(f'{pre}_{n}.bin', t).reshape(-1, k)
P = rd('pos', np.float32, 3).astype(float); N = rd('nrm', np.float32, 3).astype(float); UV = rd('uv', np.float32, 2).astype(float); I = rd('idx', np.uint32, 3)
# shading from the full-detail mesh, per triangle corner: the average of its normals near the corner that agree with the triangle, so creases stay sharp.
# Corners of one vertex that nearly agree share a normal (no seams on smooth panels), the others split the vertex.
OUV = UV[I]; U_, inv = np.unique(np.round(P * 1e5).astype(np.int64), axis=0, return_index=True, return_inverse=True)[1:]; P, I = P[U_], inv.ravel()[I]
good = (I[:, 0] != I[:, 1]) & (I[:, 1] != I[:, 2]) & (I[:, 0] != I[:, 2]); I, OUV = I[good], OUV[good]
hi_ = np.load(os.path.join(HERE, 'src', key + '.hi.npz')); Ph = hi_['p'] / 65535 * (hi_['hi'] - hi_['lo']) + hi_['lo']; Nh = hi_['n'] / 127; e_ = 1.1 * np.ptp(P[:, 0]) / S['L']; tree = cKDTree(Ph)
def near_mean(d, j, ref, lo, hi, sig):
    ok = j < len(Ph); nn = Nh[np.where(ok, j, 0)]; w = ok * np.exp(-(np.where(ok, d, 0) / sig) ** 2) * np.clip(((nn * ref[:, None]).sum(2) - lo) / (hi - lo), 0, 1)
    a = (nn * w[..., None]).sum(1); l = np.linalg.norm(a, axis=1, keepdims=True); return np.where(l > 1e-6, a / np.maximum(l, 1e-6), ref)
fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-20
d, j = tree.query(P[I].mean(1), k=60, distance_upper_bound=2.5 * e_, workers=-1); fr = near_mean(d, j, fn, .3, .6, e_)
d, j = tree.query(P, k=160, distance_upper_bound=2.5 * e_, workers=-1); cn = np.stack([near_mean(d[I[:, c]], j[I[:, c]], fr, .7, .9, e_) for c in range(3)], 1).reshape(-1, 3)
vert = I.ravel(); order = np.argsort(vert, kind='stable'); cid = np.zeros(len(vert), int); reps, sums, owner = [], [], []; last = -1; mine = []
for q_ in order:
    if vert[q_] != last: last = vert[q_]; mine = []
    for r_ in mine:
        if cn[q_] @ reps[r_] > .955: sums[r_] += cn[q_]; cid[q_] = r_; break
    else: mine.append(len(reps)); cid[q_] = len(reps); reps.append(cn[q_]); sums.append(cn[q_].copy()); owner.append(last)
P = P[owner]; N = np.array(sums); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12; I = cid.reshape(-1, 3)
# inches, forward +x, passenger side +z
L = S['L']; s = L / np.ptp(P[:, 0]); x0, y0 = (-P[:, 0]).min(), P[:, 1].min()
X, H, Z = (-P[:, 0] - x0) * s, (P[:, 1] - y0) * s, -P[:, 2] * s; n = np.stack([-N[:, 0], N[:, 1], -N[:, 2]], 1)
if 'wide' in C: Z = Z * C['wide']; n[:, 2] /= C['wide']; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12      # the picture's van came out too narrow for its length
# wheels to their measured places and size (round), the rest of the body follows smoothly; heights by the measured points in cars.json
(m0, m1), Rm = C['wheels'], C['tyre']; (w0, w1), t = S['wheels'], S['tire']; q = Rm + 4
if VAN:      # finer mesh on the cargo body and roof, so fitted panels curve smoothly
    for _ in range(6):
        fine = (X > 1) & (X < 178) & (H > 14) & (np.abs(Z) > 20) | (H > H.max() - 14) & (X < 178) | (X < 14) & (H > 26)
        Q, n, I, OUV = split(np.stack([X, H, Z], 1), n, I, OUV, fine, 6); X, H, Z = Q.T
        top = H > H.max() - 14; Q, n, I, OUV = split(np.stack([X, H, Z], 1), n, I, OUV, top & (np.abs(Z) > 22), 2.6); X, H, Z = Q.T
wh = np.min([np.hypot(X - m, H - Rm) for m in (m0, m1)], 0) < Rm + .8
mid = C.get('at', [[], []]); g = np.arange(-20, L + 21.); gx = ndimage.gaussian_filter1d(np.interp(g, [-20, 0, m0 - q, m0 + q, *mid[0], m1 - q, m1 + q, L, L + 20], [-20, 0, w0 - q, w0 + q, *mid[1], w1 - q, w1 + q, L, L + 20]), 3)
hm = PchipInterpolator(*C['heights']); hy = hm(H); fh = (hm(H + .5) - hm(np.maximum(H - .5, 0))) / (H + .5 - np.maximum(H - .5, 0)); fx = np.interp(X, g, np.gradient(gx))
k = t / Rm; near = np.abs(X - m0) < np.abs(X - m1)
X = np.where(wh, np.where(near, w0 + (X - m0) * k, w1 + (X - m1) * k), np.interp(X, g, gx)); H = np.where(wh, H * k, hy)
n2 = np.stack([n[:, 0] / fx, n[:, 1] / np.maximum(fh, .1), n[:, 2]], 1); n2[wh] = n[wh]; n = n2 / (np.linalg.norm(n2, axis=1, keepdims=True) + 1e-12)
if VAN:      # the windshield and roof front onto the measured line: each height shifts by what its front edge is off, fading to nothing at the B-pillar
    top = np.array([q_ for q_ in S['roofs'][VAN['roof']] + S['ws'] if q_[0] > 155]); top = top[np.argsort(top[:, 1])]; tall = VAN['roof'] != 'low'; hs = np.arange(S['ws'][0][1], S['ws'][1][1] if tall else HT - .3, .5); tx_ = np.interp(hs, top[:, 1], top[:, 0])
    b_ = np.array([(i_, j_, 8 - i_ - j_) for i_ in range(9) for j_ in range(9 - i_)]) / 8; ct = I[(np.abs(Z[I]).min(1) < 14) & (X[I].max(1) > 140)]; sx, sh_, sz = [(b_ @ q_[ct].T).ravel() for q_ in (X, H, Z)]; sk = np.abs(sz) < 14     # points all over the centre strip
    mx = np.array([np.percentile(sx[sk & (np.abs(sh_ - q_) < .6)], 99) for q_ in hs]); dx = ndimage.gaussian_filter1d(tx_ - mx, 2); b0 = S['seams']['bpillar'] + 2
    sh = lambda h_: np.interp(h_, np.r_[hs[0] - 8, hs], np.r_[0, dx]); fr = np.interp(H, hs, mx); u_ = np.clip((X - b0) / (fr - b0), 0, 1) * ~wh; d_ = sh(H); dh = (sh(H + .5) - sh(H - .5)) * u_; gx_ = 1 + d_ / (fr - b0) * ((u_ > 0) & (u_ < 1))
    X = X + d_ * u_; n = np.stack([n[:, 0] / gx_, n[:, 1] - n[:, 0] * dh / gx_, n[:, 2]], 1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12; print('windshield moved up to', np.abs(dx).max().round(1), 'in')
if VAN and tall:      # the brow over the cab: each column's top onto the measured roof line, fading to nothing at the window tops
    xt = S['ws'][1][0] + 2; g_ = np.arange(90., xt); ct = I[(np.abs(Z[I]).min(1) < 14) & (H[I].max(1) > 72)]; sx, sh_, sz = [(b_ @ q_[ct].T).ravel() for q_ in (X, H, Z)]; sk = np.abs(sz) < 14
    raw = np.array([np.percentile(sh_[sk & (np.abs(sx - q_) < .8)], 99.5) for q_ in g_]); tl = np.array(sorted(S['roofs'][VAN['roof']] + S['ws'])); df = ndimage.gaussian_filter1d((np.interp(g_, tl[:, 0], tl[:, 1]) - raw) * ramp(g_, 90, 105) * ramp(xt - g_, 0, 5), 2)
    rw = lambda x_: np.interp(x_, g_, raw); dd = lambda x_, h_: np.interp(x_, g_, df, 0, 0) * np.clip((h_ - 70) / np.maximum(rw(x_) - 70, 4), 0, 1.1); kh = 1 + dd(X, H + .5) - dd(X, H - .5); kx = (dd(X + .5, H) - dd(X - .5, H)); n = np.stack([n[:, 0] - n[:, 1] * kx / kh, n[:, 1] / kh, n[:, 2]], 1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12; H = H + dd(X, H); print('brow moved up to', np.abs(df).max().round(1), 'in')
X = np.clip(X, 0, L); print(f'{key}: height {H.max():.1f} in (measured {S.get("H") or max(p[1] for p in S["roofs"][VAN["roof"]])}), half width without mirrors {np.percentile(np.abs(Z), 99):.1f}')
if VAN:      # the cargo sides, the roof and the rear doors are single pressings: snap them to fitted surfaces. Everything goes by position, so vertices split at creases stay together
    bp = S['seams']['bpillar']; az, sg, hmax = np.abs(Z), np.sign(Z), H.max(); arch = np.min([np.hypot(X - w, H - t) for w in (w0, w1)], 0) - S['arch']; arch[wh] = -9; e = .5
    f_ = (n[:, 2] * sg > .8) & (X > 5) & (X < bp - 3) & (H > 13) & (H < hmax - 3) & (arch > 8); hr = (9., hmax)
    rough = separable(H[f_], X[f_], az[f_], hr, (0, bp), 2.5, 25, .5); f_ &= az > rough(H, X) - 2; F = separable(H[f_], X[f_], az[f_], hr, (0, bp), 3.0, 22, .3)
    m = (np.abs(az - F(H, X)) < 3.5) & (X > 4) & (X < bp) & (H > 11) & (H < hmax - 2)
    w = ramp(X, 4, 9) * ramp(bp - X, .5, 4) * ramp(H, 11, 15) * ramp(hmax - 2 - H, 0, 2) * ramp(arch, *VAN.get('archBlend', [4, 9])) * m
    gr = np.stack([-(F(H, X + e) - F(H, X - e)), -(F(H + e, X) - F(H - e, X)), sg], 1); gr /= np.linalg.norm(gr, axis=1, keepdims=True)
    print('sides moved', np.percentile(np.abs(az - F(H, X))[w > .9], [50, 95]).round(2)); Z = Z * (1 - w) + sg * F(H, X) * w; n = n * (1 - w[:, None]) + gr * w[:, None]; az = np.abs(Z)
    xr = 118 if tall else 160; f_ = (n[:, 1] > .9) & (H > hmax - 5) & (az < 28) & (X > 8) & (X < xr); G = separable(az[f_], X[f_], H[f_], (0, 30), (0, xr + 2), 4, 18, .3)
    w = ramp(29 - az, 0, 6) * ramp(X, 8, 16) * ramp(xr - X, 0, 12) * (np.abs(H - G(az, X)) < 2.5)
    gr = np.stack([-(G(az, X + e) - G(az, X - e)), np.ones_like(X), -sg * (G(az + e, X) - G(np.abs(az - e), X))], 1); gr /= np.linalg.norm(gr, axis=1, keepdims=True)
    print('roof moved', np.percentile(np.abs(H - G(az, X))[w > .9], [50, 95]).round(2)); H = H * (1 - w) + G(az, X) * w; n = n * (1 - w[:, None]) + gr * w[:, None]
    f_ = (n[:, 0] < -.8) & (X < 12) & (H > 32) & (H < HT - 3.4) & (az < 30); R = separable(H[f_], az[f_], X[f_], (28, HT - 1), (0, 32), 4, 8, .3)
    w = ramp(H, 30, 34) * ramp(HT - 2.4 - H, 0, 2) * ramp(31 - az, 0, 3) * (np.abs(X - R(H, az)) < 2.5) * (X < 14)
    gr = np.stack([-np.ones_like(X), R(H + e, az) - R(H - e, az), sg * (R(H, az + e) - R(H, np.abs(az - e)))], 1); gr /= np.linalg.norm(gr, axis=1, keepdims=True)
    print('rear moved', np.percentile(np.abs(X - R(H, az))[w > .9], [50, 95]).round(2)); X = X * (1 - w) + R(H, az) * w; n = n * (1 - w[:, None]) + gr * w[:, None]; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
if VAN:      # cab doors: one smooth skin below the windows (the dents round the handle go; the handle is drawn back below)
    f_ = (n[:, 2] * sg > .75) & (X > bp + 1) & (X < 188) & (H > 14) & (H < 43) & (arch > 6) & (az > 30) & ~wh; D_ = separable(H[f_], X[f_], az[f_], (10, 52), (bp - 4, 192), 4, 9, .3)
    w = ramp(X, bp - 3, bp + 1) * ramp(188 - X, 0, 12) * ramp(H, 12, 15) * ramp(49 + 3 * ramp(166 - X, 0, 8) - H, 0, 3) * ramp(arch, 3, 8) * (np.abs(az - D_(H, X)) < 3) * ~wh
    gr = np.stack([-(D_(H, X + e) - D_(H, X - e)), -(D_(H + e, X) - D_(H - e, X)), sg], 1); gr /= np.linalg.norm(gr, axis=1, keepdims=True)
    print('cab doors moved', np.percentile(np.abs(az - D_(H, X))[w > .9], [50, 95]).round(2)); Z = Z * (1 - w) + sg * D_(H, X) * w; n = n * (1 - w[:, None]) + gr * w[:, None]; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    if tall:      # the brow over the cab: shading from its own shape (the stretch to the measured line skewed it), evened out widely
        Q = np.stack([X, H, Z], 1); fn = np.cross(Q[I[:, 1]] - Q[I[:, 0]], Q[I[:, 2]] - Q[I[:, 0]]); _, wd = np.unique(np.round(Q, 2), axis=0, return_inverse=True); wd = wd.ravel(); g_n = np.zeros((wd.max() + 1, 3))
        for c_ in range(3): np.add.at(g_n, wd[I[:, c_]], fn)
        g_n = g_n[wd]; g_n /= np.linalg.norm(g_n, axis=1, keepdims=True) + 1e-12; wt = S['ws'][1][1]; B_ = (X > bp + 1.5) & (X < S['ws'][1][0] + 4) & (H > wt - .5) & ((n * g_n).sum(1) > -.2); z_ = np.where(B_)[0]; tr_ = cKDTree(Q[z_]); m_ = g_n[z_]
        for _ in range(4):
            d, j = tr_.query(Q[z_], k=80, distance_upper_bound=13, workers=-1); ok_ = j < len(z_); nn = m_[np.where(ok_, j, 0)]; ww = ok_ * np.exp(-(np.where(ok_, d, 0) / 5.5) ** 2) * np.clip(((nn * m_[:, None]).sum(2) - .45) / .3, 0, 1); a_ = (nn * ww[..., None]).sum(1); m_ = a_ / (np.linalg.norm(a_, axis=1, keepdims=True) + 1e-12)
        w = (ramp(X[z_], bp + 1, bp + 8) * ramp(H[z_], wt - .5, wt + 1.5))[:, None]; n[z_] = n[z_] * (1 - w) + m_ * w; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    # hood, fenders and wheel-arch skins: even out the shading between neighbours that face nearly the same way (paint only; creases stay)
    tx_ = np.asarray(Image.open(base_p).convert('L')).astype(np.float32) / 255; vl = np.zeros(len(X)); vl[I.ravel()] = ndimage.map_coordinates(tx_, [OUV[..., 1].ravel() * tx_.shape[0] - .5, OUV[..., 0].ravel() * tx_.shape[1] - .5], order=1, mode='nearest')
    lit = (vl > .6) & ~wh; arch_ = np.min([np.hypot(X - w_, H - t) for w_ in (w0, w1)], 0); zone = np.where(lit & (H > 12) & ((X > 186) & (H < 62) | (arch_ < S['arch'] + 12) & (az > 28)))[0]; li_ = np.where(lit)[0]; Q = np.stack([X, H, Z], 1); tr_ = cKDTree(Q[li_])
    for _ in range(3):
        d, j = tr_.query(Q[zone], k=60, distance_upper_bound=7, workers=-1); ok_ = j < len(li_); nn = n[li_[np.where(ok_, j, 0)]]; ww = ok_ * np.exp(-(np.where(ok_, d, 0) / 3.2) ** 2) * np.clip(((nn * n[zone][:, None]).sum(2) - .72) / .15, 0, 1); a_ = (nn * ww[..., None]).sum(1); l_ = np.linalg.norm(a_, axis=1, keepdims=True); n[zone] = np.where(l_ > 1e-6, a_ / np.maximum(l_, 1e-6), n[zone])
    # hood edge and bumper: shading that points away from its own surface is replaced by the surface's
    Q = np.stack([X, H, Z], 1); fn = np.cross(Q[I[:, 1]] - Q[I[:, 0]], Q[I[:, 2]] - Q[I[:, 0]]); fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12; dt = (n[I] * fn[:, None]).sum(2); fn *= np.sign(np.median(dt)); dt *= np.sign(np.median(dt))
    q_ = (VAN['spec'] == 'transit') & (X > 222) & (H > 14) & (H < 24) & (np.abs(Z) < 28) & (n[:, 1] < -.4); n[q_] += [1.5, .4, 0]; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12      # the fold over the lower grille faces the ground and shows as black wedges
    cx, ch = X[I].mean(1), H[I].mean(1); bf = ((cx > 190) & (ch > 45) | (cx > 205) & (ch > 8) & (ch < 30)) & ~wh[I].any(1); hood = (cx > 200) & (cx < 224) & (ch > 46) & (fn[:, 1] > .85); bad = ((dt < .45) | hood[:, None] & (dt < .95)) & bf[:, None]; fi, co_ = np.where(bad); k0 = len(X)
    src_ = I[fi, co_]; X, H, Z, wh = np.r_[X, X[src_]], np.r_[H, H[src_]], np.r_[Z, Z[src_]], np.r_[wh, wh[src_]]; n = np.r_[n, fn[fi]]; I[fi, co_] = k0 + np.arange(len(fi)); print('shading fixed on', len(fi), 'corners')
if 'skin' in C:      # trucks: the sides and the tailgate onto fitted surfaces (dents, crumpled handles, a letterbox in the tailgate), then evened-out paint shading
    K_ = C['skin']; e = .5; un = lambda a: a / (np.linalg.norm(a, axis=1, keepdims=True) + 1e-12); az, sg = np.abs(Z), np.sign(Z); arch = np.min([np.hypot(X - w_, H - t) for w_ in (w0, w1)], 0) - K_['arch']; arch[wh] = -9
    for a, b, lo, hi in K_['sides']:
        f_ = (n[:, 2] * sg > .7) & (X > a) & (X < b) & (H > lo) & (H < hi) & (arch > 0) & (az > 30); D_ = separable(H[f_], X[f_], az[f_], (lo - 2, hi + 2), (a - 3, b + 3), 4, 10, .3)
        w = ramp(X, a, a + 2) * ramp(b - X, 0, 2) * ramp(H, lo, lo + 2) * ramp(hi - H, 0, 2) * ramp(arch, 0, 4) * (np.abs(az - D_(H, X)) < 2.5) * (az > 28) * ~wh
        gr = un(np.stack([-(D_(H, X + e) - D_(H, X - e)), -(D_(H + e, X) - D_(H - e, X)), sg], 1)); print('side moved', np.percentile(np.abs(az - D_(H, X))[w > .9], [50, 95]).round(2)); Z = Z * (1 - w) + sg * D_(H, X) * w; n = un(n * (1 - w[:, None]) + gr * w[:, None]); az = np.abs(Z)
    if 'tailgate' in K_:
        lo, hi, zm, xm = K_['tailgate']; f_ = (n[:, 0] < -.8) & (X < xm) & (H > lo) & (H < hi) & (az < zm); out = f_ & ((az > 18) | (H < 36) | (H > 48)); R = separable(H[out], az[out], X[out], (lo - 2, hi + 2), (0, zm + 2), 7, 12, .5)
        w = ramp(H, lo, lo + 1.5) * ramp(hi - H, 0, 1) * ramp(zm - az, 0, 2) * (X < xm) * (n[:, 0] < .2)
        gr = un(np.stack([-np.ones_like(X), R(H + e, az) - R(H - e, az), sg * (R(H, az + e) - R(H, np.abs(az - e)))], 1)); print('tailgate moved', np.percentile(np.abs(X - R(H, az))[w > .9], [50, 95]).round(2)); X = X * (1 - w) + R(H, az) * w; n = un(n * (1 - w[:, None]) + gr * w[:, None])
    Q = np.stack([X, H, Z], 1); tx_ = np.asarray(Image.open(base_p).convert('L')).astype(np.float32) / 255; vl = np.zeros(len(X)); vl[I.ravel()] = ndimage.map_coordinates(tx_, [OUV[..., 1].ravel() * tx_.shape[0] - .5, OUV[..., 0].ravel() * tx_.shape[1] - .5], order=1, mode='nearest')
    li_ = np.where((vl > .5) & ~wh)[0]; tr_ = cKDTree(Q[li_])
    for a, b, lo, hi, s_, it in K_['even']:
        zone = li_[(X[li_] > a) & (X[li_] < b) & (H[li_] > lo) & (H[li_] < hi)]
        for _ in range(it):
            d, j = tr_.query(Q[zone], k=80, distance_upper_bound=2.2 * s_, workers=-1); ok_ = j < len(li_); nn = n[li_[np.where(ok_, j, 0)]]; ww = ok_ * np.exp(-(np.where(ok_, d, 0) / s_) ** 2) * np.clip(((nn * n[zone][:, None]).sum(2) - .7) / .15, 0, 1); a_ = (nn * ww[..., None]).sum(1); l_ = np.linalg.norm(a_, axis=1, keepdims=True); n[zone] = np.where(l_ > 1e-6, a_ / np.maximum(l_, 1e-6), n[zone])
# panes: one smooth curved surface each (the modelled ones are wavy, which shows in reflections). Glass triangles get vertices of their own.
tx = np.asarray(Image.open(base_p).convert('L')).astype(np.float32) / 255; cu = (OUV[:, [0, 0, 1]] * .6 + OUV[:, [1, 2, 2]] * .4).reshape(-1, 2)
dark = (ndimage.map_coordinates(tx, [cu[:, 1] * tx.shape[0] - .5, cu[:, 0] * tx.shape[1] - .5], order=1, mode='nearest') < C.get('glassLum', .3)).reshape(-1, 3).sum(1) >= 2
if VAN: cx, ch, cz = [q_[I].mean(1) for q_ in (X, H, Z)]; dark |= (cx > 160) & (ch > VAN['wsTop'][0]) & (ch < VAN['wsTop'][1]) & (np.abs(cz) < VAN['wsTop'][2])
for ax, sd, a, b, lo, hi, zm in C['panes']:
    for side in ((1, -1) if ax == 'z' else (1,)):
        pick = lambda x_, h_, z_: (z_ * side, x_) if ax == 'z' else (x_, z_)
        c3 = [q_[I].mean(1) for q_ in (X, H, Z)]; v, u = pick(*c3); hc = c3[1]; e1, e2 = [np.stack([q_[I[:, i_]] - q_[I[:, 0]] for q_ in (X, H, Z)], 1) for i_ in (1, 2)]; gn = np.cross(e1, e2); ar = np.linalg.norm(gn, axis=1); gn /= ar[:, None] + 1e-12
        f = gn[:, 2] * side if ax == 'z' else gn[:, 0] * sd
        m = dark & (u > a) & (u < b) & (hc > lo) & (hc < hi) & (f > .45) & ((v > zm) if ax == 'z' else ((v > zm) if sd > 0 else (v < zm)))
        c0, c1 = (a + b) / 2, (lo + hi) / 2; A = lambda u_, h_: (lambda U, V: np.stack([np.ones_like(U), U, V, U * U, U * V, V * V], -1))((u_ - c0) / 20, (h_ - c1) / 10); ok = m.copy(); sw = np.sqrt(ar)
        for _ in range(8): c = np.linalg.lstsq(A(u[ok], hc[ok]) * sw[ok, None], v[ok] * sw[ok], rcond=None)[0]; r = v - A(u, hc) @ c; ok = m & (np.abs(r) < max(.25, 2 * np.median(np.abs(r[ok]))))
        if C.get('paneBig') and ax == 'z' and a >= C['paneBig'][1]: m |= (u > a) & (u < b) & (hc > lo) & (hc < hi) & (v > zm) & (f > .9) & (ar / 2 > C['paneBig'][0]) & (np.abs(r) < .7)     # big flat glass triangles with a bright reflection in the texture: [smallest area, panes from this x forward]
        m &= np.abs(r) < C.get('paneTol', 1.2); vs, loc = np.unique(I[m], return_inverse=True); base_i = len(X); V_, Uv = pick(X[vs], H[vs], Z[vs]); Hv = H[vs]; new = A(Uv, Hv) @ c; new = np.where(np.abs(new - V_) < 1.5, new, V_)
        inner = ~np.isin(vs, np.unique(I[~m])); inner &= ~np.isin(np.round(np.c_[X, H, Z][vs] @ [1, 1e3, 1e6], 2), np.round(np.c_[X, H, Z][np.unique(I[~m])] @ [1, 1e3, 1e6], 2)); new = np.where(inner, new, V_)     # the rim stays joined to the frame
        U, V = (Uv - c0) / 20, (Hv - c1) / 10; du, dv = (c[1] + 2 * c[3] * U + c[4] * V) / 20, (c[2] + c[4] * U + 2 * c[5] * V) / 10
        nn = np.stack([-du, -dv, np.ones_like(du)], 1) * [1, 1, 1] if ax == 'z' else np.stack([np.ones_like(du), -dv, -du], 1) * sd
        if ax == 'z': nn[:, 2] *= side
        nn /= np.linalg.norm(nn, axis=1, keepdims=True); Xn, Zn = (X[vs], new * side) if ax == 'z' else (new, Z[vs])
        X, H, Z, n = np.r_[X, Xn], np.r_[H, Hv], np.r_[Z, Zn], np.r_[n, nn]; I[m] = base_i + loc.reshape(-1, 3); print('pane', ax, sd, side, int(m.sum()), 'triangles')
# new atlas with wide gutters; faces keep their order, so the old texture can be sampled through the old UVs
P = np.stack([-(X / s + x0), H / s + y0, -Z / s], 1).astype(np.float32); N = np.stack([-n[:, 0], n[:, 1], -n[:, 2]], 1).astype(np.float32)
_, first, inv = np.unique(np.round(np.c_[P * 1e5, N * 50]).astype(np.int64), axis=0, return_index=True, return_inverse=True)
at = xatlas.Atlas(); at.add_mesh(P[first], inv.ravel()[I].astype(np.uint32), N[first])
co = xatlas.ChartOptions(); co.max_cost = 4.0; co.max_iterations = 4; po = xatlas.PackOptions(); po.resolution = 2048; po.padding = 8; po.bilinear = True
at.generate(co, po); print('atlas', at.width, at.height, 'pages', at.atlas_count, 'charts', at.chart_count); vm, I, UV = at[0]; src_v = first[vm]
P[src_v].tofile(pre + '_pos.bin'); N[src_v].tofile(pre + '_nrm.bin'); UV.astype(np.float32).tofile(pre + '_uv.bin'); I.astype(np.uint32).tofile(pre + '_idx.bin')
X, H, Z, n = X[src_v], H[src_v], Z[src_v], n[src_v]
# carry the textures over
rgb = lambda p: np.asarray(Image.open(p).convert('RGB')).astype(np.float32) / 255
base, mr = rgb(base_p), rgb(mr_p); H0, W0 = base.shape[:2]; oin = raster(OUV, H0, W0)[0] >= 0; SZ = 2048
tri, bary = raster(UV[I].astype(float), SZ, SZ); got = tri >= 0; T, B = I[tri[got]], bary[got]; uv = (OUV[tri[got]] * B[..., None]).sum(1)
def carry(img):
    sy, sx = img.shape[0], img.shape[1]; img = spread(img, oin) if img.shape == base.shape else img
    return np.stack([ndimage.map_coordinates(img[..., c], [uv[:, 1] * sy - .5, uv[:, 0] * sx - .5], order=1, mode='nearest') for c in range(3)], 1)
col, rough = carry(base), carry(mr)[:, 1]; at_ = lambda a: (a[T] * B).sum(1)
x, h, z = at_(X), at_(H), at_(Z); nx, ny, nz = [at_(n[:, c]) for c in range(3)]; az = np.abs(z)
lum, sat = col.mean(1), col.max(1) - col.min(1)
def box(b): return (x > b[0]) & (x < b[1]) & (h > b[2]) & (h < b[3]) & (az >= b[4]) & (az <= b[5])
anyb = lambda k: np.any([box(b) for b in C.get(k, [])] or [np.zeros(len(x), bool)], 0)
wheel = np.min([np.hypot(x - w, h - t) for w in (w0, w1)], 0) < t + .8
lampb = anyb('lamps'); li = np.zeros((SZ, SZ), bool); li[got] = lampb & ((lum < .9) | (sat > .1)); lamp = ndimage.binary_opening(ndimage.binary_fill_holes(ndimage.binary_closing(li, iterations=7)), iterations=3)[got] & lampb & ((lum > .15) | (sat > .12))   # lens and reflector, not the white paint round them
under = (ny < -.5) & (h < (np.where(x > 205, 13, 24) if VAN else 13.5 if 'skin' in C else 24))
noP = anyb('nopaint'); force = anyb('paint') & ~wheel & (np.min([np.hypot(x - w, h - t) for w in (w0, w1)], 0) > (VAN or {}).get('archTrim', 0)) & (~under | (az > 30))                                       # smears on the tailgate and the like
glass = anyb('glass') & (lum < C.get('glassLum', .4)) & (sat < .15) & (ny < (.95 if VAN else .75))
if VAN: glass |= (x > 160) & (nx > .2) & (h > VAN['wsTop'][0]) & (h < VAN['wsTop'][1]) & (np.hypot(np.maximum(az - VAN['wsTop'][2] + 3, 0), np.maximum(h - VAN['wsTop'][1] + 3, 0)) < 3)
pillar = anyb('pillars') & (lum < .4)
glass &= ~pillar
share = np.clip((lum - .3) / .45, 0, 1) * (sat < .14) * ~wheel * ~lamp * ~under * ~glass * ~noP; share = np.maximum(share, force).astype(np.float32)
own = np.where((share > .02)[:, None], np.minimum(col, .12), col); own[glass] = [.035, .04, .045]; own[pillar] = .07; own[under] = .06
if VAN:      # plain cargo sides and rear doors, then the measured seams, the sliding door (passenger side) and the rear glass
    bp, sl, tr = S['seams']['bpillar'], S['seams']['slider'], S['seams']['track']; line = np.zeros(len(x), np.float32); sd = (np.abs(nz) > .6) & (az > 28)
    def draw(d, hw, sel): line[:] = np.maximum(line, np.where(sel, np.clip((hw - d) / .3 + .5, 0, 1), 0))
    archr = np.min([np.hypot(x - w, h - t) for w in (w0, w1)], 0)
    wipe = sd & (x > 9) & (x < bp - 1.2) & (h > S['rocker'] + 1) & (archr > VAN['archTrim']) | (nx < -.5) & (x < 14) & (h > VAN['rearLow']) & (az < 31) | (ny > .6) & (h > HT - 11) & ~((x > bp) & glass)      # the windshield leans back far enough to look like roof
    wipe |= (x > 9) & (x < bp - 1.2) & ((az > 33) & (h > S['rocker'] + 2) & (archr > VAN['archTrim'] + 1) & (ny > -.5) | (h > 76))     # whichever way the little creased bits face
    wipe |= (az > 29) & (x > bp + .5) & (x < 190) & (h > S['rocker'] + 3) & (archr > VAN['archTrim'] + 1) & ((h < 48.5) & (x < 165) | (h < 47) & (lum > .5) & (sat < .14)) & (np.abs(nz) > .5)      # cab door skin: old handle, mirror shadow
    wipe |= (archr > t - .4) & (archr < VAN['archTrim'] + 1.5) & (lum > .5) & (sat < .14) & (az > 28) & (h > S['rocker'] - 1)      # pale lips of the wheel arches
    wipe &= ~lamp; glass &= ~wipe
    share = np.where(wipe, 1, share).astype(np.float32); rough = np.where(wipe, .3, rough); cc = None
    pas = sd & (z > 0) & (h > S['rocker'] + 1.5) & (h < HT - 4); draw(np.abs(x - sl), .22, pas); draw(np.abs(x - bp), .25, sd & (h > S['rocker'] + 1.5) & (h < HT - 4)); draw(np.abs(h - tr[2]), .35, pas & (x > tr[0]) & (x < sl)); draw(np.maximum(np.abs(x - bp + 9) - 4, np.abs(h - 45) - .7), 0, pas)
    a, b, c_ = S['handles'][0]; draw(np.maximum(np.abs(x - (a + b) / 2) - (b - a) / 2, np.abs(h - c_) - .8) if 'upright' not in VAN else np.maximum(np.abs(x - (a + b) / 2) - 1.5, np.abs(h - c_) - 3.6), 0, sd)
    if S.get('strip'): a, b, lo, hi = S['strip']; draw(np.abs(h - (lo + hi) / 2) - (hi - lo) / 2, 0, (np.abs(nz) > .5) & (az > 28) & (x > 9) & (x < 204) & ~lamp)
    q_ = anyb('blank') & (nx < -.3); own[q_] = .06; share[q_] = 0      # no lettering on the bumper
    share *= 1 - line; own = np.where(line[:, None] > .05, .12, own)
if 'skin' in C:
    K_ = C['skin']
    if 'bed' in K_: a, b, lo, hi, zm = K_['bed']; q_ = (x > a) & (x < b) & (h > lo) & (h < hi) & (az < zm) & ~((nx < -.3) & (x < a + 2)); own[q_] = np.minimum(own[q_], .12); share[q_] = 0      # inside of the bed
    q_ = np.any([(x > a) & (x < b) & (h > lo) & (h < hi) & (az < zm) & (ny > .5) for a, b, lo, hi, zm in K_['tops']], 0) & ~glass & ~lamp; share[q_] = 1; own[q_] = 0      # roof and hood: no baked shadows
    for a, b, c_ in S['handles']: q_ = (np.abs(nz) > .5) & (az > 28) & (np.min([np.hypot(x - w, h - t) for w in (w0, w1)], 0) > S['flare'] + .8) & (np.hypot(np.maximum(np.abs(x - (a + b) / 2) - (b - a) / 2 - 3.5, 0), np.maximum(np.abs(h - c_) - 2.5, 0)) < 1.5); share[q_] = 1; own[q_] = 0; q_ &= np.hypot(np.maximum(np.abs(x - (a + b) / 2) - (b - a) / 2 + .7, 0), h - c_) < .8; share[q_] = 0; own[q_] = .1
rough = np.clip(rough, .45, 1) * (1 - share) + .3 * share; rough[glass] = .06; rough[lamp] = .12; rough[under] = .9; cc = np.maximum(share, (glass | lamp)).astype(np.float32)
if VAN: own, share, rough, cc = rear.paint(key, x, h, z, nx, own, share, rough, cc)
lin = np.clip(own, 0, 1) ** 2.2 * (1 - share[:, None])
ob, om = np.zeros((SZ, SZ, 3), np.float32), np.zeros((SZ, SZ, 3), np.float32); ob[got] = lin ** (1 / 2.2); om[got] = np.stack([cc, rough, share], 1)
for a, nm in ((ob, 'base'), (om, 'mr')): Image.fromarray((np.clip(spread(a, got), 0, 1) * 255).astype(np.uint8)).save(f'{outp}_{nm}.png')
print('paint share', round(float((share > .5).mean()), 2), 'glass', round(float(glass.mean()), 3), 'lamps', round(float(lamp.mean()), 3))
