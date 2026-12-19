"""Fit a Meshy van body to the measured outline of the real van (VSPEC in ../preview_snippet.html), tallest roof.

Vertical: in every x column the model's sill, window line, window top and roof go to the measured ones, smoothly in between.
Lengthwise: wheels and B-pillar go to their measured places. Wheels are scaled to the real tyre and stay round.
The app only has to lower the part above the window tops for the shorter roofs (lowering hides flaws, raising would magnify them)."""
import json, os, re
import numpy as np
from scipy import ndimage
from scipy.interpolate import PchipInterpolator
HERE = os.path.dirname(os.path.abspath(__file__))
def spec(key):
    src = open(os.path.join(HERE, '..', 'preview_snippet.html'), encoding='utf8').read(); i = src.index('{', src.index('const VSPEC'))
    return json.JSONDecoder().raw_decode(src[i:])[0][key]
def top_line(S, roof, g):
    """height of the measured outline over x (same rule as rigTop in preview_snippet)"""
    pts = np.array(sorted(S['roofs'][roof] + S['ws'] + S['front'][:5])); return np.interp(np.clip(g, 12, 226), pts[:, 0], pts[:, 1])
def base_roof(S): return max(S['roofs'], key=lambda r: max(p[1] for p in S['roofs'][r]))

def fit(X, H, Z, n, key, m0, m1, fx):
    """X, H, Z: model inches (uniform scale). Returns new X, H, Z, normals and the wheel mask"""
    S = spec(key); L = S['L']; w0, w1 = S['wheels']; t = S['tire']; F = fx['shape']; Rm = F['tyre']; bpT = S['seams']['bpillar']
    a, b = [0, m0 - Rm - 1.5, m0 + Rm + 1.5, F['bp'], m1 - Rm - 1.5, m1 + Rm + 1.5, L], [0, w0 - t - 1.5, w0 + t + 1.5, bpT, w1 - t - 1.5, w1 + t + 1.5, L]
    g = np.arange(0, L + 1.); gx = ndimage.gaussian_filter1d(np.interp(np.arange(-20, L + 21.), [-20] + a + [L + 20], [-20] + b + [L + 20]), 2.5)[20:20 + len(g)]
    # the model's roof line per column
    c = np.abs(Z) < 18; lv = np.array([H[c & (np.abs(X - q) < 2.5)].max() if (c & (np.abs(X - q) < 2.5)).any() else np.nan for q in g]); ok = ~np.isnan(lv)
    lv = np.interp(g, g[ok], lv[ok]); lo, hi = np.searchsorted(gx, [12, 226]); lv = ndimage.gaussian_filter1d(np.interp(g, g[lo:hi], lv[lo:hi]), 1.5)
    tp = ndimage.gaussian_filter1d(top_line(S, base_roof(S), gx), 1.5)
    (xa, ya), (xb, yb) = F['belt']; bm = np.interp(g, [xa, xb, L], [ya, yb, yb - (ya - yb) / (xb - xa) * (L - xb)])
    (ua, va), (ub, vb) = S['win']['belt']; bt = np.interp(gx, [ua, ub, L], [va, vb, vb - (va - vb) / (ub - ua) * (L - ub)])
    hg = np.arange(0, H.max() + 4, .5); M = np.zeros((len(g), len(hg)))
    for i in range(len(g)):
        am, at = min(F['winTop'], lv[i] - 2), min(S['win']['top'], tp[i] - 2); b0, b1 = min(bm[i], am - 4), min(bt[i], at - 4)
        sill = F['sill']; st = S['rocker']
        M[i] = PchipInterpolator([0, sill, b0, am, lv[i], lv[i] + 12], [st - sill * .35, st, b1, at, tp[i], tp[i] + 12 * (tp[i] - at) / (lv[i] - am)])(hg)
    M = ndimage.gaussian_filter1d(M, 2, axis=0)
    f = lambda x, h: ndimage.map_coordinates(M, [np.clip(x, 0, L), np.clip(h, 0, hg[-1]) * 2], order=1, mode='nearest')
    wh = np.min([np.hypot(X - m, H - Rm) for m in (m0, m1)], 0) < Rm + .6
    e = .6; fh = np.maximum((f(X, H + e) - f(X, H - e)) / (2 * e), .12); fxx = (f(X + e, H) - f(X - e, H)) / (2 * e); gp = np.interp(X, g, np.gradient(gx))
    n2 = np.stack([(n[:, 0] - n[:, 1] * fxx / fh) / gp, n[:, 1] / fh, n[:, 2]], 1); n2[wh] = n[wh]; n2 /= np.linalg.norm(n2, axis=1, keepdims=True) + 1e-12
    X2, H2 = np.interp(X, g, gx), f(X, H); k = t / Rm; near = np.abs(X - m0) < np.abs(X - m1)
    X2 = np.where(wh, np.where(near, w0 + (X - m0) * k, w1 + (X - m1) * k), X2); H2 = np.where(wh, H * k, H2)
    return X2, H2, Z, n2, wh
