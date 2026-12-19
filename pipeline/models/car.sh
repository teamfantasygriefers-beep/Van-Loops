#!/bin/bash
# car.sh <simplified glb> <key in cars.json> <work prefix> <out glb>  — measured fit, shading from the full mesh, new UVs, paint mask, compress
set -e; cd "$(dirname "$0")"; G=./node_modules/.bin/gltf-transform; S=$1; K=$2; W=$3; O=$4
# src/<key>.hi.npz holds the full-detail mesh's points and normals
cp $S ${W}_n.glb; node dump.mjs $S $W >/dev/null; node export_base.mjs $S $W >/dev/null
python3 car.py $W $(ls ${W}_base.* | head -1) ${W}_mr.png $K ${W}b
node put.mjs ${W}_n.glb ${W}_b.glb ${W}b_base.png ${W}b_mr.png $W >/dev/null
$G resize ${W}_b.glb ${W}_r.glb --width 1024 --height 1024 >/dev/null 2>&1
$G webp ${W}_r.glb ${W}_w1.glb --slots "baseColorTexture" --quality 88 >/dev/null 2>&1
$G webp ${W}_w1.glb ${W}_w2.glb --slots "metallicRoughnessTexture" --lossless true >/dev/null 2>&1
$G quantize ${W}_w2.glb $O >/dev/null 2>&1
echo "$K -> $O $(stat -c%s $O) bytes"
