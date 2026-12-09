#!/usr/bin/env python3
"""Campsite availability alerts for the "Pick Your 2027 Loop" page.

  python3 check.py prepare FAV.json ALERTS.json OUTDIR
      FAV.json / ALERTS.json: lists of {"id": <doc id = user id>, "data": {...}, "version": n}
      (the favorites and alerts collections of the artifact's db). Writes OUTDIR/rg.js,
      OUTDIR/rc.js (run them in a Recreation.gov tab and a ReserveCalifornia tab) and
      OUTDIR/targets.json. Prints what to run.
  python3 check.py report OUTDIR RG_RESULT.txt RC_RESULT.txt
      Reads the text the two scripts left on the page, compares with what was already
      sent, and writes OUTDIR/out.json: {"emails": [...], "writes": [...]}.
"""
import json, sys, os, datetime as dt, html

HERE = os.path.dirname(os.path.abspath(__file__))
WATCH = json.load(open(os.path.join(HERE, "..", "watch.json")))
CAMPS = {c["id"]: c for c in WATCH["camps"]}
TRIPS = WATCH["trips"]
PAGE = "https://claude.ai/artifact/BwYihrsQnVFUw53YMnZ3XW"
MAX_STARTS = 61

def D(s): return dt.date.fromisoformat(s)
def S(d): return d.isoformat()
def nice(d): return D(d).strftime("%a %b %-d")

def today():
    return (dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) - dt.timedelta(hours=8)).date()

def item_targets(x, t0):
    """Yield (camp_id, checkin, nights, label) for one watch item."""
    if x.get("on") is False or D(x["to"]) < t0: return
    if x["kind"] == "camp":
        c = CAMPS.get(x["camp"])
        if not c or c["kind"] not in ("rg", "rc"): return
        n = int(x.get("n") or 1)
        d, last = max(D(x["from"]), t0), D(x["to"]) - dt.timedelta(days=n)
        k = 0
        while d <= last and k < MAX_STARTS:
            yield c["id"], S(d), n, None; d += dt.timedelta(days=1); k += 1
    elif x["kind"] == "trip":
        legs = TRIPS.get(x["plan"], [])
        d, last = D(x["from"]), D(x["to"])
        k = 0
        while d <= last and k < MAX_STARTS:
            for j, l in enumerate(legs):
                ci = d + dt.timedelta(days=l["off"])
                if ci < t0: continue
                for cid in l["camps"]:
                    c = CAMPS.get(cid)
                    if c and c["kind"] in ("rg", "rc"):
                        yield cid, S(ci), l["n"], "Stop %d, %s (trip starting %s)" % (j + 1, l["to"], nice(S(d)))
            d += dt.timedelta(days=1); k += 1

RG_JS = r"""
(async () => {
const T = __TARGETS__;
const BAD = /GROUP|EQUESTRIAN|WALK|TENT ONLY|BOAT|HIKE|MANAGEMENT|CABIN|YURT|SHELTER|LOOKOUT/i;
const months = {}; for (const [cg, ci, n] of T) { const a = new Date(ci + 'T00:00:00Z'); for (let i = 0; i < n; i++) { const d = new Date(a.getTime() + i * 864e5); (months[cg] = months[cg] || new Set()).add(d.toISOString().slice(0, 7)); } }
const avail = {}, errs = [];
for (const cg in months) for (const m of months[cg]) {
  try { const r = await fetch(`/api/camps/availability/campground/${cg}/month?start_date=${m}-01T00%3A00%3A00.000Z`); if (!r.ok) { errs.push(cg + ':' + m + ':' + r.status); continue; }
    const j = await r.json(); for (const s of Object.values(j.campsites || {})) { if (BAD.test(s.campsite_type || '')) continue; const A = avail[cg] = avail[cg] || {}; const a = A[s.campsite_id] = A[s.campsite_id] || {}; for (const [d, st] of Object.entries(s.availabilities || {})) if (st === 'Available') a[d.slice(0, 10)] = 1; }
  } catch (e) { errs.push(cg + ':' + m + ':ERR'); }
  await new Promise(r => setTimeout(r, 350));
}
const out = [];
for (const [cg, ci, n] of T) { let c = 0; const a = new Date(ci + 'T00:00:00Z');
  for (const site of Object.values(avail[cg] || {})) { let ok = true; for (let i = 0; i < n; i++) if (!site[new Date(a.getTime() + i * 864e5).toISOString().slice(0, 10)]) { ok = false; break; } if (ok) c++; }
  if (c) out.push(`${cg}|${ci}|${n}|${c}`); }
document.body.innerHTML = '<pre id="vlres"></pre>';
document.getElementById('vlres').textContent = 'RGRESULT ' + T.length + ' checked\n' + out.join('\n') + (errs.length ? '\nERRORS ' + errs.join(' ') : '') + '\nEND';
})(); 'started'
"""

RC_JS = r"""
(async () => {
const T = __TARGETS__;
const B = 'https://california-rdr.prod.cali.rd12.recreation-management.tylerapp.com/rdr/';
const out = [], errs = [];
const one = async ([pl, ci, n]) => {
  const [y, m, d] = ci.split('-');
  try { const r = await fetch(B + 'search/place', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ PlaceId: pl, StartDate: `${m}-${d}-${y}`, Nights: n, CountNearby: false, IsADA: false, UnitCategoryId: 0, UnitTypesGroupIds: [], SleepingUnitId: 0, MinVehicleLength: 0, WebOnly: true, HighlightedPlaceId: 0, Latitude: 0, Longitude: 0, NearbyLimit: 100, NearbyOnlyAvailable: false, NearbyCountLimit: 10, Sort: 'Distance', CustomerId: '0', RefreshFavourites: true }) });
    if (!r.ok) { errs.push(pl + ':' + ci + ':' + r.status); return; }
    const j = await r.json(); const f = Object.values((j.SelectedPlace || {}).Facilities || {}).filter(x => x.Available && !/group|equestrian|hike|boat|cabin|yurt/i.test(x.Name || ''));
    if (f.length) out.push(`${pl}|${ci}|${n}|${f.length}|${f.map(x => (x.Name || '').replace(/[|\n]/g, ' ')).join('; ')}`);
  } catch (e) { errs.push(pl + ':' + ci + ':ERR'); }
};
for (let i = 0; i < T.length; i += 4) { await Promise.all(T.slice(i, i + 4).map(one)); await new Promise(r => setTimeout(r, 300)); }
document.body.innerHTML = '<pre id="vlres"></pre>';
document.getElementById('vlres').textContent = 'RCRESULT ' + T.length + ' checked\n' + out.join('\n') + (errs.length ? '\nERRORS ' + errs.join(' ') : '') + '\nEND';
})(); 'started'
"""

def prepare(fav_path, alerts_path, outdir):
    favs = json.load(open(fav_path))
    t0 = today()
    rg, rc, per = set(), set(), {}
    for doc in favs:
        uid = doc["id"]
        for x in (doc.get("data") or {}).get("items", []):
            for cid, ci, n, lab in item_targets(x, t0):
                c = CAMPS[cid]
                (rg if c["kind"] == "rg" else rc).add((c["ref"], ci, n))
                per.setdefault(uid + "/" + x["id"], []).append([cid, ci, n, lab])
    os.makedirs(outdir, exist_ok=True)
    json.dump(dict(per=per, today=S(t0)), open(os.path.join(outdir, "targets.json"), "w"))
    for name, js, t in (("rg", RG_JS, rg), ("rc", RC_JS, rc)):
        tl = sorted([list(x) for x in t])
        open(os.path.join(outdir, name + ".js"), "w").write(js.replace("__TARGETS__", json.dumps(tl, separators=(",", ":"))))
        print(f"{name}: {len(tl)} checks -> {os.path.join(outdir, name + '.js')}" if tl else f"{name}: nothing to check (skip this site)")

def parse(path, tag):
    hits, errs, done = {}, "", False
    if not path or not os.path.exists(path): return hits, "no result", False
    for line in open(path).read().splitlines():
        line = line.strip()
        if line.startswith(tag): done = True; continue
        if line.startswith("ERRORS"): errs = line; continue
        if line == "END" or not line: continue
        p = line.split("|")
        if len(p) >= 4:
            hits[(p[0], p[1], int(p[2]))] = (int(p[3]), p[4] if len(p) > 4 else "")
    return hits, errs, done

def report(outdir, rg_path, rc_path, fav_path, alerts_path):
    tg = json.load(open(os.path.join(outdir, "targets.json")))
    favs = {d["id"]: d for d in json.load(open(fav_path))}
    alerts = {d["id"]: d for d in json.load(open(alerts_path))}
    rgh, rge, rgd = parse(rg_path, "RGRESULT")
    rch, rce, rcd = parse(rc_path, "RCRESULT")
    now = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None).replace(microsecond=0).isoformat() + "Z"
    emails, writes = [], {}
    for uid, fdoc in favs.items():
        adoc = alerts.get(uid)
        aitems = dict(((adoc or {}).get("data") or {}).get("items") or {})
        changed = False
        for x in (fdoc.get("data") or {}).get("items", []):
            key = uid + "/" + x["id"]
            tl = tg["per"].get(key)
            if tl is None: continue
            prev = set((aitems.get(x["id"]) or {}).get("sent") or [])
            cur, new = set(), []
            for cid, ci, n, lab in tl:
                c = CAMPS[cid]
                h = (rgh if c["kind"] == "rg" else rch).get((str(c["ref"]), ci, n))
                if not h: continue
                k = f"{cid}|{ci}|{n}"
                cur.add(k)
                if k not in prev: new.append((c, ci, n, lab, h))
            # keep keys whose site could not be checked this run (avoid re-alerting after an outage)
            if not rgd: cur |= {k for k in prev if k.startswith("rg:")}
            if not rcd: cur |= {k for k in prev if k.startswith("rc:")}
            rec = dict(aitems.get(x["id"]) or {})
            rec["checked"] = now
            rec["sent"] = sorted(cur)
            if new:
                new.sort(key=lambda t: (t[1], t[0]["name"]))
                first = new[0]
                end = S(D(first[1]) + dt.timedelta(days=first[2]))
                subj = f"Campsite open: {first[0]['name']}, {nice(first[1])}–{nice(end)}" + (f" (+{len(new) - 1} more)" if len(new) > 1 else "")
                rows, text = [], []
                for c, ci, n, lab, (cnt, fac) in new[:40]:
                    co = S(D(ci) + dt.timedelta(days=n))
                    what = f"{cnt} site{'s' if cnt != 1 else ''}" if c["kind"] == "rg" else (f"open in {fac}" if fac else "open")
                    line = f"{c['name']} ({c['stop']}): {what} for {n} night{'s' if n != 1 else ''}, {nice(ci)} to {nice(co)}" + (f" · {lab}" if lab else "")
                    text.append(line + " · " + c["url"])
                    rows.append(f"<li><b>{html.escape(c['name'])}</b> ({html.escape(c['stop'])}): {html.escape(what)} for {n} night{'s' if n != 1 else ''}, {html.escape(nice(ci))} to {html.escape(nice(co))}"
                                + (f"<br><small>{html.escape(lab)}</small>" if lab else "") + f"<br><a href=\"{html.escape(c['url'])}\">Book on {'Recreation.gov' if c['kind'] == 'rg' else 'ReserveCalifornia'}</a></li>")
                more = f"<p>…and {len(new) - 40} more.</p>" if len(new) > 40 else ""
                what = f"Plan {x['plan']}" if x["kind"] == "trip" else CAMPS.get(x.get("camp"), {}).get("name", "your campground")
                body = (f"<p>Good news: sites just opened up for your watch on <b>{html.escape(what)}</b>.</p><ul>{''.join(rows)}</ul>{more}"
                        f"<p>Open sites go fast, so book soon. Availability was checked at {html.escape(now)} UTC and can change at any moment.</p>"
                        f"<p><a href=\"{PAGE}\">Manage your watches</a> (Favorites and alerts tab).</p>")
                emails.append(dict(to=x["email"], subject=subj, htmlBody=body, body="Sites just opened up:\n" + "\n".join(text) + f"\n\nManage your watches: {PAGE}"))
                rec["last"] = now
                rec["text"] = f"{len(new)} new opening{'s' if len(new) != 1 else ''}, first: {first[0]['name']} {nice(first[1])}"
            aitems[x["id"]] = rec
            changed = True
        if changed:
            writes[uid] = dict(path=f"alerts/{uid}", version=(adoc or {}).get("version"), data={"items": aitems, "updated": now})
    out = dict(emails=emails, writes=list(writes.values()), status=dict(rg_done=rgd, rc_done=rcd, rg_errors=rge, rc_errors=rce, rg_hits=len(rgh), rc_hits=len(rch)))
    json.dump(out, open(os.path.join(outdir, "out.json"), "w"), indent=1)
    print(json.dumps(out["status"]), f"emails={len(emails)} writes={len(writes)}")

if __name__ == "__main__":
    if sys.argv[1] == "prepare": prepare(*sys.argv[2:5])
    elif sys.argv[1] == "report": report(*sys.argv[2:7])
