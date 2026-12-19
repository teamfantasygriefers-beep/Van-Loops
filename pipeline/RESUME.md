# Status (2026-12-12 3:36 AM PT)

Published (artifact 1797075366-ed4d, GitHub 05c26b8):
- Colorado Rockies loop (plans_rockies.py, key CO), 8 new stops in Build a route (rb_stops/rb_matrix now 87).
- Trip dates ("Trip dates" in the start bar, vl_dates) → Book section shows nights per stop, booking-open date or "Bookable now",
  ★ best sites, and an "Email me when sites open" button; favorites trip form defaults to the trip date.
- Photos: 518 matches / 463 files (mapwork/ph, photos.json), 57 wrong matches removed after a contact-sheet review.
  Artifact serves ph/N.jpg; site hotlinks Wikimedia thumbs. Credits in the lightbox.
- East: plans_east.py (US every-state trip, NA/NB/NC New England loops from Boston), national outlines (npaths),
  per-plan home (Boston), small markers + current-stop label for big plans. Data: east_osrm.json, road.json US/NA/NB/NC.

Still open:
- Build a route: real-road chaining from rb_edges.txt (Dijkstra in geoFor); add East/Colorado stops to RB; MapLibre Satellite/Topo toggle in Build a route on the site.
- App support: PWA manifest + service worker on the GitHub site.
- Photos for the new Colorado and East stops (run the same Wikimedia search for them).
- KML (gen_kml.py) doesn't include CO/US/NE yet.

## 2026-12-12 trip tools
- Artifact version 1797111102-ba63 (db rules now include mytrips/{self}). GitHub f6428bc.
- tools_block.js (inserted into views_snippet.html before render()): VLTools (calendar .ics + Google links, share links #plan-key-dYYYYMMDD and #trip-<base62>, Save for offline on site), VLGcal in Book, VLAlerts (live NWS + WFIGS 30 mi + NPS DEMO_KEY alerts on site only; links everywhere), My trips sync via db mytrips/{uid}.
- alerts.json (D.AL): st = state/province per stop, np = NPS park code per stop, ll = plan-only stop coords. Built by /tmp/mkalerts.py.
- sw.js rtp-v2 keeps cache rtp-trips; cross-origin images fall back to cache.

## 2026-12-12 forum tips per leg
- Artifact 1797113091-3619; GitHub 824bb7e. forum_tips.py reads kb.md (copy of project doc claude/us-van-travel-knowledge-base.md) + loops.html data + alerts.json -> forum.json (D.FT: T=[text,year,forum,url], S=stop->idx, W="PLAN|leg"->idx). Rendered by window.VLForum after Must see.
- To refresh: project_read the KB, copy local_file to kb.md, python3 forum_tips.py, build_page.py, publish + push. iRV2 thread links are https://www.irv2.com/threads/<ID>/ (the /forums/threads/ form errors).
- Daily refresh scheduled task uses van-loops/tools/refresh_forum.py; ALWAYS copy mapwork/loops.html to van-loops/artifact/index.html when publishing the artifact.

## 2026-12-12 evening
- Artifact 1797121111-e374; GitHub a0b2f6f. New data files: history.json (D.HI), things.json (D.TT), fishing.json (D.FI). Things to do tab uses todoItems() + TCATS dropdown (#tfSel); fishing panel fishHtml(). Day by day renders itinerary store (vl_itin). Itinerary builder = view 'itin' (#vItin).
- New plan WF "Chasing waterfalls" in plans_falls.py (borrows camp/todo/book from falls_borrow.json; road.json["WF"] from waterfall_road.json via OSRM).

## 2026-12-12 night: Oregon
- New plan OR (plans_oregon.py): Burlington → Harris Beach → Bullards Beach → Honeyman → Beverly Beach → Nehalem Bay → Fort Stevens → Trillium Lake → Paulina Lake → Diamond Lake → Fowlers → Home. road.json["OR"] from oregon_road.json (OSRM, simplified).
- 9 new stops added to Build a route: rb_stops.json + rb_matrix.txt now 168 (OSRM table, oregon_rb.json). Backups *.pre_or.*.
- wp_build.py now reads wp_queries.json (queries keyed by PLAN|leg) + wp_legs.json (dump from built site) — plan order changes no longer break it.

## Dec 12 2026 — Oregon feature parity
- add_or_features.py (input or_feat.json + or_photos.json) adds TT/HI/FI/photos for the 9 new OR stops. Backups *.pre_or.json.
- History for these stops includes NRHP picks (code 'NRHP', label added in views_snippet).
- prefs.py: best sites for Harris Beach (x:), Diamond Lake rg:231980, Trillium rg:232831.
- Things that share a name with a hike are hidden (exact match) for all stops.
- Artifact has no photos for the new stops (needs a sprite sheet; requires a browser download the user approves). Site uses Commons thumbs.
- sw.js cache rtp-v5. Artifact version 1797140518-12a8; repo commit 4b58c47.

## Dec 13 2026 — drive-leg history
- add_drive_hist.py merges drive_hist.json (Wikidata heritage places, 4+ sitelinks, ≤3 km of route / ≤5 km if famous, not within 8 km of either camp) into history.json W; cap 8 per leg. Backup history.pre_drive.json. Day plan shows top 3. sw rtp-v6.

## Dec 15 2026 — Home screen + Passport
- Artifact 1797401821-37e5; GitHub d12f93a; sw rtp-v14.
- Home: view 'home' in views_snippet (drawHome/goHome, #vHome created before #vCamps). Shown when the address has no hash (or #home); the h1 "Loops" is <a data-gohome>. Shelves: Good in <month> (goodNow), Weekend, West, East. localStorage vl_lastplan → "Pick up where you left off".
- Passport: passport_snippet.html between <!--PASSPORT--> markers (inject.py syncs it). localStorage vl_passport {visits:{key:{k,n,t,c,ll,st,d,ni,v,u,del}}, ach}; synced to profiles.prefs.passport (merge by u, tombstones kept 90 days).
  Hooks: VLStampBtn(o), VLStampTrip(p), VLStampLeg(p,L); todo/hist items (views_snippet stampOf), NW rows, overland rows. Keys: np:slug, cg:campId, stop:name, tt:, hk:, hi:, pk:, ov:id, nw:ST:osmref, trip:KEY.
  51 badges in ACH; points in ptsOf; ranks RANKS; stateAt() uses D.npaths with the build projection.
- Alerts: Resend + service key working (test email delivered 12/15). alerts.sql now grants service_role.

## Dec 15 2026 (night) — measured rig models for every base
- Artifact 1797403198-fb06; GitHub 7bde6b6; sw rtp-v15.
- /home/claude/rigref: NAME.png = side elevation rendered from the dimensions.com "Dimensions" SVG (navigate to the SVG URL, render at 5000 px, crop [0.03,0.03,0.67,0.42], PNG via toDataURL; tool output lands in a file -> grab.py).
  trace.py NAME LENGTH_IN -> NAME.trace.json (outline with arch cuts, wheels by circle fit, enclosed regions) + NAME.grid.png.
  rig_specs.py picks regions (glass/dark/lights/mirror) + door seams from panel edges + hand-read handles -> mspec.json + NAME.check.png.
- preview_snippet: MSPEC (suv=4Runner N380, rtt=Tacoma Double Cab N400, camper=F-250 Crew long bed, tow=RAV4 XA50); CAMPER shell, TEAR (nuCamp TAG-size), Class C = measured Sprinter cab (geom with _x0) + coach box (Winnebago View 24D: 306", WB 170").
  3D: g.m3 decals (DoubleSide), rtt bed rack + bed opening, classc glass depth by g.cab0.
- inject.py now also syncs preview_snippet.html into both templates between the PREVIEW markers.

## Dec 16 2026 — rig gear cleanup
- Artifact 1797435328-4ec6; GitHub c782492; sw rtp-v16.
- sideSVG gear uses g.k (px/in), g.up, g.backX (ladder/spare face), g.hitchX/g.hitchY (bike tray), g.spareAt, g.aw ([x1,x2,y] awning mount), g.noLadder, g.minX.
  Real sizes: bikes end-on on a hitch tray (bikeRack), spare edge-on 31", ladder side profile, light bar crosswise (small box), tent 84"x12", kayak 140".
  rtt: roofs[1] = cab roof; "Roof rack" = cab crossbars; solar + light on the cab; kayak on the tent; awning on the bed rack.
  teardrop: trailer has its own ride height (TY, no lift), tongue rises to the car hitch; bikes on trailer rear, spare on tongue, awning on trailer side, no ladder. Layout lead = len + tongue + gap.
  Stripes: VSPEC.promaster.belt 45.5; measured stripe heights suv 38, rtt 37.5, camper 46, teardrop 35.
- 3D gear mirrors the same mounts; kayak = extruded pointed hull (the three bundle has no SphereGeometry: check new T.* names against lib/rig3d-three.js).
- Test kit: /tmp/sheets.py BASE (2D contact sheet), /tmp/dbg3d.py JSON (build3D every config), /tmp/test3dv.py (3D screenshot), node --check on the snippet scripts.

## 2026-12-16: items 4-8 from the to-do
- Rig polish: wheel() draws real rims (stock silver 6-spoke, AT matte black with lug shoulders, lifted bronze beadlock); 3D mkWheel (tire + lugs + spokes + lip torus + cap, faces at sd*(tw/2+.9)); roof ribs on high roofs (not classb); rig3dTopImage(c) = top-down 3D render (PerspectiveCamera fov 8, no OrthographicCamera in the bundle) used as the trip-preview marker (GL: addImage pixelRatio 4; SVG fallback: <image> in .vlp-car via S.setVehSvg). VLRig._top3D.
- Passport friends leaderboard: supabase/leaderboard.sql (passport_scores, passport_invites, friendships + RPCs passport_invite_code(fresh), passport_accept_invite(invite), passport_remove_friend(friend)); RUN in Supabase. auth.js: myScore/publishScore/leaveLeaderboard/leaderboard/inviteCode/acceptInvite/removeFriend. Passport "Friends" tab (opt-in), #invite=CODE links (stored in localStorage vl_invite). Live-tested own account (then left the board; invite code row kept).
- Push alerts: supabase/push.sql (push_subscriptions, app_config, push_subscribe RPC); RUN in Supabase. sw.js push + notificationclick. /push-keys/ page makes the VAPID private key in the browser; user must add secret VAPID_PRIVATE_KEY (not done yet). alerts_check.py derives the public key, upserts app_config public:vapid, sends via pywebpush (workflow installs it only when the secret exists), deletes 404/410 subs. UI card in Favorites and alerts (window.VLPush, site only).
- Best-site photos: build_page writes best_sites.json (rg facilities → site numbers) → tools/; workflow site-photos.yml (monthly + on push) → data/site_photos.json (111 photos / 40 campgrounds). D.SP embedded + site refetches data/site_photos.json. Thumbnails in Campsites tab and booking calendar (bestPhotos(c) in views_snippet).
- App prep: manifest id/shortcuts/screenshots (assets/screens/*.jpg), view hashes #favs #camps #route #trips #passport (viewFromHash in views_snippet; fromHash ignores them on hashchange). Store wrapper not started: waiting on the user's store choice.
- Artifact published 1797453772-fae4. Last pushed commit ced9ae2. sw CACHE rtp-v18.
- Android test app (user chose "Android test app (free)"): app-android/ = hand-written TWA (androidbrowserhelper 2.5.0, AGP 8.5.2, Gradle 8.9, appId io.github.teamfantasygriefers.loops, DelegationService for push). Workflow android.yml builds on push to app-android/** and uploads loops-android-test.apk to the android-test pre-release (https://github.com/teamfantasygriefers-beep/Van-Loops/releases/tag/android-test). Test key cached as loops-test-keystore-v1; SHA-256 in release notes. No assetlinks (project site can't serve /.well-known at domain root) → Chrome shows a thin URL bar. Last commit d520a1d.
- Review pass (2026-12-16 evening): passport keeps leaderboard score current on sync (checks myScore once), keeps typed code/name across re-renders, loadLB re-runs if asked mid-load, invites auto-open once per session (sessionStorage vl_inv_open; window.VLInviteNew from views), rename toast; passport_invite_misses table limits wrong codes to 30/hour (RUN in Supabase); sign-out unsubscribes the device's push; badge-96.png monochrome badge; flat SVG marker can't overwrite the 3D one; alerts.yml HAS_PUSH moved to job env; norm_site strips "SITE:" and parse_best/best_sites keep literal "15-16" double-site names (alerts ★ matching was missing these); site_photos.py logs why a campground has no photos (241802 and 248586 list 0 campsites in RIDB). 117 photos / 42 campgrounds. Artifact 1797469829-39aa, commit aa800c6, sw rtp-v19.
- Site-wide sweep (2026-12-17): setView drops body.browse (trip list over other tabs on phones); .rbwrap two columns only ≥821px; tab labels get dark halo/backdrop over the scenery sun; views today() is local date, beforeRelease() for "opens today"; relUTC() per-zone booking reminders (Arizona/DST); ics fold by UTF-8 bytes, 23:xx end; NW block lives in site_template.html (snippet files are stale copies): webUrl() sanitizes OSM/forum links, nwrig clamps visibly; osm_camps.clean_url(); ITIN and season validated on load; sw.js: non-navigation misses → Response.error, offline page for unsaved pages, help/ precached (rtp-v20); dup generic camp names → name=stop, c.org shown as source; gen_maps.py (data.json + van-loops.kml from plans_final.json) and make_pages.py (merges site_more.json) now run in ship.sh; stale generic camp pages removed; 404.html; credits table fits phones. Artifact 1797526028-2b9e, commit 6436eb5.

## Trip preview: rig on the road (commits 5cc4d9a..d7ab6b8; artifact 1797555756-26c4)
- rigLayer(S, m): MapLibre custom layer (renderingMode 3d) drawing build3D(rigGet()) with three.js in the map's GL context.
  Sits at queryTerrainElevation, rotated to head, scaled to wantPx = clamp(min(w,h)*.085, 56, 120) px long; clears depth first (last layer).
  Bundle has no Matrix4/Camera exports: uses PerspectiveCamera and cam.projectionMatrix.constructor. Flat 'veh' symbol hidden once it loads; stays as fallback.
- roadify(S): legs flagged coarse() (mean spacing > 2.5 mi, a gap > 20 mi, or < 3 points) get OSRM overview=full through ≤20 of their own vertices.
  rdp 0.00015; rejected if > 1.4×len+15 mi or the ends move > 3 mi. One request at a time, nearest leg first; GL only. 23/268 plan legs are coarse (8 of them in Z).
- Camera: centre = rig + 0.2·screen-height ahead along the smoothed bearing (no lag; rig stays centred on phones).
  Rig heading = about one rig-length of road, smoothed (k = 7/s).
- legCol(): the leg-ahead line is teal when the trip colour is near gold (custom routes default gold).
- Possible follow-up: bake road geometry for Z/WF/US at build time (a GitHub Actions runner can reach OSRM) so map.html/KML get it too.
