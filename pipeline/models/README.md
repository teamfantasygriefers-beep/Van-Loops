# Rig models (Meshy)

The rig builder (`pipeline/preview_snippet.html`, `build3D` → `glbVan`) draws every rig from models in `lib/rigs/`, loaded one at a time
by `loadGlb`. No model of their own: Class B (Sprinter body plus a roof cap), Class C (Sprinter cab and wheels, cut at `coach.cut`, plus a drawn box) and the teardrop's tow car (the SUV at the tow car's size);
`glbKey` picks the body. Camper boxes, the trailer and all gear are drawn in `build3D` at real sizes (`CAMPER`, `TEAR`, `g.coach`); plain drawn bodies remain as stand-ins until a model loads.
The owner logs the Meshy CLI in (device login in their own terminal); never print tokens, device codes or signed URLs.
Ask the owner before spending credits beyond what they approved, and show them the picture.

In the app: `rigPaint` (clear coat, stripes and cargo windows in the shader), `rigEnv` (soft sky reflections), `GLBFIT` (glass heights, rim brightness).
Roof gear and the awning take their width from the body (`glbHalf`). Change the file prefix in `GLBURL` whenever the texture format changes, so old cached pages don't mix.
`viewer/` is a standalone test page (`mshot.py`, mode "baked"; build `pipeline/threeb/mtest_entry.js` to `viewer/three.js`).

## How the models are made: from a picture (car.sh)
`car.sh src/suv.s.glb suv <work prefix> <out glb>` → `lib/rigs/car_suv.glb` (copy to `artifact/lib/rigs/` too, plus the `.glb.js` base64 copy).
- Made picture first: Meshy text-to-image (gpt-image-2, 9 credits; plain white paint, black trim, no badges), then image-to-3d (30 credits).
  Windows, doors and seams come out right this way, unlike the text-only vans, so nothing is painted over or invented.
- `car.py` + `cars.json`: wheels and heights to the measured outline (MSPEC), shading taken from the full-detail mesh (`src/<key>.hi.npz`),
  smooth window panes, paint separated. Boxes in `cars.json` are real inches: x from the rear bumper, height, |z| from the centre line.
- `src/<key>.s.glb`: weld, simplify (ratio .018, error .004), textures to 2048. `src/<key>.hi.npz`: weld, simplify (ratio .2, error .0006), then points (uint16) and normals (int8).
- App: add the key to `GLBURL` and `GLBFIT` in preview_snippet.html.

### Vans through car.py (Transit)
`car.sh src/transit.car.glb transit <work prefix> <out glb>` → `lib/rigs/van3_transit.glb`. The `van` block in `cars.json` adds: front moved onto the measured
windshield line, cargo sides, roof and rear doors snapped to fitted surfaces (`panelfit.py`), measured seams, sliding door, rear glass and handle.
Each roof is its own model, from its own picture (the low-roof picture edited to the mid and high roof, image-to-image, 12 credits, then 30 for the 3D):
keys `transit`, `transit_mid`, `transit_high` → `van3_transit*.glb`; `glbKey` in the app picks one by roof, and a pop-top uses the low roof. The taller two also
have the brow over the cab fitted to the measured roof line. `prep.sh <meshy original> <key> <work dir>` makes the two `src/` files. `rear.py` draws the rear doors of all five van bodies (edges, hinges, glass, handle, blank plate, high brake light; sizes per van in its `REAR` table),
and car.py flattens the door skins first. The cab doors are
smoothed the same way (front handle drawn at its measured place), and shading that a folded edge borrowed from its back is corrected. Hood, fenders, arches and the brow over the cab get their shading evened out. The old text-made vans and their scripts (panels.py, bake.py, shape.py, finish.sh) are gone; see git history before Dec 19 2026.
Sprinter and ProMaster: keys `sprinter`, `promaster` → `van3_sprinter.glb`, `van3_promaster.glb`, built as the high roof; the app lowers the part above the windows for the
shorter one. `wide` widens a model that came out too narrow, `archBlend` says how close to the wheel arch the flat side starts. Text-to-image 9 credits + 30 for the 3D each.

### Pickup (key `rtt` → `car_rtt.glb`)
Made as a bare truck with an empty bed; the app draws the bed rack, tent and other gear, so the gear choices keep working. The `skin` block in `cars.json`: body sides and tailgate
snapped to fitted surfaces, shading evened out in the `even` boxes, the bed inside kept black (`bed`), roof and hood all paint (`tops`), handles drawn at the measured places.
The camper truck (key `camper` → `car_camper.glb`) is a full-size long-bed pickup made the same way; the camper box itself is drawn in the app (`CAMPER` and the slide-in camper block in `build3D`).
