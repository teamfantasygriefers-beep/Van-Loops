"""True smooth panels for van bodies: mesh splitting and robust fitted surfaces (used by car.py; panels.py has the older copy)."""
import numpy as np
from scipy import ndimage
ramp = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1))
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

def cut(P, N, I, CU, h0):
    """put vertices exactly on the height h0 (P[:, 1]): every triangle that crosses it is sliced along it"""
    d = P[:, 1] - h0; d = np.where(np.abs(d) < .02, 0, d); s = np.sign(d)[I]; cr = (s.min(1) < 0) & (s.max(1) > 0); P, N = list(P), list(N); new = {}; F, C = [I[~cr]], [CU[~cr]]; f2, c2 = [], []
    def mid(a, b, ca, cb):
        t = d[a] / (d[a] - d[b]); k = (min(a, b), max(a, b))
        if k not in new: new[k] = len(P); P.append(P[a] + (P[b] - P[a]) * t); q = N[a] + (N[b] - N[a]) * t; N.append(q / (np.linalg.norm(q) + 1e-12))
        return new[k], ca + (cb - ca) * t
    for v, c, g in zip(I[cr], CU[cr], s[cr]):
        z = np.flatnonzero(g == 0)
        if len(z): i = z[0]; v, c = np.roll(v, -i), np.roll(c, -i, 0); m, cm = mid(v[1], v[2], c[1], c[2]); f2 += [[v[0], v[1], m], [v[0], m, v[2]]]; c2 += [[c[0], c[1], cm], [c[0], cm, c[2]]]; continue
        i = int(np.flatnonzero(g == (-1 if (g < 0).sum() == 1 else 1))[0]); v, c = np.roll(v, -i), np.roll(c, -i, 0)
        m1, c1 = mid(v[0], v[1], c[0], c[1]); m2, c2_ = mid(v[0], v[2], c[0], c[2]); f2 += [[v[0], m1, m2], [m1, v[1], v[2]], [m1, v[2], m2]]; c2 += [[c[0], c1, c2_], [c1, c[1], c[2]], [c1, c[2], c2_]]
    if f2: F.append(np.array(f2)); C.append(np.array(c2))
    return np.array(P), np.array(N), np.concatenate(F).astype(np.int64), np.concatenate(C)
