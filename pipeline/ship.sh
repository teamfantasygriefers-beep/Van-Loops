#!/bin/sh
# Copy built pages + the site's split-off data into the repo (run after build_page.py)
set -e
cd "$(dirname "$0")"
R=$(python3 -c 'import repo_path; print(repo_path.REPO)')
cp site_index.html $R/index.html
cp loops.html $R/artifact/index.html
rm -f $R/data/more-*.json $R/data/photos-*.js  # stage with: git add -A data/
cp site_more.json $R/$(cat site_more.name)
cp site_photos.js $R/$(cat site_photos.name)
echo "shipped $(cat site_more.name) $(cat site_photos.name)"
if [ -f lib/rig3d-three.js ]; then mkdir -p $R/lib $R/artifact/lib && cp lib/rig3d-three.js $R/lib/ && cp lib/rig3d-three.js $R/artifact/lib/ && mkdir -p $R/lib/rigs $R/artifact/lib/rigs && cp lib/rigs/*.glb $R/lib/rigs/ && cp lib/rigs/*.glb $R/artifact/lib/rigs/
cp lib/rigs/*.glb.js $R/artifact/lib/rigs/ 2>/dev/null; fi   # inside the repo, lib/ is edited in place
cp best_sites.json $R/tools/best_sites.json
python3 gen_maps.py
python3 make_pages.py
