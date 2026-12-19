# Rig models (Meshy) — work in progress

The rig builder (`pipeline/preview_snippet.html`, `build3D` → `glbVan`) uses a Meshy-generated body for the
Transit, Sprinter and ProMaster bases (`lib/rigs/van_<base>.glb`, loaded one at a time by `loadGlb`). The body is
scaled to the rig length, ground at y = 0, and squashed/stretched above the beltline to the chosen roof; paint is
the texture tinted by the rig colour. Everything else (Class B/C, SUV, trucks, teardrop) is still drawn
procedurally from measured outlines (`MSPEC`, `VSPEC`, `CAMPER`, `TEAR` in preview_snippet).

## Meshy tasks (owner's Pro account; CLI `npm exec --yes --package=meshy-cli@0.4.0 -- meshy …`)
| base | preview task | refine task | source here |
|---|---|---|---|
| promaster (generated as "Transit-style", looked like a ProMaster) | 01a28cc5-68c0-75eb-8a72-7a33c60820ff | 01a28cc7-1c79-7534-b2ba-d17bfc377ca8 | src/promaster.s.glb |
| transit | 01a28d00-5540-731f-b10f-a77122106f58 | 01a28d01-88d8-7686-a404-2aaa95b56598 | src/transit.s.glb |
| sprinter | 01a28d00-610b-75ea-8932-36417f108055 | 01a28d01-9379-723c-a862-3893981e7952 | src/sprinter.s.glb |

`src/*.s.glb` = the refined Meshy GLB welded and simplified (`gltf-transform weld` → `simplify --ratio 0.022
--error 0.002`, ~35–39k triangles, 2k textures). Balance after these: ~1,010 credits. The owner logs the CLI in
(device login in their own terminal); never print tokens, device codes or signed URLs.

## Problems the owner reported
1. Panels look dented → mostly Meshy's vertex normals (and normal map), partly real bumps.
2. "The models put the rear doors on the side": the prompt asked for "rear twin barn doors with windows" and
   Meshy painted (and shallowly modelled) a pair of windows/doors on the back of each side panel.
3. Grey blotches in the texture; side windows baked in that don't follow the rig's window setting (None/One/Two).

## The cleanup (`finish.sh <src.s.glb> <base> <work prefix> <out.glb>`)
1. `smooth.mjs`: light feature-preserving smoothing, crease-aware normals, normal map dropped.
2. `shape.py` (called by panels.py): warps the body onto the measured outline (VSPEC) at the tallest roof: sill, window line,
   window top, roof, wheels, B-pillar. The app lowers the part above the windows for shorter roofs and scales the wheels.
   The `fix` boxes in vspec.json are in the older squashed frame; panels.py passes those coordinates along (`_old.bin`).
2. `dump.mjs` + `panels.py`: splits long edges on the big panels, takes the roof antenna off, snaps the side panels behind
   the cab and the roof to a fitted smooth surface (Meshy's dents and invented recesses go), then re-unwraps with xatlas
   (wide gutters, so no light seam lines).
3. `bake.py`: carries the old texture to the new atlas and repaints: panels plain, measured seams, sliding-door track and
   handle, rear glass, clean cab glass. Per-van boxes in `vspec.json` under `fix` (read off flat inch-grid views) remove
   badges, plate text, smears and extra cladding. Output: base colour with the paint TAKEN OUT (black where painted) + mask
   (R clear coat, G roughness, B paint). Colour = base + rig colour * B, which filters without pale halos.
4. `put.mjs`: new geometry and textures in; resize 1024, webp (mask lossless), quantize.
`viewer/` is a standalone test page (`mshot.py`, mode "baked"; build `pipeline/threeb/mtest_entry.js` to `viewer/three.js`).

Install a result: copy to `lib/rigs/van2_<base>.glb` and `artifact/lib/rigs/`, plus a base64 `.glb.js` copy there.
Change the file prefix (`GLBURL` in preview_snippet) whenever the texture format changes, so old cached pages don't mix.

## State (Dec 19 2026)
Transit, Sprinter and ProMaster are cleaned and in the app: `rigPaint` (clear coat, stripes and cargo windows in the
shader), `rigEnv` (soft sky reflections), `GLBFIT` (glass heights, rim brightness), `rigTop` (roof outline). Roof gear and the
awning take their width from the body (`glbHalf`); stock/all-terrain/lifted changes tyre size, ride height and rim colour.
The map layer recovers the eye position from MapLibre's matrix; glossy paint goes white without it.

Still to do:
- the six other rig types one at a time (SUV ≈ 4Runner, roof-tent truck ≈ Tacoma
  Double Cab, truck camper ≈ F-250 crew long bed + slide-in camper, teardrop ≈ RAV4 + nuCamp TAG, Class B,
  Class C ≈ Winnebago View 24D). Plan: Meshy text-to-image reference (brand-free) → multi-image/image-to-3d
  (meshy-7) → same cleanup. Ask the owner before spending credits beyond what they approved.

## From a picture: SUV and Transit done (car.sh); Sprinter, ProMaster and trucks next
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
and both car.py and panels.py flatten the door skins first. The cab doors are
smoothed the same way (front handle drawn at its measured place), and shading that a folded edge borrowed from its back is corrected. panels.py closes the holes left by the
roof antenna and makes the Sprinter and ProMaster windshields one simple curved sheet. The old text-made Transit (panels.py route) is retired; panels.py, shape.py and bake.py still make the Sprinter and ProMaster.
