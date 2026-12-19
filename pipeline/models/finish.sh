#!/bin/bash
# finish.sh <simplified glb> <vehicle key> <work prefix> <out glb>  — normals, true panels, new UVs, bake, textures, compress
# needs: npm install (here), python3 with numpy, scipy, pillow, xatlas.
set -e; cd "$(dirname "$0")"; G=./node_modules/.bin/gltf-transform; S=$1; K=$2; W=$3; O=$4
node smooth.mjs $S ${W}_n.glb 6 0.4 28 "" 1 0.003
node dump.mjs ${W}_n.glb $W >/dev/null
python3 panels.py $W $K
node export_base.mjs $S $W >/dev/null
python3 bake.py $W $(ls ${W}_base.* | grep -v png | head -1 || echo ${W}_base.png) ${W}_mr.png $K ${W}b
node put.mjs ${W}_n.glb ${W}_b.glb ${W}b_base.png ${W}b_mr.png $W >/dev/null
$G resize ${W}_b.glb ${W}_r.glb --width 1024 --height 1024 >/dev/null 2>&1
$G webp ${W}_r.glb ${W}_w1.glb --slots "baseColorTexture" --quality 88 >/dev/null 2>&1
$G webp ${W}_w1.glb ${W}_w2.glb --slots "metallicRoughnessTexture" --lossless true >/dev/null 2>&1
$G quantize ${W}_w2.glb $O >/dev/null 2>&1
echo "$K -> $O $(stat -c%s $O) bytes"
