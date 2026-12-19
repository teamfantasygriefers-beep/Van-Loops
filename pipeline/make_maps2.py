import json, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

K = math.cos(math.radians(38.5))
def P(lon, lat): return (lon * K, lat)
states = json.load(open("states.json"))

HOME = (-121.90, 37.43)
# shared highway segments (lon, lat)
BAY_TO_101N = [HOME, (-121.93, 37.70), (-122.06, 37.90), (-122.25, 38.10), (-122.57, 38.10), (-122.71, 38.44),
               (-122.87, 38.61), (-123.02, 38.81), (-123.21, 39.15), (-123.36, 39.41), (-123.48, 39.69),
               (-123.71, 39.87), (-123.79, 40.10), (-123.91, 40.31)]
HWY88_W_TO_E = [HOME, (-121.89, 37.59), (-121.70, 37.68), (-121.43, 37.74), (-121.29, 37.96), (-121.05, 38.25),
                (-120.77, 38.35), (-120.45, 38.52), (-120.12, 38.67), (-120.07, 38.70), (-120.00, 38.69),
                (-119.93, 38.76), (-119.92, 38.73)]
HOPE_TO_MONO = [(-119.92, 38.73), (-119.93, 38.76), (-119.82, 38.78), (-119.78, 38.69), (-119.62, 38.67),
                (-119.45, 38.52), (-119.23, 38.26), (-119.18, 38.09), (-119.12, 37.96), (-119.05, 37.80)]
MONO_TO_LONEPINE = [(-119.05, 37.80), (-118.97, 37.70), (-118.90, 37.65), (-118.68, 37.56), (-118.40, 37.36),
                    (-118.29, 37.17), (-118.20, 36.80), (-118.06, 36.61)]
LONEPINE_TO_SEQUOIA = [(-118.06, 36.61), (-117.99, 36.28), (-117.95, 35.97), (-117.92, 35.80), (-118.02, 35.66),
                       (-118.22, 35.69), (-118.47, 35.62), (-118.70, 35.45), (-119.02, 35.37), (-119.05, 35.75),
                       (-119.02, 36.07), (-119.10, 36.30), (-118.90, 36.44), (-118.83, 36.52), (-118.75, 36.56),
                       (-118.73, 36.60)]
SEQUOIA_TO_KINGS = [(-118.73, 36.60), (-118.85, 36.68), (-118.96, 36.74), (-118.90, 36.80), (-118.67, 36.79)]
KINGS_TO_HOME = [(-118.67, 36.79), (-118.90, 36.80), (-118.96, 36.74), (-119.30, 36.73), (-119.79, 36.74),
                 (-120.06, 36.95), (-120.50, 37.06), (-120.85, 37.06), (-121.22, 37.07), (-121.57, 37.00),
                 (-121.65, 37.13), (-121.80, 37.30), HOME]
HOME_TO_TIOGA = [HOME, (-121.43, 37.74), (-120.85, 37.77), (-120.23, 37.84), (-119.80, 37.75), (-119.55, 37.82),
                 (-119.36, 37.87), (-119.26, 37.91), (-119.12, 37.96), (-119.05, 37.80)]

PLAN_A = BAY_TO_101N + [(-124.10, 40.48), (-124.16, 40.60), (-124.16, 40.80), (-124.08, 40.87), (-124.14, 41.06),
    (-124.06, 41.29), (-124.02, 41.36), (-124.06, 41.29), (-124.14, 41.06), (-124.08, 40.90), (-123.98, 40.88),
    (-123.63, 40.94), (-123.20, 40.78), (-122.94, 40.73), (-122.55, 40.64), (-122.39, 40.59), (-122.37, 40.68),
    (-122.38, 40.90), (-122.27, 41.21), (-122.31, 41.31), (-122.14, 41.26), (-122.02, 41.24), (-121.86, 41.18),
    (-121.65, 41.01), (-121.66, 40.92), (-121.50, 40.80), (-121.42, 40.68), (-121.31, 40.65), (-121.30, 40.56),
    (-121.31, 40.65), (-121.00, 40.55), (-120.65, 40.42), (-120.30, 40.20), (-120.10, 40.03), (-119.95, 39.75),
    (-119.81, 39.53), (-119.77, 39.16), (-119.77, 38.95), (-119.82, 38.78), (-119.93, 38.76), (-119.92, 38.73)] \
    + list(reversed(HWY88_W_TO_E))
PLAN_B = HOME_TO_TIOGA + [(-119.12, 37.96)] + HOPE_TO_MONO[::-1][1:] + [(-120.00, 38.85), (-120.05, 38.93),
    (-120.03, 38.81), (-120.40, 38.77), (-120.80, 38.73), (-121.49, 38.58), (-122.04, 38.25), (-122.06, 37.90),
    (-121.93, 37.70), HOME]
PLAN_C = HWY88_W_TO_E + HOPE_TO_MONO + MONO_TO_LONEPINE + LONEPINE_TO_SEQUOIA + SEQUOIA_TO_KINGS + KINGS_TO_HOME
PLAN_D = HOME_TO_TIOGA + MONO_TO_LONEPINE + LONEPINE_TO_SEQUOIA + SEQUOIA_TO_KINGS + KINGS_TO_HOME
PLAN_E = KINGS_TO_HOME[::-1] + SEQUOIA_TO_KINGS[::-1] + [(-118.75, 36.56), (-118.83, 36.52), (-118.90, 36.44),
    (-119.10, 36.40), (-119.29, 36.33), (-119.60, 36.55), (-119.79, 36.74)] + KINGS_TO_HOME[5:]

# stops: (label, sub, lon, lat, dx, dy, ha)
OPTIONS = {
 "A": dict(title="Plan A · North loop · 10 nights", color="#c2502e", route=PLAN_A, stops=[
    ("Burlington", "Humboldt Redwoods", -123.91, 40.31, 0.15, 0.0, "left"),
    ("Gold Bluffs / Elk Prairie", "Redwood parks", -124.02, 41.36, 0.12, 0.08, "left"),
    ("Fowlers", "McCloud / Mt. Shasta", -122.02, 41.24, 0.12, 0.08, "left"),
    ("Butte Lake", "Lassen", -121.30, 40.56, -0.12, -0.32, "right"),
    ("Hope Valley", "Carson Pass", -119.92, 38.73, 0.14, 0.05, "left")]),
 "B": dict(title="Plan B · Sierra loop via Tioga · 6–8 nights", color="#6f5fb3", route=PLAN_B, stops=[
    ("Tuolumne Meadows", "Yosemite high country", -119.36, 37.87, -0.12, -0.18, "right"),
    ("Oh! Ridge / Lundy", "June Lake · Mono Lake", -119.05, 37.80, 0.12, -0.10, "left"),
    ("Hope Valley", "Carson Pass", -119.92, 38.73, 0.14, 0.02, "left"),
    ("Fallen Leaf", "South Lake Tahoe", -120.05, 38.93, -0.12, 0.08, "right")]),
 "C": dict(title="Plan C · Grand Sierra loop (395 + Sequoia, no Tioga) · 10–12 nights", color="#1f7a6d", route=PLAN_C, stops=[
    ("Hope Valley", "Carson Pass", -119.92, 38.73, 0.14, 0.05, "left"),
    ("June Lake / Mammoth", "Oh! Ridge, Convict Lake", -119.0, 37.72, 0.14, 0.02, "left"),
    ("Lone Pine", "Whitney Portal / Alabama Hills", -118.10, 36.60, 0.14, 0.0, "left"),
    ("Lodgepole", "Sequoia NP", -118.73, 36.60, -0.14, -0.10, "right"),
    ("Cedar Grove", "Kings Canyon NP", -118.67, 36.79, -0.10, 0.10, "right")]),
 "D": dict(title="Plan D · Yosemite → 395 → Sequoia (needs Tioga) · 10 nights", color="#b07a12", route=PLAN_D, stops=[
    ("Tuolumne Meadows", "Yosemite high country", -119.36, 37.87, -0.12, 0.08, "right"),
    ("June Lake / Mammoth", "Oh! Ridge, Convict Lake", -119.0, 37.72, 0.14, 0.02, "left"),
    ("Lone Pine", "Whitney Portal / Alabama Hills", -118.10, 36.60, 0.14, 0.0, "left"),
    ("Lodgepole", "Sequoia NP", -118.73, 36.60, -0.14, -0.10, "right"),
    ("Cedar Grove", "Kings Canyon NP", -118.67, 36.79, -0.10, 0.10, "right")]),
 "E": dict(title="Plan E · Sequoia & Kings Canyon only · 4–5 nights", color="#2f6db5", route=PLAN_E, stops=[
    ("Cedar Grove", "Kings Canyon NP", -118.67, 36.79, 0.12, 0.06, "left"),
    ("Lodgepole", "Sequoia NP", -118.73, 36.60, 0.12, -0.08, "left")]),
}

TOWNS = [("Eureka", -124.16, 40.80), ("Redding", -122.39, 40.59), ("Reno", -119.81, 39.53),
         ("Sacramento", -121.49, 38.58), ("Fresno", -119.79, 36.74), ("Bakersfield", -119.02, 35.37),
         ("Bishop", -118.40, 37.36), ("Lee Vining", -119.12, 37.96), ("Visalia", -119.29, 36.33),
         ("Lake Isabella", -118.47, 35.62)]

def base(ax, ext, small=False):
    ax.set_facecolor("#dbe9f2")
    for f in states["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            ax.add_patch(Polygon([P(x, y) for x, y in poly[0]], closed=True,
                         facecolor="#f4f1e8" if f["properties"]["name"] == "California" else "#e9e6dc",
                         edgecolor="#9a9486", lw=0.8, zorder=1))
    (x0, x1), (y0, y1) = ext
    ax.set_xlim(x0 * K, x1 * K); ax.set_ylim(y0, y1); ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color("#9a9486")
    for name, lon, lat in TOWNS:
        if x0 < lon < x1 and y0 < lat < y1:
            x, y = P(lon, lat)
            ax.scatter([x], [y], s=6 if small else 9, color="#777", zorder=3)
            if not small:
                ax.text(x + 0.05, y - 0.03, name, fontsize=7.5, color="#777", va="top", zorder=3)
    hx, hy = P(*HOME)
    ax.scatter([hx], [hy], s=90 if small else 160, marker="*", color="#222", zorder=9)
    if not small:
        ax.text(hx + 0.07, hy - 0.06, "Home (Milpitas)", fontsize=8.5, fontweight="bold", va="top", color="#222", zorder=9)

def route(ax, opt, small=False):
    xs, ys = zip(*[P(*p) for p in opt["route"]])
    ax.plot(xs, ys, color=opt["color"], lw=2.2 if small else 3.0, zorder=5, solid_capstyle="round", solid_joinstyle="round")
    for i, (name, sub, lon, lat, dx, dy, ha) in enumerate(opt["stops"], 1):
        x, y = P(lon, lat)
        ax.scatter([x], [y], s=70 if small else 200, color=opt["color"], edgecolor="white", lw=1.3, zorder=7)
        if small:
            continue
        ax.text(x, y, str(i), color="white", fontsize=8, fontweight="bold", ha="center", va="center", zorder=8)
        ax.text(x + dx, y + dy + 0.04, name, fontsize=9.5, fontweight="bold", ha=ha, va="bottom", color="#222", zorder=8,
                bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.6))
        ax.text(x + dx, y + dy + 0.02, sub, fontsize=8, ha=ha, va="top", color="#555", zorder=8)

EXT_ALL = ((-124.6, -117.4), (35.2, 42.1))
EXTS = {"A": ((-124.6, -119.0), (37.1, 41.75)), "B": ((-122.4, -117.9), (37.2, 39.2)),
        "C": ((-122.3, -117.3), (35.2, 39.0)), "D": ((-122.3, -117.3), (35.2, 38.3)),
        "E": ((-122.4, -118.0), (36.1, 37.75))}

for key, opt in OPTIONS.items():
    ext = EXTS[key]
    w = (ext[0][1] - ext[0][0]) * K; h = ext[1][1] - ext[1][0]
    fig, ax = plt.subplots(figsize=(8, 8 * h / w + 0.6), dpi=200)
    base(ax, ext); route(ax, opt)
    ax.set_title(opt["title"], fontsize=12.5, fontweight="bold", loc="left", pad=8)
    ax.text(0.01, 0.01, "Approximate highway tracing · numbers = overnight stops in order",
            transform=ax.transAxes, fontsize=6.5, color="#777", ha="left", va="bottom")
    plt.savefig(f"map-{key}.png", dpi=200, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)

SHORT = {"A": "Plan A\nNorth loop · 10 nights", "B": "Plan B\nSierra via Tioga · 6–8 nights", "C": "Plan C\n395 + Sequoia, no Tioga · 10–12", "D": "Plan D\nTioga → 395 → Sequoia · 10", "E": "Plan E\nSequoia & Kings only · 4–5"}
fig, axes = plt.subplots(1, 5, figsize=(17, 6.2), dpi=170)
for ax, (key, opt) in zip(axes, OPTIONS.items()):
    base(ax, EXT_ALL, small=True); route(ax, opt, small=True)
    ax.set_title(SHORT[key],
                 fontsize=9.5, fontweight="bold", loc="left", color=opt["color"])
fig.suptitle("Five loops from Milpitas, side by side", fontsize=14, fontweight="bold", x=0.01, ha="left")
plt.tight_layout()
plt.savefig("map-overview.png", dpi=170, bbox_inches="tight", pad_inches=0.12)
print("done")
