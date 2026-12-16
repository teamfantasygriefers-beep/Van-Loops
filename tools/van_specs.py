"""Build rig-avatar van specs (in inches, x from the rear bumper, y up from the ground) from
silhouettes measured off scaled side-elevation drawings (van_ref.json) plus hand-read details.
Writes van_specs.json, which the rig builder embeds as VSPEC."""
import json

R = json.load(open("van_ref.json"))


def rnd(pts):
    return [[round(x, 1), round(y, 1)] for x, y in pts]


def scale_rise(pts, y0, k):
    """Stretch the part of a roof profile above height y0 by factor k (taller roofs)."""
    return [[x, y if y <= y0 else y0 + (y - y0) * k] for x, y in pts]


# ---------------------------------------------------------------- Ford Transit 148" (trXL drawing)
T_REAR = [[0.4, 12.5], [-0.3, 13.5], [-0.3, 15.8], [0.1, 16.8], [1.2, 17.4], [1.5, 28.5], [1.9, 36.3], [3.0, 40.0], [3.1, 49.6], [4.5, 55.5], [5.3, 74.1]]
T_FRONT = [[200.6, 54.5], [210.4, 52.9], [219.2, 50.0], [226.3, 46.4], [228.3, 43.8], [230.2, 36.3], [230.7, 28.8], [232.1, 27.5], [233.1, 24.9],
           [232.8, 18.1], [231.6, 14.1], [228.9, 11.5], [223.7, 10.2]]
T_ROOF = {
    # windshield top to the rear corner, per roof height (drawing heights: low 79.6, mid 96.5; high scaled from mid)
    "low": [[174.0, 78.3], [171.8, 79.6], [168.0, 80.4], [160.0, 80.8], [150.0, 80.9], [16.0, 80.6], [11.4, 79.8], [9.1, 78.8], [7.6, 77.2], [6.0, 74.4]],
    "mid": [[174.0, 78.3], [172.1, 80.6], [166.0, 84.8], [159.9, 88.7], [152.9, 92.0], [147.9, 93.6], [136.3, 95.9], [127.0, 96.5], [10.6, 96.7], [7.3, 96.5], [5.6, 94.6], [5.0, 92.9], [5.6, 85.0]],
}
T_ROOF["high"] = scale_rise(T_ROOF["mid"], 78.3, 1.45)
# the high roof's rear corner: keep the rear wall straight up to the new height
T_ROOF["high"] = [p for p in T_ROOF["high"] if p[0] > 9] + [[7.0, 103.6], [5.6, 101.0], [5.4, 92.0]]
T_BOTTOM = [[221.4, 10.0], [210.8, 9.6], [176.6, 10.0], [149.8, 10.0], [148.1, 8.4], [91.2, 8.4], [89.5, 10.0], [62.7, 10.0], [28.5, 10.6], [0.0, 12.9]]
TRANSIT = dict(
    L=233.1, wb=148, wheels=[45.9, 193.9], tire=14.0, arch=16.2, flare=23.5, rocker=10.0,
    ws=[[200.6, 54.5], [174.0, 78.3]],             # windshield base and top (front edge of the A-pillar)
    rear=T_REAR, front=T_FRONT, roofs=T_ROOF, bottom=T_BOTTOM,
    roofSpan={"low": [12, 150], "mid": [12, 127], "high": [12, 127]},
    win=dict(top=76.0, rearEdge=146.0, belt=[[149.0, 51.5], [187.0, 45.5]]),
    seams=dict(bpillar=141.0, slider=82.0, track=[20.0, 82.0, 54.0], doorFront=[[193.0, 50.0], [178.0, 26.0]]),
    cargo=[[18.0, 79.0, 79.0, 52.5], [85.0, 138.0, 78.0, 51.5]],          # rear quarter, slider [x1, x2, top, bottom]
    handles=[[145.0, 152.0, 45.0], [129.0, 137.0, 45.0]],
    mirror=[179.0, 186.5, 44.5, 59.0],
    creases=[[[15.0, 44.0], [100.0, 42.0], [184.0, 39.0]], [[64.0, 22.0], [176.0, 22.0]]],
    head=[[229.2, 44.8], [214.5, 41.5], [213.2, 36.8], [219.5, 35.6], [229.8, 38.5]],
    fog=[216.5, 225.5, 17.0, 22.0],
    fbump=[[206.5, 9.9], [206.5, 19.5], [213.0, 23.5], [233.0, 24.6], [232.8, 18.1], [231.6, 14.1], [228.9, 11.5], [223.7, 10.2]],
    rbump=[[0.4, 12.4], [-0.3, 13.0], [-0.3, 25.5], [12.5, 26.0], [13.5, 11.0]],
    tail=[[1.6, 29.5], [6.8, 30.5], [8.2, 51.0], [3.1, 49.6]],
    marker=[11.0, 24.0],
)

# ---------------------------------------------------------------- Mercedes Sprinter 144" (sp drawing; high roof shape from spL)
S_REAR = [[1.9, 14.2], [0.1, 15.5], [0.1, 19.5], [1.2, 20.8], [1.2, 41.5], [1.9, 59.4], [3.3, 77.8]]
S_FRONT = [[201.0, 53.8], [211.0, 51.5], [223.4, 46.5], [231.7, 41.5], [233.1, 39.5], [233.8, 37.1], [234.3, 27.8], [235.3, 26.2], [235.3, 15.5],
           [234.2, 12.8], [230.3, 10.8], [224.5, 9.8]]
S_ROOF = {
    "std": [[175.4, 78.4], [173.0, 81.4], [165.8, 86.4], [156.6, 90.4], [149.3, 91.7], [136.5, 92.7], [11.7, 92.9], [7.5, 92.0], [5.0, 90.2], [4.6, 88.6]],
}
# spL (170") front-relative raised roof moved onto the 144" body (front at 235.1), rise scaled to the real high roof (+12")
_spl_front = 274.1
_hi = [[215.6, 78.1], [213.7, 80.7], [205.7, 87.6], [200.4, 91.2], [194.2, 94.5], [185.1, 97.7], [178.5, 99.1], [170.3, 99.7]]
_hi = [[235.1 - (_spl_front - x), y] for x, y in _hi]
_hi = scale_rise(_hi, 78.1, 1.21)
S_ROOF["high"] = _hi + [[12.5, _hi[-1][1] + 0.2], [9.8, _hi[-1][1] - 0.5], [6.9, _hi[-1][1] - 3.0], [4.4, 90.0]]
S_BOTTOM = [[221.4, 8.7], [212.3, 8.9], [211.4, 9.4], [175.6, 7.9], [69.9, 9.8], [67.4, 10.3], [30.8, 9.4], [16.6, 12.1], [10.0, 12.2], [1.7, 14.4]]
SPRINTER = dict(
    L=235.3, wb=144, wheels=[50.1, 194.1], tire=15.0, arch=16.8, flare=21.0, rocker=9.5,
    ws=[[201.0, 53.8], [175.4, 78.4]],
    rear=S_REAR, front=S_FRONT, roofs=S_ROOF, bottom=S_BOTTOM,
    roofSpan={"std": [12, 136], "high": [13, 150]},
    win=dict(top=79.0, rearEdge=141.5, belt=[[141.7, 52.0], [186.8, 46.5]]),
    seams=dict(bpillar=136.5, slider=76.3, track=[12.0, 76.3, 50.0], doorFront=[[193.0, 49.0], [180.0, 28.0]]),
    cargo=[[12.0, 74.0, 80.0, 50.0], [78.5, 133.0, 80.0, 50.0]],
    handles=[[140.0, 150.0, 45.0], [126.0, 136.0, 45.0]],
    mirror=[173.8, 179.5, 49.0, 63.0],
    creases=[[[12.0, 41.0], [130.0, 40.6], [176.0, 35.5]], [[66.0, 30.0], [176.0, 30.0]], [[30.0, 31.5], [45.0, 34.5], [66.0, 33.5]]],
    head=[[232.0, 41.4], [223.0, 46.0], [207.5, 40.8], [208.5, 35.0], [225.0, 33.0]],
    fog=[215.0, 226.0, 20.0, 25.5],
    fbump=[[196.0, 8.6], [196.0, 20.0], [208.0, 23.5], [235.3, 26.2], [235.3, 15.5], [234.2, 12.8], [230.3, 10.8], [224.5, 9.8]],
    rbump=[[1.9, 14.2], [0.1, 15.5], [0.1, 19.8], [30.0, 20.5], [30.8, 9.4], [16.6, 12.1], [10.0, 12.2]],
    tail=[[1.9, 58.0], [6.3, 58.0], [6.9, 86.0], [4.0, 86.0]],
    marker=[15.6, 23.0],
)

# ---------------------------------------------------------------- Ram ProMaster 159" (pmL 136" drawing stretched +23" behind the slider)
STRETCH_AT, STRETCH = 64.0, 23.0


def st(pts):
    return [[x + (STRETCH if x > STRETCH_AT else 0), y] for x, y in pts]


P_REAR = [[0.6, 11.9], [-0.3, 12.9], [-0.3, 15.3], [0.6, 16.5], [0.0, 20.8], [-0.1, 28.8], [0.4, 31.6], [1.4, 32.2], [1.5, 58.9], [1.5, 70.6], [3.2, 74.6]]
P_FRONT = [[187.9, 51.8], [200.8, 48.5], [204.3, 45.1], [207.0, 40.8], [207.6, 38.6], [209.8, 36.5], [212.5, 27.0], [213.1, 22.7], [214.0, 20.8], [214.0, 16.5],
           [212.7, 13.8], [213.0, 11.3], [210.3, 10.7]]
P_ROOF = {
    "low": [[156.3, 80.7], [151.5, 85.0], [147.4, 87.5], [142.0, 90.8], [138.0, 92.4], [133.8, 92.7], [9.1, 92.7], [7.2, 92.1], [5.9, 90.5]],
    # high roof (+11"): the windshield angle carries on into a sloped cap, then a squared-off box
    "high": [[156.3, 80.7], [150.5, 86.2], [147.0, 91.0], [144.5, 96.5], [141.5, 101.0], [137.5, 103.3], [131.0, 104.0], [9.1, 104.0], [6.8, 103.3], [5.6, 101.3], [3.6, 86.0]],
}
P_BOTTOM = [[195.7, 9.8], [191.9, 10.4], [161.9, 10.4], [158.1, 9.7], [152.0, 10.6], [57.6, 10.6], [25.3, 11.5], [4.6, 11.6], [0.0, 12.5]]
PROMASTER = dict(
    belt=45.5,                                                              # stripe height: under the windows, over the rub strip
    L=213.7 + STRETCH, wb=159, wheels=[40.6, 176.6 + STRETCH], tire=14.6, arch=16.0, flare=19.5, rocker=10.6,
    ws=st([[187.9, 51.8], [156.3, 80.7]]),
    rear=st(P_REAR), front=st(P_FRONT), roofs={k: st(v) for k, v in P_ROOF.items()}, bottom=st(P_BOTTOM),
    roofSpan={"low": [10, 133 + STRETCH], "high": [10, 131 + STRETCH]},
    win=dict(top=76.0, rearEdge=130.0 + STRETCH, belt=st([[130.0, 50.0], [172.0, 46.0]])),
    seams=dict(bpillar=127.5 + STRETCH, slider=70.5 + STRETCH, track=[4.0, 70.5 + STRETCH, 78.6], doorFront=st([[180.0, 47.0], [160.0, 30.0]])),
    cargo=[[8.0, 69.0 + STRETCH, 75.0, 50.0], [72.5 + STRETCH, 126.0 + STRETCH, 75.0, 50.0]],
    handles=[[131.0 + STRETCH, 137.0 + STRETCH, 45.0], [115.0 + STRETCH, 121.0 + STRETCH, 45.0]],
    mirror=[158.8 + STRETCH, 166.3 + STRETCH, 47.5, 61.5],
    strip=[3.0, 205.0 + STRETCH, 35.0, 39.0],                                # black side rub strip
    creases=[[[3.0, 56.5], [128.0 + STRETCH, 56.5]]],
    head=st([[205.2, 44.3], [200.8, 48.4], [186.5, 49.4], [184.5, 44.5], [192.5, 38.5], [207.2, 40.2]]),
    fog=[200.0 + STRETCH, 209.0 + STRETCH, 21.0, 27.0],
    fbump=st([[191.0, 9.6], [191.5, 29.5], [199.5, 33.0], [209.8, 36.5], [212.5, 27.0], [213.1, 22.7], [214.0, 20.8], [214.0, 16.5], [212.7, 13.8], [213.0, 11.3], [210.3, 10.7]]),
    rbump=[[0.6, 11.9], [-0.3, 12.9], [-0.3, 20.5], [26.0, 20.5], [25.3, 11.5], [4.6, 11.6]],
    tail=[[-0.1, 28.8], [3.6, 29.2], [3.8, 48.0], [1.4, 48.0]],
    marker=[12.0, 22.0],
)

OUT = {"transit": TRANSIT, "sprinter": SPRINTER, "promaster": PROMASTER}


def clean(o):
    if isinstance(o, float):
        return round(o, 1)
    if isinstance(o, list):
        return [clean(v) for v in o]
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    return o


json.dump(clean(OUT), open("van_specs.json", "w"), separators=(",", ":"))
print("van_specs.json", len(json.dumps(clean(OUT))))
