"""Geocode data/overland_src.json with Nominatim -> data/overland.json.
Cached in data/overland_geo.json (keyed by geocode_query) so reruns only look up new items.
Nominatim policy: <=1 req/s, identifying User-Agent."""
import json, os, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'data', 'overland_src.json')
GEO = os.path.join(ROOT, 'data', 'overland_geo.json')
OUT = os.path.join(ROOT, 'data', 'overland.json')
UA = 'LoopsTripPlanner/1.0 (https://teamfantasygriefers-beep.github.io/Van-Loops/; overland layer)'
# rough state centers for the approximate fallback
CENTER = {'CA': (-119.4, 37.2), 'OR': (-120.6, 43.9), 'WA': (-120.5, 47.4), 'NV': (-116.9, 39.3),
          'AZ': (-111.7, 34.3), 'NM': (-106.1, 34.4), 'UT': (-111.7, 39.3), 'CO': (-105.5, 39.0),
          'MT': (-109.6, 47.0), 'ID': (-114.6, 44.4), 'WY': (-107.5, 43.0), 'TX': (-99.3, 31.5),
          'OK': (-97.5, 35.6), 'AR': (-92.4, 34.9), 'GA': (-83.4, 32.7), 'TN': (-86.3, 35.9),
          'NC': (-79.4, 35.6), 'VA': (-78.8, 37.5), 'MI': (-85.4, 44.3), 'ME': (-69.2, 45.4),
          'NH': (-71.6, 43.7), 'AK': (-150.0, 64.0), 'YT': (-135.0, 63.6),
          'BC': (-125.0, 54.0), 'KY': (-84.9, 37.5), 'PA': (-77.6, 40.9), 'WV': (-80.6, 38.6), 'SD': (-100.2, 44.4), 'FL': (-81.7, 28.6)}
last = [0.0]
def get(params):
    wait = 1.1 - (time.time() - last[0])
    if wait > 0: time.sleep(wait)
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en'})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                last[0] = time.time()
                return json.load(r)
        except Exception as e:
            last[0] = time.time()
            print('  retry', attempt, e, flush=True); time.sleep(5 * (attempt + 1))
    return None
def in_state(hit, st):
    a = hit.get('address') or {}
    code = a.get('ISO3166-2-lvl4', '') or a.get('ISO3166-2-lvl3', '')
    return code.endswith('-' + st)
def simplify(coords, n=300):
    if len(coords) <= n: return coords
    step = len(coords) / n
    keep = [coords[int(i * step)] for i in range(n)] + [coords[-1]]
    return keep
def geom_of(hit):
    g = hit.get('geojson') or {}
    if g.get('type') == 'LineString':
        return [simplify([[round(x, 4), round(y, 4)] for x, y in g['coordinates']])]
    if g.get('type') == 'MultiLineString':
        parts = [[[round(x, 4), round(y, 4)] for x, y in p] for p in g['coordinates']]
        tot = sum(len(p) for p in parts) or 1
        return [simplify(p, max(2, int(300 * len(p) / tot))) for p in parts][:40]
    return None
def km(a, b, c, d):
    import math
    x = (c - a) * math.cos(math.radians((b + d) / 2)); y = d - b
    return 111.2 * math.hypot(x, y)
def key(it):
    return it['geocode_query'] + ('@%.2f,%.2f' % tuple(it['near']) if it.get('near') else '')
def lookup(it):
    st = it['region']; q = it['geocode_query']; near = it.get('near')
    cc = 'ca' if st == 'YT' else 'us'
    parts = [p.strip() for p in q.split(',')]
    base = {'format': 'jsonv2', 'limit': 5, 'addressdetails': 1, 'countrycodes': cc,
            'polygon_geojson': 1 if it['kind'] == 'route' else 0, 'polygon_threshold': 0.001}
    tries = []
    if q.strip() == '-' and near:  # '-' = use the curated coordinates as-is
        return {'lon': near[0], 'lat': near[1], 'approx': False, 'how': 'curated', 'match': '', 'osm': '', 'geom': None, 'q': q}
    if near:
        vb = '%f,%f,%f,%f' % (near[0] - 0.45, near[1] + 0.45, near[0] + 0.45, near[1] - 0.45)
        tries.append(dict(base, q=parts[0], viewbox=vb, bounded=1))
        if len(parts) > 1: tries.append(dict(base, q=q, viewbox=vb, bounded=1))
    else:
        tries.append(dict(base, q=q))
        if len(parts) > 2: tries.append(dict(base, q=parts[0] + ', ' + parts[-1]))
    for t in tries:
        res = get(t)
        if res is None: return None  # network failure: don't cache
        for h in res:
            lon, lat = float(h['lon']), float(h['lat'])
            if not in_state(h, st) and not near: continue
            if near and km(near[0], near[1], lon, lat) > 60: continue
            return {'lon': round(lon, 4), 'lat': round(lat, 4), 'approx': False, 'how': 'nominatim',
                    'match': h.get('display_name', '')[:140], 'osm': (h.get('osm_type') or '')[:1] + str(h.get('osm_id') or ''),
                    'geom': geom_of(h) if it['kind'] == 'route' else None, 'q': t['q']}
    if near:  # curated coordinates (hand-checked against maps), no line geometry
        return {'lon': near[0], 'lat': near[1], 'approx': False, 'how': 'curated', 'match': '', 'osm': '', 'geom': None, 'q': q}
    lon, lat = CENTER.get(st, (-98.5, 39.8))
    return {'lon': lon, 'lat': lat, 'approx': True, 'how': 'state', 'match': '', 'osm': '', 'geom': None, 'q': q}
def main():
    src = json.load(open(SRC))
    geo = json.load(open(GEO)) if os.path.exists(GEO) else {}
    force = '--retry-approx' in sys.argv
    new = 0
    for it in src:
        k = key(it)
        if k in geo and not (force and geo[k].get('approx')): continue
        r = lookup(it)
        if r is None: print('FAILED', k); continue
        geo[k] = r; new += 1
        print(('~ ' if r['approx'] else 'ok ') + it['name'], r['lon'], r['lat'], r['match'][:70], flush=True)
        if new % 20 == 0: json.dump(geo, open(GEO, 'w'), indent=0)
    json.dump(geo, open(GEO, 'w'), indent=0)
    out = []
    for it in src:
        g = geo.get(key(it))
        if not g: continue
        o = {k: it[k] for k in ('id', 'name', 'kind', 'tag', 'region', 'notes', 'sources')}
        o.update(lon=g['lon'], lat=g['lat'], approx=g['approx'])
        if g.get('geom'): o['geom'] = g['geom']
        out.append(o)
    json.dump(out, open(OUT, 'w'), separators=(',', ':'), ensure_ascii=False)
    ok = sum(1 for o in out if not o['approx'])
    print(f'{len(out)} items, {ok} exact, {len(out) - ok} approximate, {new} looked up')
if __name__ == '__main__': main()
