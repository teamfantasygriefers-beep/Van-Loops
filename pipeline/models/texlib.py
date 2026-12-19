"""Texture helpers shared by bake.py (vans) and car.py."""
import numpy as np
from scipy import ndimage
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
