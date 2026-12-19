import json, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

K = math.cos(math.radians(39.5))
def P(lon, lat): return (lon * K, lat)

states = json.load(open("states.json"))
fig, ax = plt.subplots(figsize=(9, 10.5), dpi=200)
ax.set_facecolor("#dbe9f2")
fig.patch.set_facecolor("white")

for f in states["features"]:
    g = f["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    name = f["properties"]["name"]
    for poly in polys:
        ring = [P(x, y) for x, y in poly[0]]
        ax.add_patch(Polygon(ring, closed=True,
                             facecolor="#f4f1e8" if name == "California" else "#ebe8df",
                             edgecolor="#9a9486", lw=0.9, zorder=1))

ax.text(*P(-119.6, 41.85), "OREGON", color="#9a9486", fontsize=9, ha="center", zorder=2)
ax.text(*P(-119.0, 39.95), "NEVADA", color="#9a9486", fontsize=9, ha="center", zorder=2)
ax.text(*P(-121.2, 39.75), "CALIFORNIA", color="#9a9486", fontsize=9, ha="center", rotation=-38, zorder=2)

plan_a = [
    (-121.90, 37.43), (-121.93, 37.70), (-122.06, 37.90), (-122.25, 38.10), (-122.57, 38.10),
    (-122.71, 38.44), (-122.87, 38.61), (-123.02, 38.81), (-123.21, 39.15), (-123.36, 39.41),
    (-123.48, 39.69), (-123.71, 39.87), (-123.79, 40.10), (-123.91, 40.31),
    (-124.10, 40.48), (-124.16, 40.60), (-124.16, 40.80), (-124.08, 40.87), (-124.14, 41.06),
    (-124.06, 41.29), (-124.02, 41.36),
    (-124.06, 41.29), (-124.14, 41.06), (-124.08, 40.90),
    (-123.98, 40.88), (-123.63, 40.94), (-123.20, 40.78), (-122.94, 40.73), (-122.55, 40.64),
    (-122.39, 40.59), (-122.37, 40.68), (-122.38, 40.90), (-122.27, 41.21), (-122.31, 41.31),
    (-122.14, 41.26), (-122.02, 41.24),
    (-121.86, 41.18), (-121.65, 41.01), (-121.66, 40.92), (-121.50, 40.80), (-121.42, 40.68),
    (-121.31, 40.65), (-121.30, 40.56),
    (-121.31, 40.65), (-121.00, 40.55), (-120.65, 40.42), (-120.30, 40.20), (-120.10, 40.03),
    (-119.95, 39.75), (-119.81, 39.53), (-119.77, 39.16), (-119.77, 38.95), (-119.82, 38.78),
    (-119.93, 38.76), (-119.92, 38.73),
    (-119.93, 38.76), (-120.00, 38.69), (-120.07, 38.70), (-120.12, 38.67), (-120.45, 38.52),
    (-120.77, 38.35), (-121.05, 38.25), (-121.29, 37.96), (-121.43, 37.74), (-121.70, 37.68),
    (-121.89, 37.59), (-121.90, 37.43),
]
plan_b = [
    (-121.90, 37.43), (-121.43, 37.74), (-120.85, 37.77), (-120.23, 37.84), (-119.80, 37.75),
    (-119.55, 37.82), (-119.36, 37.87), (-119.26, 37.91), (-119.12, 37.96), (-119.08, 37.79),
    (-119.12, 37.96), (-119.05, 38.05), (-119.23, 38.26), (-119.45, 38.52), (-119.62, 38.67),
    (-119.78, 38.69), (-119.82, 38.78), (-119.92, 38.73), (-119.93, 38.76), (-120.00, 38.85),
    (-120.05, 38.93), (-120.03, 38.81), (-120.40, 38.77), (-120.80, 38.73), (-121.49, 38.58),
    (-122.04, 38.25), (-122.06, 37.90), (-121.93, 37.70), (-121.90, 37.43),
]

def line(pts, **kw):
    xs, ys = zip(*[P(*p) for p in pts])
    ax.plot(xs, ys, **kw)

line(plan_b, color="#7a6fb0", lw=2.0, ls=(0, (4, 3)), zorder=3, label="Plan B: Sierra loop (6–8 nights)")
line(plan_a, color="#c2502e", lw=3.0, zorder=4, solid_capstyle="round", label="Plan A: North loop (10 nights)")

stops_a = [
    (1, "Burlington", "Humboldt Redwoods · nights 1–2", (-123.91, 40.31), (0.18, -0.02), "left"),
    (2, "Gold Bluffs Beach / Elk Prairie", "Prairie Creek · nights 3–4", (-124.02, 41.36), (0.14, 0.12), "left"),
    (3, "Fowlers", "McCloud / Mt. Shasta · nights 5–6", (-122.02, 41.24), (0.14, 0.10), "left"),
    (4, "Butte Lake", "Lassen · nights 7–8", (-121.30, 40.56), (-0.16, -0.30), "right"),
    (5, "Hope Valley", "Carson Pass · nights 9–10", (-119.92, 38.73), (0.14, 0.04), "left"),
]
for n, name, sub, (lon, lat), (dx, dy), ha in stops_a:
    x, y = P(lon, lat)
    ax.scatter([x], [y], s=210, color="#c2502e", edgecolor="white", lw=1.5, zorder=6)
    ax.text(x, y, str(n), color="white", fontsize=8.5, fontweight="bold", ha="center", va="center", zorder=7)
    ax.text(x + dx, y + dy + 0.05, name, fontsize=9.5, fontweight="bold", ha=ha, va="bottom", color="#2b2b2b", zorder=7)
    ax.text(x + dx, y + dy + 0.03, sub, fontsize=8, ha=ha, va="top", color="#555", zorder=7)

stops_b = [
    ("Tuolumne Meadows", (-119.36, 37.87), (-0.08, -0.14)),
    ("Oh! Ridge / Lundy", (-119.08, 37.79), (0.08, -0.12)),
    ("Fallen Leaf / Tahoe", (-120.05, 38.93), (-0.10, 0.06)),
]
for name, (lon, lat), (dx, dy) in stops_b:
    x, y = P(lon, lat)
    ax.scatter([x], [y], s=60, color="#7a6fb0", edgecolor="white", lw=1.2, zorder=5)
    ax.text(x + dx, y + dy, name, fontsize=8, color="#4b4380", ha="right" if dx < 0 else "left", zorder=7)

hx, hy = P(-121.90, 37.43)
ax.scatter([hx], [hy], s=150, marker="*", color="#2b2b2b", zorder=8)
ax.text(hx + 0.08, hy - 0.06, "Home: North Berryessa / Milpitas", fontsize=9, fontweight="bold", ha="left", va="top", color="#2b2b2b")

for name, lon, lat in [("Eureka", -124.16, 40.80), ("Redding", -122.39, 40.59), ("Susanville", -120.65, 40.42),
                       ("Reno", -119.81, 39.53), ("Sacramento", -121.49, 38.58), ("Santa Rosa", -122.71, 38.44),
                       ("Lee Vining", -119.12, 37.96), ("Jackson", -120.77, 38.35)]:
    x, y = P(lon, lat)
    ax.scatter([x], [y], s=10, color="#666", zorder=5)
    ax.text(x + 0.05, y - 0.02, name, fontsize=7.5, color="#666", va="top", zorder=5)

for name, lon, lat in [("Hwy 101", -123.55, 39.55), ("Hwy 299", -123.35, 40.98), ("Hwy 89", -121.75, 41.10),
                       ("US 395", -120.12, 39.88), ("Hwy 88", -120.55, 38.53), ("Hwy 120", -120.30, 37.70)]:
    x, y = P(lon, lat)
    ax.text(x, y, name, fontsize=7, color="#8a5a44", style="italic", ha="center", zorder=5,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))

x0, x1 = -124.75, -118.55
ax.set_xlim(x0 * K, x1 * K)
ax.set_ylim(37.05, 42.15)
ax.set_aspect("equal")
ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values(): s.set_color("#9a9486")
ax.legend(loc="upper right", fontsize=9, frameon=True, framealpha=0.95)
ax.set_title("Two loops from Milpitas: North (red) and Sierra (purple)", fontsize=13, fontweight="bold", loc="left", pad=10)
ax.text(0.99, 0.01, "Routes traced along highways, approximate · state lines: US Census via us-atlas",
        transform=ax.transAxes, fontsize=6.5, color="#777", ha="right", va="bottom")
plt.tight_layout()
plt.savefig("route-map.png", dpi=200, bbox_inches="tight", pad_inches=0.15)
print("ok")
