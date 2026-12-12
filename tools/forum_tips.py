"""Match knowledge-base forum findings (kb.md) to each stop and each drive -> forum.json (D.FT)."""
import json, re
from collections import defaultdict

import sys
KBPATH = sys.argv[1] if len(sys.argv) > 1 else 'kb.md'
PAGE = sys.argv[2] if len(sys.argv) > 2 else 'loops.html'
KB = open(KBPATH).read().split('\n## Sources')[0]
URL = {'ProMaster Forum': 'https://www.promasterforum.com/threads/{}/', 'Van Living Forum': 'https://www.vanlivingforum.com/threads/{}/',
       'Expedition Portal': 'https://forum.expeditionportal.com/threads/{}/', 'iRV2': 'https://www.irv2.com/threads/{}/',
       'Sprinter-Source': 'https://sprinter-source.com/forums/index.php?threads/{}/'}
SHORT = {'ProMaster Forum': 'ProMaster Forum', 'Van Living Forum': 'Van Living Forum', 'Expedition Portal': 'Expedition Portal', 'iRV2': 'iRV2', 'Sprinter-Source': 'Sprinter-Source'}
REGION = {'CA': 'California', 'WA': 'Pacific Northwest', 'OR': 'Pacific Northwest', 'NV': 'Great Basin', 'AZ': 'Desert Southwest', 'NM': 'Desert Southwest', 'UT': 'Utah'}
for s in 'ID MT WY CO ND SD NE KS'.split(): REGION[s] = 'Rockies'
for s in 'TX OK AR LA MS'.split(): REGION[s] = 'South Central'
for s in 'MN WI MI IL IN IA MO OH'.split(): REGION[s] = 'Great Lakes'
for s in 'TN NC SC GA AL FL'.split(): REGION[s] = 'Southeast'
for s in 'NY PA NJ MD DE VA WV KY'.split(): REGION[s] = 'Mid-Atlantic'
for s in 'ME NH VT MA CT RI'.split(): REGION[s] = 'New England'
for s in 'AK BC YT AB'.split(): REGION[s] = 'Alaska'

# ---- parse bullets with their region section
B = []
sec = ''
for line in KB.split('\n'):
    if line.startswith('## '): sec = line[3:]; continue
    if not line.startswith('- '): continue
    m = re.search(r'\(([^()]*\d{3,}[^()]*)\)\s*$', line.strip())
    if not m: continue
    body = line[2:m.start()].strip()
    srcs = []
    cur = None
    for part in re.split(r'[;,]\s*', m.group(1)):
        f = re.match(r'(ProMaster Forum|Van Living Forum|Expedition Portal|iRV2|Sprinter-Source)\s+(\d+)', part.strip())
        if f: cur = f.group(1); srcs.append((cur, f.group(2)))
        elif cur and re.fullmatch(r'\d+', part.strip()): srcs.append((cur, part.strip()))
    if not srcs: continue
    ym = re.match(r'^(.{1,120}?)\((\d{4})\):\s*', body)
    year = int(ym.group(2)) if ym else 0
    text = body[ym.end():] if ym else body
    # drop "Name:" asides from other members inside the bullet
    text = re.sub(r'(?:(?<=\. )|(?<=; )|^)[A-Za-z0-9_.\-]{3,24}(?:, [A-Za-z0-9_.\-]{3,24})*: ', '', text)
    text = text.strip()
    if len(text) > 330:
        cut = text[:330]
        k = max(cut.rfind('; '), cut.rfind('. '))
        text = (cut[:k] if k > 160 else cut.rsplit(' ', 1)[0]).rstrip(' ;,.–') + '…'
    B.append(dict(sec=sec, year=year, text=text, src=srcs[0], low=body.lower()))
print('bullets', len(B))

t = open(PAGE).read(); a = t.index('<script id="data" type="application/json">') + 42; b = t.index('</script>', a)
D = json.loads(t[a:b].replace('<\\/', '</'))
AL = D['AL'] if 'AL' in D else json.load(open('alerts.json'))
camps = defaultdict(list)
for c in D['camps']: camps[c['stop']].append(c['name'])

GENERIC = {'home', 'optional', 'heading home', 'state beach', 'state park'}
COREQ = {'lodgepole': r'sequoia|kings canyon|generals', 'madison': r'yellowstone|old faithful|west yellowstone', 'burlington': r'humboldt|avenue of the giants|redwood',
         'fish creek': r'glacier|lake mcdonald', 'canyon': r'yellowstone', 'colonial creek': r'', 'green river': r'dinosaur|utah|vernal', 'bend': r'oregon|deschutes',
         'mammoth': r'mammoth lakes|eastern sierra|395|convict|june lake|mono', 'big oak flat': r'', 'pescadero': r'', 'tok': r'alaska'}
PARK = {'yose': 'yosemite', 'seki': 'sequoia|kings canyon', 'yell': 'yellowstone', 'grte': 'grand teton|teton', 'glac': 'glacier national|glacier np|going-to-the-sun|glacier\'s',
        'zion': 'zion', 'brca': 'bryce', 'care': 'capitol reef', 'lavo': 'lassen', 'crla': 'crater lake', 'mora': 'rainier', 'olym': 'olympic', 'noca': 'north cascades',
        'deva': 'death valley', 'jotr': 'joshua tree', 'grba': 'great basin', 'romo': 'rocky mountain national|rmnp|trail ridge|estes park', 'grsa': 'great sand dunes',
        'grca': 'grand canyon|south rim', 'meve': 'mesa verde', 'arch': 'arches|moab', 'dino': 'dinosaur', 'redw': 'redwood|prairie creek|gold bluffs|jedediah',
        'acad': 'acadia', 'grsm': 'smokies|smoky mountains', 'shen': 'shenandoah|skyline drive', 'blri': 'blue ridge parkway', 'caco': 'cape cod', 'asis': 'assateague',
        'piro': 'pictured rocks', 'indu': 'indiana dunes', 'cuva': 'cuyahoga', 'thro': 'theodore roosevelt', 'maca': 'mammoth cave', 'neri': 'new river gorge',
        'hosp': 'hot springs', 'dena': 'denali', 'kefj': 'seward|kenai', 'crmo': 'craters of the moon', 'pore': 'point reyes|tomales', 'depo': 'devils postpile|mammoth', 'colm': 'colorado national monument|grand junction|fruita'}

ALIAS = {'Donner Lake': ['donner'], 'Bishop Creek': ['bishop creek', 'bishop'], 'Lake Crescent': ['lake crescent', 'fairholme'], 'Sardine Lake / Lakes Basin': ['lakes basin', 'sardine lake', 'gold lake'],
         'Plumas-Eureka': ['plumas-eureka', 'graeagle'], 'Ohanapecosh': ['ohanapecosh'], 'Indiana Dunes': ['indiana dunes'], 'Mount Madonna': ['mount madonna', 'mt. madonna'],
         'Fowlers': ['mccloud', 'fowlers'], 'Hendy Woods / Anderson Valley': ['hendy woods', 'anderson valley', 'boonville'], 'Oh! Ridge / Lundy': ['june lake', 'lundy'],
         'Pine Creek Gorge': ['pine creek gorge', 'wellsboro', 'grand canyon of pennsylvania'], 'Wichita Mountains': ['wichita mountains'], 'Flint Hills / Council Grove': ['flint hills', 'council grove'],
         'Indian Cave': ['indian cave'], 'Ledges State Park': ['ledges'], 'Chicot State Park': ['chicot'], 'Fallen Leaf': ['fallen leaf', 'south lake tahoe', 'emerald bay', 'camp richardson'],
         'Hope Valley': ['hope valley', 'carson pass', 'sorensen'], 'Half Moon Bay': ['half moon bay', 'pillar point'], 'Tuolumne Meadows': ['tuolumne', 'tioga'], 'June Lake': ['june lake'], 'June Lake / Mammoth': ['june lake', 'mammoth lakes'],
         'Convict Lake': ['convict lake'], 'Tuttle Creek / Lone Pine': ['tuttle creek', 'lone pine', 'alabama hills'], 'Red Rock Canyon': ['red rock canyon'], 'Water Canyon / Winnemucca': ['winnemucca', 'water canyon']}
def phrases(stop):
    out = list(ALIAS.get(stop, []))
    for part in re.split(r'\s*/\s*|,\s*', re.sub(r'\(.*?\)', '', stop)):
        p = part.strip().lower()
        if len(p) >= 4 and p not in GENERIC: out.append(p)
    for c in camps.get(stop, []):
        p = re.sub(r'\b(sp|sb|srа|sra|np|campground|county parks? (camping|reservations)|\(.*?\))\b', '', c.lower()).strip(' .')
        p = re.sub(r'\s+', ' ', re.sub(r'\(.*?\)', '', p)).strip()
        if len(p) >= 5 and 'county parks' not in c.lower(): out.append(p)
    return list(dict.fromkeys(out))

def wre(p): return re.compile(r'(?<![a-z])' + re.escape(p).replace("\\'", "['’]?") + r'(?![a-z])')

stops = set(AL['st'])
TIPS = {}
used_by = defaultdict(int)
for stop in sorted(stops):
    st = AL['st'].get(stop); reg = REGION.get(st)
    if not reg: continue
    ph = [(p, wre(p)) for p in phrases(stop)]
    park = AL['np'].get(stop); prx = re.compile(PARK[park]) if park in PARK else None
    scored = []
    for i, x in enumerate(B):
        if not x['sec'].startswith(reg): continue
        s = 0
        for p, rx in ph:
            if rx.search(x['low']):
                cr = COREQ.get(p)
                if cr is not None and cr and not re.search(cr, x['low']): continue
                s += 3 if ' ' in p or len(p) > 7 else 2
        if prx and prx.search(x['low']): s += 1
        if s < 2: continue
        s += (x['year'] >= 2019) + (x['year'] >= 2023) - (x['year'] and x['year'] < 2012)
        scored.append((s, x['year'], i))
    scored.sort(reverse=True)
    TIPS[stop] = [i for _, _, i in scored[:4]]

# ---- drives
HW = re.compile(r'\b(I|US|CA|Hwy|SR|Highway|Route|WA|OR|UT|NV|ID|MT|WY|CO|AZ|NM|TX|NC|VA|KY|ME|VT|NH|NY|MD)[- ]?(\d{1,3})\b')
NAMED = re.compile(r"((?:[A-Z][\w'.]+ )+(?:Pass|Grade|Parkway|Byway|Loop|Trace|Highway|Canyon|Gorge|Notch|Summit|Road|Rd|Tunnels?|Bridge|Valley))|Avenue of the Giants|Going-to-the-Sun|Tioga|Beartooth|Trail Ridge|Kancamagus|Natchez Trace|Skyline Drive|Big Sur|Lost Coast")
def hwnorm(kind, n):
    return ('I' if kind == 'I' else 'R') + n
def route_tokens(r):
    toks = set()
    for k, n in HW.findall(r): toks.add(hwnorm(k, n))
    for m in re.finditer(r'(?:^|→\s*|\s)(\d{2,3})(?=\s|$|\s*(?:north|south|east|west|→|over|through|via|to))', r):
        toks.add('R' + m.group(1))
    named = set(m.group(0).strip() for m in NAMED.finditer(r))
    named = {n for n in named if n.lower() not in ('north rim', 'south rim') and len(n) >= 4}
    return toks, named
BH = []
for x in B:
    toks = set(hwnorm(k, n) for k, n in HW.findall(x['text']))
    BH.append(toks)

PLSTOP = {'North', 'South', 'East', 'West', 'Highway', 'Road', 'Lake', 'Pass', 'Canyon', 'Park', 'Hwy', 'Blvd', 'Route', 'Loop', 'Valley', 'Mount', 'Business', 'Parkway', 'State', 'County', 'Street', 'Avenue', 'Bridge', 'River', 'Then', 'Back', 'Take', 'Exit', 'Turn', 'Scenic', 'Drive', 'Coast', 'Home'}
WAY = {}
for p in D['plans']:
    for L, g in enumerate(p['legs']):
        toks, named = route_tokens(g['route'] + ' ' + (g.get('way') or ''))
        places = {w.lower() for w in re.findall(r"\b([A-Z][a-z]{3,}(?: [A-Z][a-z]{3,})?)\b", g['route']) if w.split()[0] not in PLSTOP}
        sts = {AL['st'].get(g['frm']), AL['st'].get(g['to'])}
        regs = {REGION.get(s) for s in sts if s}
        if not regs: continue
        scored = []
        skip = set(TIPS.get(g['to'], []))
        for i, x in enumerate(B):
            if i in skip or not any(x['sec'].startswith(r) for r in regs if r): continue
            s = 0
            for n in named:
                if wre(n.lower()).search(x['low']): s += 3
            for tk in toks & BH[i]: s += 1 if tk.startswith('I') else 2
            for pl in places:
                if wre(pl).search(x['low']): s += 1
            if s < 2 or (not named and s < 3): continue
            s += (x['year'] >= 2019) + (x['year'] >= 2023)
            scored.append((s, x['year'], i))
        scored.sort(reverse=True)
        if scored: WAY[f"{p['key']}|{L}"] = [i for _, _, i in scored[:3]]

keep = sorted({i for v in list(TIPS.values()) + list(WAY.values()) for i in v})
remap = {i: k for k, i in enumerate(keep)}
T = []
for i in keep:
    x = B[i]; f, tid = x['src']
    T.append([x['text'][:1].upper() + x['text'][1:], x['year'], SHORT[f], URL[f].format(tid)])
out = dict(T=T, S={s: [remap[i] for i in v] for s, v in TIPS.items() if v}, W={k: [remap[i] for i in v] for k, v in WAY.items()})
json.dump(out, open(sys.argv[3] if len(sys.argv) > 3 else 'forum.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('tips', len(T), 'stops with tips', len(out['S']), 'of', len(TIPS), 'legs with drive tips', len(out['W']), 'bytes', len(json.dumps(out, ensure_ascii=False)))
