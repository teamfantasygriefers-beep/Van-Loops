"""Rebuild the per-leg forum tips from the knowledge base and write them into both pages.
Usage: python3 tools/refresh_forum.py <kb.md>   (run from the repo root)
Updates forum.json, index.html (GitHub site) and artifact/index.html (claude.ai page). Prints CHANGED or UNCHANGED."""
import json, subprocess, sys, os
kb = sys.argv[1]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
subprocess.run([sys.executable, 'tools/forum_tips.py', kb, 'artifact/index.html', '/tmp/forum_new.json'], check=True)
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
