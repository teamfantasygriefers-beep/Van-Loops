// dump the mesh for baking: positions, normals, uvs, indices (+ the textures) to <prefix>_*.bin / images
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import fs from 'fs';
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS); const doc = await io.read(process.argv[2]); const pre = process.argv[3];
const node = doc.getRoot().listNodes().find(n => n.getMesh()); const M = node ? node.getWorldMatrix() : null;
const prim = doc.getRoot().listMeshes()[0].listPrimitives()[0];
const P = prim.getAttribute('POSITION').getArray(), N = prim.getAttribute('NORMAL').getArray(), U = prim.getAttribute('TEXCOORD_0').getArray(), I = prim.getIndices().getArray();
const pw = new Float32Array(P.length), nw = new Float32Array(N.length);
for (let i = 0; i < P.length; i += 3) { const [x, y, z] = [P[i], P[i + 1], P[i + 2]]; pw[i] = M[0] * x + M[4] * y + M[8] * z + M[12]; pw[i + 1] = M[1] * x + M[5] * y + M[9] * z + M[13]; pw[i + 2] = M[2] * x + M[6] * y + M[10] * z + M[14];
  const [a, b, c] = [N[i], N[i + 1], N[i + 2]]; let nx = M[0] * a + M[4] * b + M[8] * c, ny = M[1] * a + M[5] * b + M[9] * c, nz = M[2] * a + M[6] * b + M[10] * c; const l = Math.hypot(nx, ny, nz) || 1; nw[i] = nx / l; nw[i + 1] = ny / l; nw[i + 2] = nz / l; }
fs.writeFileSync(pre + '_pos.bin', Buffer.from(pw.buffer)); fs.writeFileSync(pre + '_nrm.bin', Buffer.from(nw.buffer)); fs.writeFileSync(pre + '_uv.bin', Buffer.from(new Float32Array(U).buffer)); fs.writeFileSync(pre + '_idx.bin', Buffer.from(new Uint32Array(I).buffer));
console.log('verts', P.length / 3, 'tris', I.length / 3, 'world matrix identity?', M.every((v, i) => Math.abs(v - [1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1][i]) < 1e-6));
