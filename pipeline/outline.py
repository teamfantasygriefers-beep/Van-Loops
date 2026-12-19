import json, math
V = json.load(open('van_specs.json'))
def outline(m, roof, stretch=True):
    s = V[m]; rf = s['roofs'][roof]
    up = s['rear'] + list(reversed(rf)) + s['front']
    bot = list(s['bottom'])
    for wx in sorted(s['wheels'], reverse=True):
        r, tr = s['arch'], s['tire']
        yb = s['rocker']; a = math.asin(max(-1, min(1, (tr - yb) / r)))
        # remove bottom points inside the opening, insert the arc (front side first, since bottom runs front -> rear)
        th = [(-a) + (math.pi + 2 * a) * i / 18 for i in range(19)]
        arc = [[wx + r * math.cos(t), tr + r * math.sin(t)] for t in th]
        out = []; done = False
        for p in bot:
            if wx - r < p[0] < wx + r: 
                if not done: out += arc; done = True
                continue
            if not done and p[0] < wx - r: out += arc; done = True
            out.append(p)
        bot = out
    return up + bot
if __name__ == '__main__':
    o = {k: outline(*k.split('-')) for k in ['transit-mid','transit-low','transit-high','sprinter-std','sprinter-high','promaster-low','promaster-high']}
    print({k: len(v) for k, v in o.items()})
    json.dump({k: [[round(x,1), round(y,1)] for x, y in v] for k, v in o.items()}, open('/tmp/outlines.json','w'))
