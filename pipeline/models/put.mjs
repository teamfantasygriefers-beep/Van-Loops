// put the baked textures back: base colour, mask (R clear coat, G roughness, B paint); no normal map
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import fs from 'fs';
const [,, inp, out, baseP, mrP] = process.argv;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS); const doc = await io.read(inp); const m = doc.getRoot().listMaterials()[0];
m.getBaseColorTexture().setImage(new Uint8Array(fs.readFileSync(baseP))).setMimeType('image/png');
m.getMetallicRoughnessTexture().setImage(new Uint8Array(fs.readFileSync(mrP))).setMimeType('image/png');
const nt = m.getNormalTexture(); m.setNormalTexture(null); if (nt && !nt.listParents().some(p => p !== doc.getRoot())) nt.dispose();
m.setMetallicFactor(0).setRoughnessFactor(1);
await io.write(out, doc); console.log('ok', out);
