// feature-preserving panel smoothing for a Meshy body: moves vertices only along their normal, ignores neighbours across creases,
// keeps UV seams closed (vertices grouped by position), then rebuilds crease-aware normals. Optionally swaps in a cleaned base colour.
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import fs from 'fs';
const [,, inp, out, itS = '30', lamS = '0.5', creaseS = '28', baseImg = '', dropN = '0', capS = '0.008'] = process.argv;
const ITER = +itS, LAM = +lamS, COSF = Math.cos(+creaseS * Math.PI / 180);
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
const doc = await io.read(inp);
const prim = doc.getRoot().listMeshes()[0].listPrimitives()[0];
const P = prim.getAttribute('POSITION'), idx = prim.getIndices().getArray(), nV = P.getCount(), nF = idx.length / 3;
const pos = new Float64Array(nV * 3); { const v = [0, 0, 0]; for (let i = 0; i < nV; i++) { P.getElement(i, v); pos[i * 3] = v[0]; pos[i * 3 + 1] = v[1]; pos[i * 3 + 2] = v[2]; } }
// unique positions
const key = i => `${Math.round(pos[i * 3] * 1e5)},${Math.round(pos[i * 3 + 1] * 1e5)},${Math.round(pos[i * 3 + 2] * 1e5)}`;
const map = new Map(), uid = new Int32Array(nV); let nU = 0;
for (let i = 0; i < nV; i++) { const k = key(i); let u = map.get(k); if (u === undefined) { u = nU++; map.set(k, u); } uid[i] = u; }
const up = new Float64Array(nU * 3); for (let i = 0; i < nV; i++) { const u = uid[i]; up[u * 3] = pos[i * 3]; up[u * 3 + 1] = pos[i * 3 + 1]; up[u * 3 + 2] = pos[i * 3 + 2]; }
const F = new Int32Array(nF * 3); for (let f = 0; f < nF * 3; f++) F[f] = uid[idx[f]];
// vertex -> faces (CSR)
const cnt = new Int32Array(nU + 1); for (let f = 0; f < nF * 3; f++) cnt[F[f] + 1]++; for (let i = 0; i < nU; i++) cnt[i + 1] += cnt[i];
const vf = new Int32Array(nF * 3), fill = cnt.slice(0, nU); for (let f = 0; f < nF; f++) for (let k = 0; k < 3; k++) vf[fill[F[f * 3 + k]]++] = f;
// neighbours (CSR, unique)
const nbr = []; for (let u = 0; u < nU; u++) { const s = new Set(); for (let j = cnt[u]; j < cnt[u + 1]; j++) { const f = vf[j]; for (let k = 0; k < 3; k++) { const w = F[f * 3 + k]; if (w !== u) s.add(w); } } nbr.push(Int32Array.from(s)); }
const fn = new Float64Array(nF * 3), fa = new Float64Array(nF), vn = new Float64Array(nU * 3);
function normals() {
  for (let f = 0; f < nF; f++) { const a = F[f * 3] * 3, b = F[f * 3 + 1] * 3, c = F[f * 3 + 2] * 3;
    const ux = up[b] - up[a], uy = up[b + 1] - up[a + 1], uz = up[b + 2] - up[a + 2], wx = up[c] - up[a], wy = up[c + 1] - up[a + 1], wz = up[c + 2] - up[a + 2];
    let nx = uy * wz - uz * wy, ny = uz * wx - ux * wz, nz = ux * wy - uy * wx; const l = Math.hypot(nx, ny, nz) || 1e-12; fa[f] = l / 2; fn[f * 3] = nx / l; fn[f * 3 + 1] = ny / l; fn[f * 3 + 2] = nz / l; }
  vn.fill(0); for (let u = 0; u < nU; u++) { let x = 0, y = 0, z = 0; for (let j = cnt[u]; j < cnt[u + 1]; j++) { const f = vf[j]; x += fn[f * 3] * fa[f]; y += fn[f * 3 + 1] * fa[f]; z += fn[f * 3 + 2] * fa[f]; } const l = Math.hypot(x, y, z) || 1; vn[u * 3] = x / l; vn[u * 3 + 1] = y / l; vn[u * 3 + 2] = z / l; }
}
const disp = new Float64Array(nU), orig = up.slice(), CAP = +capS;
// how close each point is to a surface it isn't joined to (a layer under the skin at door gaps, an inner shell): it may move only a fraction of that gap
const capU = new Float64Array(nU).fill(+capS), R = 0.03, cell = R, grid = new Map(), gk = (x, y, z) => `${x},${y},${z}`;
for (let u = 0; u < nU; u++) { const k = gk(Math.floor(up[u * 3] / cell), Math.floor(up[u * 3 + 1] / cell), Math.floor(up[u * 3 + 2] / cell)); let a = grid.get(k); if (!a) grid.set(k, a = []); a.push(u); }
const mark = new Int32Array(nU).fill(-1);
for (let u = 0; u < nU; u++) {
  let ring = [u]; mark[u] = u; for (let r = 0; r < 4; r++) { const nx = []; for (const a of ring) for (const w of nbr[a]) if (mark[w] !== u) { mark[w] = u; nx.push(w); } ring = nx; }
  const cx = Math.floor(up[u * 3] / cell), cy = Math.floor(up[u * 3 + 1] / cell), cz = Math.floor(up[u * 3 + 2] / cell); let dmin = 1e9;
  for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) for (let k = -1; k <= 1; k++) { const a = grid.get(gk(cx + i, cy + j, cz + k)); if (!a) continue; for (const w of a) { if (mark[w] === u) continue; const d = Math.hypot(up[w * 3] - up[u * 3], up[w * 3 + 1] - up[u * 3 + 1], up[w * 3 + 2] - up[u * 3 + 2]); if (d < dmin) dmin = d; } }
  if (dmin < R) capU[u] = Math.min(capU[u], 0.3 * dmin);
}
let frozen = 0; for (let u = 0; u < nU; u++) if (capU[u] < +capS) frozen++;
let el = 0; for (let f = 0; f < nF; f++) { const a = F[f * 3] * 3, b = F[f * 3 + 1] * 3; el += Math.hypot(up[a] - up[b], up[a + 1] - up[b + 1], up[a + 2] - up[b + 2]); } el /= nF; const STEPCAP = el * .2;
let COSF_R = 0;
function step(lam, cosf = COSF) {
  normals();
  for (let u = 0; u < nU; u++) { const nx = vn[u * 3], ny = vn[u * 3 + 1], nz = vn[u * 3 + 2]; let sx = 0, sy = 0, sz = 0, sw = 0;
    for (const w of nbr[u]) { const d = nx * vn[w * 3] + ny * vn[w * 3 + 1] + nz * vn[w * 3 + 2]; if (d < cosf) continue; const wt = 1 / (Math.hypot(up[w * 3] - up[u * 3], up[w * 3 + 1] - up[u * 3 + 1], up[w * 3 + 2] - up[u * 3 + 2]) + 1e-6); sx += up[w * 3] * wt; sy += up[w * 3 + 1] * wt; sz += up[w * 3 + 2] * wt; sw += wt; }
    if (sw < 1e-9 || nbr[u].length < 3) { disp[u] = 0; continue; }
    disp[u] = Math.max(-STEPCAP, Math.min(STEPCAP, ((sx / sw - up[u * 3]) * nx + (sy / sw - up[u * 3 + 1]) * ny + (sz / sw - up[u * 3 + 2]) * nz) * lam)); }
  for (let u = 0; u < nU; u++) { up[u * 3] += disp[u] * vn[u * 3]; up[u * 3 + 1] += disp[u] * vn[u * 3 + 1]; up[u * 3 + 2] += disp[u] * vn[u * 3 + 2];
    const dx = up[u * 3] - orig[u * 3], dy = up[u * 3 + 1] - orig[u * 3 + 1], dz = up[u * 3 + 2] - orig[u * 3 + 2], d = Math.hypot(dx, dy, dz); if (d > capU[u]) { const k = capU[u] / d; up[u * 3] = orig[u * 3] + dx * k; up[u * 3 + 1] = orig[u * 3 + 1] + dy * k; up[u * 3 + 2] = orig[u * 3 + 2] + dz * k; } }
}
for (let it = 0; it < ITER; it++) { step(LAM); step(-LAM * 1.06); }   // Taubin pair: no shrinking
if (process.env.REGION) {   // flatten Meshy's invented window and door recesses on the side panels behind the cab
  const RG = JSON.parse(process.env.REGION); let xmin = 1e9, xmax = -1e9, ymin = 1e9, ymax = -1e9;
  for (let u = 0; u < nU; u++) { xmin = Math.min(xmin, up[u * 3]); xmax = Math.max(xmax, up[u * 3]); ymin = Math.min(ymin, up[u * 3 + 1]); ymax = Math.max(ymax, up[u * 3 + 1]); }
  const sc = RG.L / (xmax - xmin); normals(); const inR = new Uint8Array(nU); let nR = 0;
  for (let u = 0; u < nU; u++) { const xi = (xmax - up[u * 3]) * sc, hi = (up[u * 3 + 1] - ymin) * sc, top = (ymax - ymin) * sc;
    if (xi > 1.5 && xi < RG.bp - 1.5 && hi > RG.hLo && hi < top - RG.top && Math.abs(up[u * 3 + 2]) * sc > RG.zIn && up[u * 3 + 2] * vn[u * 3 + 2] > -.2) { inR[u] = 1; nR++; } }
  const keepCap = capU.slice(), COS0 = COSF; for (let u = 0; u < nU; u++) capU[u] = inR[u] ? Math.min(RG.cap, keepCap[u] < +capS ? keepCap[u] : RG.cap) : 0;
  orig.set(up);   // everything else stays where the first pass left it
  COSF_R = Math.cos(RG.crease * Math.PI / 180);
  for (let it = 0; it < RG.iters; it++) { step(LAM, COSF_R); step(-LAM * 1.06, COSF_R); }
  console.log('region verts', nR);
}
normals();
// write positions back, crease-aware normals per original vertex
const NA = prim.getAttribute('NORMAL'), pa = P.getArray(), na = NA ? NA.getArray() : null;
for (let i = 0; i < nV; i++) { const u = uid[i]; pa[i * 3] = up[u * 3]; pa[i * 3 + 1] = up[u * 3 + 1]; pa[i * 3 + 2] = up[u * 3 + 2]; }
if (na) { // own faces first: those that use this exact vertex index
  const own = new Map(); for (let f = 0; f < nF; f++) for (let k = 0; k < 3; k++) { const i = idx[f * 3 + k]; let a = own.get(i); if (!a) own.set(i, a = []); a.push(f); }
  for (let i = 0; i < nV; i++) { const u = uid[i], of = own.get(i) || []; let bx = 0, by = 0, bz = 0; for (const f of of) { bx += fn[f * 3]; by += fn[f * 3 + 1]; bz += fn[f * 3 + 2]; } const bl = Math.hypot(bx, by, bz) || 1; bx /= bl; by /= bl; bz /= bl;
    let x = 0, y = 0, z = 0; for (let j = cnt[u]; j < cnt[u + 1]; j++) { const f = vf[j]; if (fn[f * 3] * bx + fn[f * 3 + 1] * by + fn[f * 3 + 2] * bz < 0.7) continue; x += fn[f * 3] * fa[f]; y += fn[f * 3 + 1] * fa[f]; z += fn[f * 3 + 2] * fa[f]; }
    const l = Math.hypot(x, y, z) || 1; na[i * 3] = x / l; na[i * 3 + 1] = y / l; na[i * 3 + 2] = z / l; }
  NA.setArray(na); }
P.setArray(pa);
const mat = prim.getMaterial();
if (baseImg) { const t = mat.getBaseColorTexture(); t.setImage(new Uint8Array(fs.readFileSync(baseImg))); t.setMimeType(baseImg.endsWith('.png') ? 'image/png' : 'image/jpeg'); }
if (dropN === '1') mat.setNormalTexture(null);
await io.write(out, doc);
console.log('unique verts', nU, 'faces', nF, 'iters', ITER, 'edge', el.toFixed(4), 'cap', CAP, 'limited near layers', frozen);
