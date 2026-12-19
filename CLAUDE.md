# Loops — road-trip and campsite planner

Live site: https://teamfantasygriefers-beep.github.io/Van-Loops/ (GitHub Pages from `main`).
The same app is also a claude.ai artifact ("Road Trip Planner", slug `58991905-2110-4ae2-a8e6-e395e5d95541`);
its page source is `artifact/index.html`.

The owner travels in a 2022 Ford Transit 148 low roof (2WD, ~19.6 ft) from Milpitas, CA, with a toddler:
drives ≤ ~6–7 h, ≥ 2 nights per stop, kid-friendly hikes, vegetarian-friendly food.

## Layout
- `index.html`, `artifact/index.html`: BUILT pages. Never edit them by hand; edit `pipeline/` and rebuild.
- `pipeline/`: the build. `page_template.html` (artifact) and `site_template.html` (site) are filled by
  `build_page.py` from the data files here (plans_*.py, *.json). Shared UI lives in snippets that `inject.py`
  copies into both templates between markers: `views_snippet.html` (trips, build a route, packing, today card,
  itinerary…), `preview_snippet.html` (rig builder, 3D rig, trip preview), `passport_snippet.html`.
  Template-only parts (site nav buttons, `<section>`s, the nationwide-camps loader) are edited in the templates.
  `RESUME.md` is the older change log. `repo_path.py` finds the repo (inside it, or `../van-loops`, or `$VL_REPO`).
- `data/`: site data (nationwide campgrounds `data/camps/<ST>.json`, `pts.json`, `top.json`, services, photos…).
  Several are written by GitHub Actions (`.github/workflows/`): ridb-camps, osm-camps, services, site-photos,
  overland, access-roads, alerts (hourly availability checks + emails), smoke.
- `lib/rig3d-three.js`: three.js 0.187 bundle (build: `pipeline/threeb/`, esbuild of `entry.js`; check any new
  `T.*` name is exported). `lib/rigs/*.glb`: 3D van bodies; `artifact/lib/rigs/*.glb.js` are base64 copies,
  because claude.ai can't serve .glb.
- `tools/`: scripts the workflows and the daily forum refresh use (keep `tools/preview_snippet.html`,
  `tools/views_snippet.html`, `tools/build_page.py`, `tools/inject.py` in step with `pipeline/`).
- `supabase/`: SQL for accounts, alerts, passport leaderboard, push (already run by the owner).
- `pipeline/models/`: the Meshy van-model cleanup (all rigs done: three vans, the SUV, two pickups; Class B, Class C and the teardrop reuse them). Read `pipeline/models/README.md`.

## Build, test, ship
On the owner's Windows PC: use Git Bash with `pipeline/.venv/Scripts` first on PATH (it has `python3`) and `PYTHONUTF8=1`.
Python packages: numpy scipy pillow matplotlib playwright xatlas.
```sh
cd pipeline
cmp -s ../forum.json forum.json || cp ../forum.json forum.json   # the daily refresh updates the root copy
python3 inject.py && python3 build_page.py && ./ship.sh          # writes index.html, artifact/index.html, data, camp pages
cd ..
git checkout -- privacy/index.html sitemap.xml terms/index.html  # these change only by date
python3 tests/smoke.py        # needs playwright + chromium; expect 4 lines "268 legs, 0 errors"
```
Also `node --check` every non-JSON `<script>` block of index.html and artifact/index.html (JSON data blocks
are not JS). Feature tests: `pipeline/tests/` (rb_test, pk_test, qol_test, it_days, glbshot = 3D rig renders,
fallback_test = artifact path with .glb blocked). When cached assets change, bump `CACHE` in `sw.js` (now rtp-v29).

Commit: `git add -A index.html artifact/ lib/ data/ tools/ pipeline/ camp/ …`, commit, then
`git fetch -q origin main && git rebase -q FETCH_HEAD && git push`. Bots push to main often (forum refresh,
workflows). If the rebase conflicts on built files or data: abort, `git reset --hard FETCH_HEAD`, re-apply the
source changes, copy forum.json, `python3 tools/camp_points.py data` if camp data changed, rebuild, commit.

The claude.ai artifact is published from the Claude app, not from here: a daily scheduled task there publishes
`artifact/index.html` when forum tips change (and any Claude app session can publish it). Anything you change
reaches the artifact on its next publish, so keep `artifact/index.html` correct.

## Rules
- Never put secrets in code, chat or commits. Client-side keys that are fine: Supabase URL
  https://fjkhizwixkxrczdmjltn.supabase.co and publishable key (in the templates). Never the service_role or
  secret key. GitHub secrets (SUPABASE_SERVICE_ROLE_KEY, RESEND_API_KEY, ALERT_FROM, SMTP_URL, RIDB_API_KEY,
  VAPID_PRIVATE_KEY) are added by the owner only. The VAPID private key is made in the owner's browser at /push-keys/.
- The owner buys things (domain, plans) and enters passwords/payment details; never do that for them.
- The availability checker only reads availability; it never books, signs in or adds to cart.
- Don't bulk-fetch Recreation.gov's /api/camps/campgrounds/{id} (refused earlier); use the RIDB workflow.
- Don't scrape Yelp, Google or HappyCow; don't extract Michelin's Algolia keys. Reviewer text is paraphrased.
- Vehicle art is "-style": no brand logos, badges or names on the models.
- Don't touch the owner's Robinhood scheduled tasks.

## Open items waiting on the owner
VAPID_PRIVATE_KEY secret (push alerts), a domain name, optional Google sign-in, regenerating the RIDB key.
