# Van Loops

Family van road trips from Milpitas, CA, in a 2022 Ford Transit 148 low roof.

- **index.html**: trip planner with 11 loops (Plans A–K). Each has a day-by-day plan, campgrounds, places to eat and kid-friendly hikes, plus a satellite map with road-following routes and trail lines.
- **map.html**: full-screen satellite, topo and 3D-terrain map of every loop, campground and hike.
- **van-loops.kml**: the same data for Google Earth.

## Run locally

```
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Data sources

- Road routes: OSRM router on OpenStreetMap data.
- Trails: © OpenStreetMap contributors (ODbL).
- Imagery and topo: Esri.
- Terrain: Mapzen terrarium tiles on AWS Open Data.
- Map library: MapLibre GL JS.
