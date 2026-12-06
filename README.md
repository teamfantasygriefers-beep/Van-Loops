# Van Loops

Satellite map of family van road trips from Milpitas, CA: 9 loops with campground stops and 225 hikes, 203 of them with trail lines.

- Toggle between satellite, topo and 3D terrain views.
- Filter by season and by kid-friendly hikes (up to 8 mi and 1,500 ft of gain).
- Tap a loop, stop or hike for details.

## Run locally

```
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Data sources

- Imagery and topo: Esri.
- Terrain: Mapzen terrarium tiles on AWS Open Data.
- Trails: © OpenStreetMap contributors (ODbL).
- Map library: MapLibre GL JS.
