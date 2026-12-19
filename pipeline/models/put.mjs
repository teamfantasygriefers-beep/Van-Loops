// put the baked textures back: base colour, mask (R clear coat, G roughness, B paint); no normal map
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import fs from 'fs';
const [,, inp, out, baseP, mrP, geo = ''] = process.argv;   // geo: prefix of panels.py's mesh, replaces the geometry
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS); const doc = await io.read(inp); const m = doc.getRoot().listMaterials()[0];
m.getBaseColorTexture().setImage(new Uint8Array(fs.readFileSync(baseP))).setMimeType('image/png');
m.getMetallicRoughnessTexture().setImage(new Uint8Array(fs.readFileSync(mrP))).setMimeType('image/png');
m.setNormalTexture(null); for (const t of doc.getRoot().listTextures()) if (t !== m.getBaseColorTexture() && t !== m.getMetallicRoughnessTexture()) t.dispose();   // the old normal map: don't ship it
if (geo) { const f = (n, T) => { const b = fs.readFileSync(`${geo}_${n}.bin`); return new T(b.buffer.slice(b.byteOffset, b.byteOffset + b.length)); };
  const pr = doc.getRoot().listMeshes()[0].listPrimitives()[0]; for (const s of pr.listSemantics()) if (!['POSITION', 'NORMAL', 'TEXCOORD_0'].includes(s)) pr.setAttribute(s, null);
  pr.getAttribute('POSITION').setArray(f('pos', Float32Array)); pr.getAttribute('NORMAL').setArray(f('nrm', Float32Array)); pr.getAttribute('TEXCOORD_0').setArray(f('uv', Float32Array)); pr.getIndices().setArray(f('idx', Uint32Array)); }
m.setMetallicFactor(0).setRoughnessFactor(1);
await io.write(out, doc); console.log('ok', out);
