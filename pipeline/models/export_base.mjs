import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import fs from 'fs';
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS); const doc = await io.read(process.argv[2]); const m = doc.getRoot().listMaterials()[0];
for (const [n, t] of [['base', m.getBaseColorTexture()], ['normal', m.getNormalTexture()], ['mr', m.getMetallicRoughnessTexture()]]) if (t) { const ext = t.getMimeType().split('/')[1]; fs.writeFileSync(`${process.argv[3]}_${n}.${ext}`, t.getImage()); console.log(n, ext, t.getSize()); }
