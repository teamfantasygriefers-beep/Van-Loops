"""Write the inputs score_camps.py needs into the site repo: data/kb_bullets.json, data/loops_camps.json, data/national_parks.json."""
import json, re, sys, os
from repo_path import REPO as _REPO
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(_REPO, "data")
URL = {'ProMaster Forum': 'https://www.promasterforum.com/threads/{}/', 'Van Living Forum': 'https://www.vanlivingforum.com/threads/{}/',
       'Expedition Portal': 'https://forum.expeditionportal.com/threads/{}/', 'iRV2': 'https://www.irv2.com/threads/{}/',
       'Sprinter-Source': 'https://sprinter-source.com/forums/index.php?threads/{}/'}
B, sec = [], ''
for line in open('kb.md').read().split('\n'):
    if line.startswith('## '): sec = line[3:]; continue
    if not line.startswith('- ') or sec.startswith(('General', 'Sources', 'Cross')): continue
    m = re.search(r'\(([^()]*\d{3,}[^()]*)\)\s*$', line.strip())
    if not m: continue
    f = re.search(r'(ProMaster Forum|Van Living Forum|Expedition Portal|iRV2|Sprinter-Source)\s+(\d+)', m.group(1))
    if not f: continue
    body = line[2:m.start()].strip()
    ym = re.match(r'^(.{1,120}?)\((\d{4})\):\s*', body)
    B.append([sec, (body[ym.end():] if ym else body).strip(), int(ym.group(2)) if ym else 0, f.group(1), URL[f.group(1)].format(f.group(2))])
json.dump(B, open(f'{OUT}/kb_bullets.json', 'w'), ensure_ascii=False, separators=(',', ':'))
h = open('site_index.html').read(); a = h.index('<script id="data" type="application/json">') + 42
D = json.loads(h[a:h.index('</script>', a)].replace('<\\/', '</'))
ll = {}
for p in D['plans']:
    for g, x in zip(p['legs'], p.get('stopsLL') or []): ll.setdefault(g['to'], x)
sys.path.insert(0, '.')
import make_pages_slugs as S
L = [[c['name'], ll[c['stop']][0], ll[c['stop']][1], 1 if c.get('best') else 0, S.CS.get(c['id'], '')] for c in D['camps'] if c.get('stop') in ll]
json.dump(L, open(f'{OUT}/loops_camps.json', 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump([[n[0], n[1], n[2]] for n in D['NP']], open(f'{OUT}/national_parks.json', 'w'), ensure_ascii=False)
print('bullets', len(B), 'loops camps', len(L), 'parks', len(D['NP']))
