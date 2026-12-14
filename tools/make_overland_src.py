"""Build data/overland_src.json from a curated item list + the forum knowledge base.
usage: python3 tools/make_overland_src.py items.txt kb.md data/overland_src.json"""
import re, json, sys
items_f, kb_f, out_f = sys.argv[1:4]
URL = {'Expedition Portal': 'https://forum.expeditionportal.com/threads/{}/',
       'ProMaster Forum': 'https://www.promasterforum.com/threads/{}/',
       'Van Living Forum': 'https://www.vanlivingforum.com/threads/{}/',
       'iRV2': 'https://www.irv2.com/forums/threads/{}/'}
bul = [l[2:] for l in open(kb_f, encoding='utf-8').read().split('\n') if l.startswith('- ')]
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:60]
out = []; seen = set()
for line in open(items_f, encoding='utf-8'):
    if not line.strip() or line.startswith('#'): continue
    name, kind, tag, st, q, near, notes, rx = line.rstrip('\n').split('|', 7)
    r = re.compile(rx, re.I)
    src = []
    for b in bul:
        if not r.search(b): continue
        m = re.search(r'\((\d{4})', b); yr = int(m.group(1)) if m else None
        tagged = bool(re.match(r'\[(2WD|HC|4x4|hard 4x4)\]', b))
        for fm in re.finditer(r'\((Expedition Portal|ProMaster Forum|Van Living Forum|iRV2) (\d+)', b):
            src.append((tagged, yr or 0, fm.group(1), fm.group(2)))
    src.sort(key=lambda s: (-s[0], -s[1]))
    S = []; ids = set()
    for t, y, f, i in src:
        if i in ids: continue
        ids.add(i); S.append([f, y or None, URL[f].format(i)])
        if len(S) >= 4: break
    sid = slug(name)
    if sid in seen: continue
    seen.add(sid)
    out.append({'id': sid, 'name': name, 'kind': kind, 'tag': tag, 'region': st,
                'notes': notes, 'sources': S, 'nsrc': len(ids), 'geocode_query': q,
                'near': [float(x) for x in near.split(',')] if near.strip() else None})
json.dump(out, open(out_f, 'w'), indent=1, ensure_ascii=False)
print(len(out), 'items;', sum(1 for o in out if not o['sources']), 'without sources')
for o in out:
    if not o['sources']: print('  NOSRC', o['name'])
