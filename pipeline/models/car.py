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
import xatlas
from texlib import raster, spread
pre, base_p, mr_p, key, outp = sys.argv[1:6]
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', 'preview_snippet.html'), encoding='utf8').read(); i = src.index('{', src.index('const MSPEC')); S = json.JSONDecoder().raw_decode(src[i:])[0][key]
C = json.load(open(os.path.join(HERE, 'cars.json')))[key]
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
# wheels to their measured places and size (round), the rest of the body follows smoothly; heights by the measured points in cars.json
(m0, m1), Rm = C['wheels'], C['tyre']; (w0, w1), t = S['wheels'], S['tire']; q = Rm + 4
wh = np.min([np.hypot(X - m, H - Rm) for m in (m0, m1)], 0) < Rm + .8
g = np.arange(-20, L + 21.); gx = ndimage.gaussian_filter1d(np.interp(g, [-20, 0, m0 - q, m0 + q, m1 - q, m1 + q, L, L + 20], [-20, 0, w0 - q, w0 + q, w1 - q, w1 + q, L, L + 20]), 3)
hy = np.interp(H, *C['heights']); fh = (np.interp(H + 1, *C['heights']) - np.interp(H - 1, *C['heights'])) / 2; fx = np.interp(X, g, np.gradient(gx))
k = t / Rm; near = np.abs(X - m0) < np.abs(X - m1)
X = np.where(wh, np.where(near, w0 + (X - m0) * k, w1 + (X - m1) * k), np.interp(X, g, gx)); H = np.where(wh, H * k, hy)
n2 = np.stack([n[:, 0] / fx, n[:, 1] / np.maximum(fh, .1), n[:, 2]], 1); n2[wh] = n[wh]; n = n2 / (np.linalg.norm(n2, axis=1, keepdims=True) + 1e-12)
X = np.clip(X, 0, L); print(f'{key}: height {H.max():.1f} in (measured {S["H"]}), half width without mirrors {np.percentile(np.abs(Z), 99):.1f}')
# panes: one smooth curved surface each (the modelled ones are wavy, which shows in reflections). Glass triangles get vertices of their own.
tx = np.asarray(Image.open(base_p).convert('L')).astype(np.float32) / 255; cu = (OUV[:, [0, 0, 1]] * .6 + OUV[:, [1, 2, 2]] * .4).reshape(-1, 2)
dark = (ndimage.map_coordinates(tx, [cu[:, 1] * tx.shape[0] - .5, cu[:, 0] * tx.shape[1] - .5], order=1, mode='nearest') < .3).reshape(-1, 3).sum(1) >= 2
for ax, sd, a, b, lo, hi, zm in C['panes']:
    for side in ((1, -1) if ax == 'z' else (1,)):
        pick = lambda x_, h_, z_: (z_ * side, x_) if ax == 'z' else (x_, z_)
        c3 = [q_[I].mean(1) for q_ in (X, H, Z)]; v, u = pick(*c3); hc = c3[1]; e1, e2 = [np.stack([q_[I[:, i_]] - q_[I[:, 0]] for q_ in (X, H, Z)], 1) for i_ in (1, 2)]; gn = np.cross(e1, e2); ar = np.linalg.norm(gn, axis=1); gn /= ar[:, None] + 1e-12
        f = gn[:, 2] * side if ax == 'z' else gn[:, 0] * sd
        m = dark & (u > a) & (u < b) & (hc > lo) & (hc < hi) & (f > .45) & ((v > zm) if ax == 'z' else ((v > zm) if sd > 0 else (v < zm)))
        c0, c1 = (a + b) / 2, (lo + hi) / 2; A = lambda u_, h_: (lambda U, V: np.stack([np.ones_like(U), U, V, U * U, U * V, V * V], -1))((u_ - c0) / 20, (h_ - c1) / 10); ok = m.copy(); sw = np.sqrt(ar)
        for _ in range(8): c = np.linalg.lstsq(A(u[ok], hc[ok]) * sw[ok, None], v[ok] * sw[ok], rcond=None)[0]; r = v - A(u, hc) @ c; ok = m & (np.abs(r) < max(.25, 2 * np.median(np.abs(r[ok]))))
        m &= np.abs(r) < 1.2; vs, loc = np.unique(I[m], return_inverse=True); base_i = len(X); V_, Uv = pick(X[vs], H[vs], Z[vs]); Hv = H[vs]; new = A(Uv, Hv) @ c; new = np.where(np.abs(new - V_) < 1.5, new, V_)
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
lampb = anyb('lamps'); li = np.zeros((SZ, SZ), bool); li[got] = lampb & ((lum < .9) | (sat > .1)); lamp = ndimage.binary_opening(ndimage.binary_closing(li, iterations=5), iterations=3)[got] & lampb & ((lum > .15) | (sat > .12))   # lens and reflector, not the white paint round them
under = (ny < -.5) & (h < 24)
force = anyb('paint') & ~wheel                                       # smears on the tailgate and the like
glass = anyb('glass') & (lum < .4) & (sat < .15) & (ny < .75); pillar = anyb('pillars') & (lum < .4)
glass &= ~pillar
share = np.clip((lum - .3) / .45, 0, 1) * (sat < .14) * ~wheel * ~lamp * ~under * ~glass; share = np.maximum(share, force).astype(np.float32)
own = np.where((share > .02)[:, None], np.minimum(col, .12), col); own[glass] = [.035, .04, .045]; own[pillar] = .07; own[under] = .06
rough = np.clip(rough, .45, 1) * (1 - share) + .3 * share; rough[glass] = .06; rough[lamp] = .12; cc = np.maximum(share, (glass | lamp))
lin = np.clip(own, 0, 1) ** 2.2 * (1 - share[:, None])
ob, om = np.zeros((SZ, SZ, 3), np.float32), np.zeros((SZ, SZ, 3), np.float32); ob[got] = lin ** (1 / 2.2); om[got] = np.stack([cc, rough, share], 1)
for a, nm in ((ob, 'base'), (om, 'mr')): Image.fromarray((np.clip(spread(a, got), 0, 1) * 255).astype(np.uint8)).save(f'{outp}_{nm}.png')
print('paint share', round(float((share > .5).mean()), 2), 'glass', round(float(glass.mean()), 3), 'lamps', round(float(lamp.mean()), 3))
