"""Rear doors for every van: plain paint first, then the door edges, hinges, framed glass, handle, blank plate and high brake
light drawn at real inches (z across, driver side negative; h from the ground). Used by car.py and bake.py; sizes per van below."""
import numpy as np
# bottom: door bottom / bumper top. edge: half width of the door pair (beside the lamps). glass: [bottom, top]. lamp: [inner z, bottom, top].
# white: reversing lamp band to draw when the model's lamp is broken up. handle: [z, h, half width, half height]. plate: [z, h] of its centre
REAR = {
    'transit': dict(bottom=28.5, edge=30.8, top=76.6, glass=[49, 72.5], lamp=[31.4, 31, 57], handle=[5.2, 42, 3.2, .8], plate=[-16, 36.5], stop=78.6),
    'transit_mid': dict(bottom=28.5, edge=33, top=88.5, glass=[49, 76], lamp=[34.3, 30, 55], handle=[5.2, 42, 3.2, .8], plate=[-16, 36.5], stop=91.5),
    'transit_high': dict(bottom=31, edge=32.3, top=96, glass=[49, 76], lamp=[33.3, 31, 56], handle=[5.2, 42, 3.2, .8], plate=[-16, 37.5], stop=99.5),
    'sprinter': dict(bottom=24.5, edge=32.2, top=96, glass=[52, 79], lamp=[33, 25, 49], white=[34, 39], handle=[5.5, 43.5, 3.6, .8], plate=[-16, 32], stop=99.5),
    'promaster': dict(bottom=24, edge=31.2, top=95, glass=[51, 76], lamp=[32, 31, 53], white=[36, 41], handle=[0, 43.5, 1.7, 4], plate=[-16, 33], stop=98.5),
}
def box(u, v, c, r):
    """signed distance to a rounded box; c = centre u, centre v, half width, half height"""
    a, b = np.abs(u - c[0]) - c[2] + r, np.abs(v - c[1]) - c[3] + r
    return np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0) - r
def paint(key, x, h, z, nx, own, share, rough, cc):
    """draw over the finished layers (own colour, paint share, roughness, clear coat); returns them"""
    D = REAR[key]; az = np.abs(z); back = (nx < -.5) & (x < 14); near = x < 14; own, share, rough, cc = own.copy(), share.astype(np.float32).copy(), rough.copy(), cc.copy(); li, l0, l1 = D['lamp']
    hs = np.arange(20., 112.); sel = near & (nx < -.3); hw = np.array([np.percentile(az[sel & (np.abs(h - q) < 1.5)], 99) if (sel & (np.abs(h - q) < 1.5)).sum() > 20 else np.nan for q in hs]); ok = ~np.isnan(hw); hw = np.interp(h, hs[ok], hw[ok])
    edge = np.minimum(D['edge'], hw - 4.2)                       # the doors narrow with the body above the lamps
    def coat(m, a=None):
        own[m] = 0; share[m] = 1; rough[m] = .3; cc[m] = 1
    coat(near & (h > l1 + .4) | back & (h > D['bottom']) & (az < li - .2))                     # plain paint: door skins, pillars beside the glass
    lamp = near & ((nx < -.15) | (x < (7 if 'white' in D else 0))) & (az > li) & (h > l0) & (h < l1); sat = own.max(1) - own.min(1)
    if 'white' in D:
        own[lamp] = [.62, .03, .03]; w = lamp & (h > D['white'][0]) & (h < D['white'][1]); own[w] = [.8, .8, .8]
    else: bad = lamp & (share > .05); own[bad] = [.8, .8, .8]; own[bad & ((h < l0 + 5) | (h > l1 - 9))] = [.6, .03, .03]      # paint that leaked into the lens
    share[lamp] = 0; rough[lamp] = .12; cc[lamp] = 1
    lip = near & (h < D['bottom']) & (h > D['bottom'] - 3.5) & (nx < .3) & (az < li) & (share > .02); share[lip] = 0; own[lip] = .05; rough[lip] = .7; cc[lip] = 0      # clean edge on top of the bumper
    def lay(d, c, r, clear, sel, soft=.3):
        a = np.where(sel, np.clip(.5 - d / soft, 0, 1), 0); m = a > .02
        s0 = share[m]; own[m] = np.where((s0 > .5)[:, None], np.array(c), own[m] * (1 - a[m, None]) + np.array(c) * a[m, None]); share[m] = s0 * (1 - a[m]); rough[m] = rough[m] * (1 - a[m]) + r * a[m]; cc[m] = cc[m] * (1 - a[m]) + clear * a[m]
    b, t = D['bottom'] + .8, D['top']; door = back & (h > b - .5)
    lay(az - .24, [.07] * 3, .6, 0, door & (h < t)); g = np.maximum(az - edge, np.maximum(h - t, b - h)); lay(np.abs(g) - .2, [.07] * 3, .6, 0, back & (h > b - .6))          # centre gap, then round the pair
    for q in (D['glass'][1] + 3.5 if t - D['glass'][1] > 8 else D['glass'][1] - 2, D['glass'][0] - 5 if D['glass'][0] - 5 > l1 else l1 + 2.2):      # hinges on the outer edges
        lay(box(az - edge, h, [.2, q, 1.1, 1.9], .5), [.05] * 3, .5, 0, back)
    lo, hi = D['glass']; zo = np.minimum(edge - 3, D['edge'] - 3.5); c = [(2.8 + zo) / 2, (lo + hi) / 2, (zo - 2.8) / 2, (hi - lo) / 2]; a_ = box(az, h, c, 3.); lay(a_ - .7, [.03] * 3, .6, 0, back); lay(a_, [.035, .04, .045], .06, 1, back)
    zc, hc = D['plate']; lay(np.abs(box(z, h, [zc, hc + .7, 9.5, 5.4], 1.4)) - .16, [.1] * 3, .6, 0, back); lay(box(z, h, [zc, hc + 4.4, 7, .8], .5), [.05] * 3, .5, 0, back); lay(box(z, h, [zc, hc - .5, 6, 3], .4), [.74] * 3, .45, 0, back)     # recess, light bar, blank plate
    lay(box(z, h, D['handle'], .6), [.04] * 3, .45, .3, back); lay(box(z, h, [0, D['stop'], 6.5, .75], .5), [.5, .02, .02], .15, 1, near & (nx < -.25))
    return own, share, rough, cc
