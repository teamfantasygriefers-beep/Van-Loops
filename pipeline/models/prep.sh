#!/bin/bash
# prep.sh <meshy original glb> <name> <work dir> [ratio]  — src/<name>.car.glb (slim, 2048 textures) and src/<name>.hi.npz (full-detail points and normals) for car.py
set -e; cd "$(dirname "$0")"; G=./node_modules/.bin/gltf-transform; T=$3/prep_$2
$G weld $1 ${T}_a.glb >/dev/null; $G simplify ${T}_a.glb ${T}_b.glb --ratio ${4:-0.02} --error 0.004 >/dev/null; $G resize ${T}_b.glb src/$2.car.glb --width 2048 --height 2048 >/dev/null
$G simplify ${T}_a.glb ${T}_h.glb --ratio 0.2 --error 0.0006 >/dev/null; node dump.mjs ${T}_h.glb ${T}_h
python3 - ${T}_h src/$2.hi.npz <<'P'
import numpy as np, sys
P, N = [np.fromfile(f'{sys.argv[1]}_{k}.bin', np.float32).reshape(-1, 3) for k in ('pos', 'nrm')]; lo, hi = P.min(0), P.max(0); o = np.lexsort(np.round((P - lo) * 200).T.astype(int)); P, N = P[o], N[o]
np.savez_compressed(sys.argv[2], p=np.round((P - lo) / (hi - lo) * 65535).astype(np.uint16), n=np.round(N * 127).astype(np.int8), lo=lo, hi=hi)
P
