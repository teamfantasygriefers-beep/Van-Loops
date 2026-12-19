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
1. `smooth.mjs`: light feature-preserving smoothing (moves only along the normal, ignores neighbours across
   creases, limited near layered surfaces at door gaps), then crease-aware normals rebuilt; normal map dropped.
   `REGION='{"L":233.1,"bp":141,"hLo":28,"top":2.5,"iters":40,"crease":75,"cap":0.015,"zIn":33}'` adds a strong
   flattening pass on the side panels behind the cab (removes the invented recesses). L/bp from `vspec.json`.
2. `dump.mjs` + `bake.py`: maps every texel to real inches (wheels moved onto the real wheelbase, roof squashed to
   the base roof) and repaints: side panels behind the cab → plain paint; measured seams back (B-pillar both sides;
   sliding-door edge, track and handle on the passenger side = +z in app coordinates; ProMaster rub strip); rear
   doors → two glass panes + centre seam; roof/rear blotches → paint; underside dark; paint lifted to white.
   Writes base colour + mask texture: R = clear coat, G = roughness, B = paint (takes the rig colour).
3. `put.mjs`: puts the textures back; then resize 1024, webp (base lossy q88, mask LOSSLESS — lossy smears the
   mask into white lines), quantize.
`viewer/` is a standalone test page (`index.html` + `mshot.py`; needs a three bundle with RoomEnvironment:
build `pipeline/threeb/mtest_entry.js` to `viewer/three.js`). Mode "baked" = how the app should render it.

## State when handed over (Dec 18 2026, late)
- Transit cleaned to a good look (`finish.sh src/transit.s.glb transit /tmp/tr out.glb` with the REGION above).
  Remaining artefact: faint light lines along UV-island edges, because Meshy's UV atlas has tiny gutters and the
  mipmaps mix islands. Planned fix (started): re-unwrap with xatlas (`pip install xatlas`; pack resolution 2048,
  padding 12), rasterise the new atlas, sample the old texture through the old UVs, apply the same bake rules,
  fill gutters from the nearest texel, downsample to 1024.
- Sprinter and ProMaster: same run still to do (REGION with their own L/bp; check the wipe and seams on renders).
- NOT yet in the app (preview_snippet `glbVan` → `paint()`):
  - MeshPhysicalMaterial: map; roughnessMap = mask (G); clearcoat 1 with clearcoatMap = mask (R);
    metalness 0; no normalMap; tint only where mask B = 1 (onBeforeCompile on map_fragment:
    `diffuseColor.rgb = mix(c, c * uPaint, mask.b)`; material.color white). Stripe bands = one material per band.
  - Reflections: `scene.environment` from PMREMGenerator + RoomEnvironment in the viewer, the trip-preview map
    layer (MapLibre custom layer: generate once, then `renderer.resetState()`), and rig3dTopImage.
    Rebuild lib/rig3d-three.js with MeshPhysicalMaterial, PMREMGenerator, RoomEnvironment exported.
  - Side windows from the setting: in the shader, rounded rectangles from `VSPEC[base].cargo` (One = cargo[1],
    Two = both), in object space (x along the van, y up; `wx(X(inches))`, `wy(Y(inches))`), only where
    |normal.z| > .5 on the outer skin; glass colour ~0.03 and roughness ~0.05, thin dark frame.
  - x-warp in glbVan so the model's wheels land on VSPEC wheels (piecewise linear with breakpoints at
    wheel ± (tire + 2"), like bake.py), keeping the wheels round.
- Then: the accessories (rack, roof tent, solar, ladder, awning, bikes, kayak, spare, pop-top) must sit on the
  model's real roof/body; and the six other rig types one at a time (SUV ≈ 4Runner, roof-tent truck ≈ Tacoma
  Double Cab, truck camper ≈ F-250 crew long bed + slide-in camper, teardrop ≈ RAV4 + nuCamp TAG, Class B,
  Class C ≈ Winnebago View 24D). Plan: Meshy text-to-image reference (brand-free) → multi-image/image-to-3d
  (meshy-7) → same cleanup. Ask the owner before spending credits beyond what they approved.
