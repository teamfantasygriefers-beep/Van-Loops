#!/bin/sh
# Copy built pages + the site's split-off data into the repo (run after build_page.py)
set -e
R=../van-loops
cp site_index.html $R/index.html
cp loops.html $R/artifact/index.html
rm -f $R/data/more-*.json $R/data/photos-*.js  # stage with: git add -A data/
cp site_more.json $R/$(cat site_more.name)
cp site_photos.js $R/$(cat site_photos.name)
echo "shipped $(cat site_more.name) $(cat site_photos.name)"
mkdir -p $R/lib $R/artifact/lib && cp lib/rig3d-three.js $R/lib/ && cp lib/rig3d-three.js $R/artifact/lib/
