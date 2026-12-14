"""Rebuild the per-leg forum tips from the knowledge base and write them into both pages.
Usage: python3 tools/refresh_forum.py <kb.md>   (run from the repo root)
Updates forum.json, index.html (GitHub site) and artifact/index.html (claude.ai page). Prints CHANGED or UNCHANGED."""
import json, subprocess, sys, os
kb = sys.argv[1]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
subprocess.run([sys.executable, 'tools/forum_tips.py', kb, 'artifact/index.html', '/tmp/forum_new.json'], check=True)

# Nationwide rankings: rewrite data/kb_bullets.json; the Recreation.gov workflow re-scores every campground when it changes.
import re
URL = {'ProMaster Forum': 'https://www.promasterforum.com/threads/{}/', 'Van Living Forum': 'https://www.vanlivingforum.com/threads/{}/',
       'Expedition Portal': 'https://forum.expeditionportal.com/threads/{}/', 'iRV2': 'https://www.irv2.com/threads/{}/',
       'Sprinter-Source': 'https://sprinter-source.com/forums/index.php?threads/{}/'}
B, sec = [], ''
for line in open(kb).read().split('\n'):
    if line.startswith('## '): sec = line[3:]; continue
    if not line.startswith('- ') or sec.startswith(('General', 'Sources', 'Cross')): continue
    m = re.search(r'\(([^()]*\d{3,}[^()]*)\)\s*$', line.strip())
    f = m and re.search(r'(ProMaster Forum|Van Living Forum|Expedition Portal|iRV2|Sprinter-Source)\s+(\d+)', m.group(1))
    if not f: continue
    body = line[2:m.start()].strip(); ym = re.match(r'^(.{1,120}?)\((\d{4})\):\s*', body)
    B.append([sec, (body[ym.end():] if ym else body).strip(), int(ym.group(2)) if ym else 0, f.group(1), URL[f.group(1)].format(f.group(2))])
kbp = 'data/kb_bullets.json'
oldkb = json.load(open(kbp)) if os.path.exists(kbp) else None
if B and B != oldkb:
    json.dump(B, open(kbp, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('KB-CHANGED', len(B), 'bullets for the nationwide rankings')
new = json.load(open('/tmp/forum_new.json'))
old = json.load(open('forum.json')) if os.path.exists('forum.json') else None
if old == new:
    print('UNCHANGED'); sys.exit(0)
TAG = '<script id="data" type="application/json">'
for page, compact in (('index.html', True), ('artifact/index.html', False)):
    t = open(page).read(); a = t.index(TAG) + len(TAG); b = t.index('</script>', a)
    D = json.loads(t[a:b].replace('<\\/', '</'))
    D['FT'] = new
    s = json.dumps(D, ensure_ascii=False, separators=(',', ':') if compact else None).replace('</', '<\\/')
    open(page, 'w').write(t[:a] + s + t[b:])
json.dump(new, open('forum.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('CHANGED', len(new['T']), 'tips,', len(new['S']), 'stops,', len(new['W']), 'drives')
