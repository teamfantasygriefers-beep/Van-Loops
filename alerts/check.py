#!/usr/bin/env python3
"""Campsite availability alerts for the "Pick Your 2027 Loop" page.

  python3 check.py prepare FAV.json ALERTS.json OUTDIR
      FAV.json / ALERTS.json: lists of {"id": <doc id = user id>, "data": {...}, "version": n}
      (the favorites and alerts collections of the artifact's db). Writes OUTDIR/rg.js,
      OUTDIR/rc.js (run them in a Recreation.gov tab and a ReserveCalifornia tab) and
      OUTDIR/targets.json. Prints what to run.
  python3 check.py report OUTDIR RG_RESULT.txt RC_RESULT.txt FAV.json ALERTS.json
      Reads the text the two scripts left on the page, compares with what was already
      sent, and writes OUTDIR/out.json: {"emails": [...], "writes": [...], "status": {...}}.

Openings at a campground's preferred ("best") sites (watch.json "prefs") are headlined in the alert.
"""
import json, sys, os, datetime as dt, html

HERE = os.path.dirname(os.path.abspath(__file__))
WATCH = json.load(open(os.path.join(HERE, "..", "watch.json")))
CAMPS = {c["id"]: c for c in WATCH["camps"]}
TRIPS = WATCH["trips"]
NAMES = WATCH.get("names", {})
PREF = WATCH.get("prefs", {})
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
    elif x["kind"] in ("trip", "route"):
        legs = TRIPS.get(x.get("plan"), []) if x["kind"] == "trip" else [l for l in (x.get("legs") or []) if isinstance(l, dict)][:20]
        d, last = D(x["from"]), D(x["to"])
        k = 0
        while d <= last and k < MAX_STARTS:
            for j, l in enumerate(legs):
                ci = d + dt.timedelta(days=int(l.get("off") or 0))
                if ci < t0: continue
                for cid in (l.get("camps") or [])[:8]:
                    c = CAMPS.get(cid)
                    if c and c["kind"] in ("rg", "rc"):
                        yield cid, S(ci), int(l["n"]), "Stop %d, %s (trip starting %s)" % (j + 1, str(l.get("to", ""))[:60], nice(S(d)))
            d += dt.timedelta(days=1); k += 1

# Shared JS: N() normalizes a site label ('Site: 019', 'A050', 'Campsite #SC10' -> '19', 'A50', 'SC10'); num() is its number.
JS_HELPERS = r"""
const N = s => { let t = String(s).toUpperCase().trim().replace(/^.*#/, '').replace(/^SITE\s*:?\s*/, '').split(':')[0].replace(/[^A-Z0-9]/g, ''); const m = t.match(/^([A-Z]*)0*(\d+)([A-Z]*)$/); return m ? m[1] + m[2] + m[3] : t; };
const num = s => { const m = String(s).replace(/^.*#/, '').match(/(\d+)/); return m ? String(+m[1]) : ''; };
const add = (d, i) => new Date(new Date(d + 'T00:00:00Z').getTime() + i * 864e5).toISOString().slice(0, 10);
const done = (tag, n, out, errs) => { document.body.innerHTML = '<pre id="vlres"></pre>'; document.getElementById('vlres').textContent = tag + ' ' + n + ' checked\n' + out.join('\n') + (errs.length ? '\nERRORS ' + errs.join(' ') : '') + '\nEND'; };
"""

RG_JS = r"""
(async () => {
const T = __TARGETS__, PREF = __PREFS__;
""" + JS_HELPERS + r"""
const BAD = /GROUP|EQUESTRIAN|WALK|TENT ONLY|BOAT|HIKE|MANAGEMENT|CABIN|YURT|SHELTER|LOOKOUT/i;
const months = {}; for (const [cg, ci, n] of T) for (let i = 0; i < n; i++) (months[cg] = months[cg] || new Set()).add(add(ci, i).slice(0, 7));
const sites = {}, errs = [];
for (const cg in months) for (const m of months[cg]) {
  try { const r = await fetch(`/api/camps/availability/campground/${cg}/month?start_date=${m}-01T00%3A00%3A00.000Z`); if (!r.ok) { errs.push(cg + ':' + m + ':' + r.status); continue; }
    const j = await r.json(); for (const s of Object.values(j.campsites || {})) { if (BAD.test(s.campsite_type || '') || BAD.test(s.site || '')) continue; const A = sites[cg] = sites[cg] || {}; const a = A[s.campsite_id] = A[s.campsite_id] || { name: s.site, loop: s.loop || '', free: {} }; for (const [d, st] of Object.entries(s.availabilities || {})) if (st === 'Available') a.free[d.slice(0, 10)] = 1; }
  } catch (e) { errs.push(cg + ':' + m + ':ERR'); }
  await new Promise(r => setTimeout(r, 350));
}
const isPref = (cg, s) => (PREF['rg:' + cg] || []).some(g => g.s.includes(N(s.name)) || g.l.some(l => new RegExp('(^|\\W)' + l + '(\\W|$)', 'i').test(s.loop)));
const out = [];
for (const [cg, ci, n] of T) { let c = 0; const pref = [];
  for (const s of Object.values(sites[cg] || {})) { let ok = true; for (let i = 0; i < n; i++) if (!s.free[add(ci, i)]) { ok = false; break; } if (ok) { c++; if (isPref(cg, s)) pref.push(String(s.name).replace(/[|,]/g, ' ')); } }
  if (c) out.push(`${cg}|${ci}|${n}|${c}||${pref.slice(0, 12).join(',')}`); }
done('RGRESULT', T.length, out, errs);
})(); 'started'
"""

RC_JS = r"""
(async () => {
const T = __TARGETS__, PREF = __PREFS__;
""" + JS_HELPERS + r"""
const B = 'https://california-rdr.prod.cali.rd12.recreation-management.tylerapp.com/rdr/';
const BADF = /group|equestrian|horse|environmental|boat|cabin|hike|lottery/i, BADU = /tent|hike|group|cabin|equestrian|boat/i;
const mdY = d => { const [y, m, dd] = d.split('-'); return `${m}-${dd}-${y}`; };
const post = (p, b) => fetch(B + p, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(b) }).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });
const errs = [], out = [], parks = {};
for (const [pl, ci, n] of T) { const p = parks[pl] = parks[pl] || { from: ci, to: add(ci, n) }; if (ci < p.from) p.from = ci; if (add(ci, n) > p.to) p.to = add(ci, n); }
const units = {};
for (const pl in parks) {
  try {
    const j = await post('search/place', { PlaceId: +pl, StartDate: mdY(parks[pl].from), Nights: 1, CountNearby: false, IsADA: false, UnitCategoryId: 0, UnitTypesGroupIds: [], SleepingUnitId: 0, MinVehicleLength: 0, WebOnly: true, HighlightedPlaceId: 0, Latitude: 0, Longitude: 0, NearbyLimit: 100, NearbyOnlyAvailable: false, NearbyCountLimit: 10, Sort: 'Distance', CustomerId: '0', RefreshFavourites: true });
    for (const f of Object.values((j.SelectedPlace || {}).Facilities || {})) {
      if (BADF.test(f.Name || '')) continue;
      for (let s = parks[pl].from; s < parks[pl].to; s = add(s, 14)) {
        let e = add(s, 20); if (e > parks[pl].to) e = parks[pl].to;
        try { const g = await post('search/grid', { IsADA: false, MinVehicleLength: 0, UnitCategoryId: 0, StartDate: mdY(s), WebOnly: true, UnitTypesGroupIds: [], SleepingUnitId: 0, EndDate: mdY(e), UnitSort: 'orderby', InSeasonOnly: false, FacilityId: f.FacilityId, RestrictADA: false });
          for (const u of Object.values((g.Facility || {}).Units || {})) { if (BADU.test(u.Name || '')) continue; const k = pl + ':' + u.UnitId; const x = units[k] = units[k] || { pl, fac: f.FacilityId, facName: f.Name, name: u.Name, free: {} }; for (const sl of Object.values(u.Slices || {})) if (sl.IsFree && !sl.IsBlocked) x.free[String(sl.Date).slice(0, 10)] = 1; }
        } catch (e2) { errs.push(pl + ':' + f.FacilityId + ':' + s + ':' + e2.message); }
        await new Promise(r => setTimeout(r, 250));
      }
    }
  } catch (e) { errs.push(pl + ':place:' + e.message); }
}
const isPref = u => (PREF['rc:' + u.pl] || []).some(g => (!g.f.length || g.f.includes(u.fac)) && g.s.includes(num(u.name)));
for (const [pl, ci, n] of T) { let c = 0; const facs = new Set(), pref = [];
  for (const u of Object.values(units)) { if (u.pl != pl) continue; let ok = true; for (let i = 0; i < n; i++) if (!u.free[add(ci, i)]) { ok = false; break; } if (ok) { c++; facs.add(String(u.facName).replace(/[|;]/g, ' ')); if (isPref(u)) pref.push(String(u.name).replace(/^.*#/, '').replace(/[|,]/g, ' ')); } }
  if (c) out.push(`${pl}|${ci}|${n}|${c}|${[...facs].join('; ')}|${pref.slice(0, 12).join(',')}`); }
done('RCRESULT', T.length, out, errs);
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
        refs = {x[0] for x in tl}
        pref = {k: v for k, v in PREF.items() if k.startswith(name + ":") and int(k.split(":")[1]) in refs}
        open(os.path.join(outdir, name + ".js"), "w").write(
            js.replace("__TARGETS__", json.dumps(tl, separators=(",", ":"))).replace("__PREFS__", json.dumps(pref, separators=(",", ":"))))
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
            pref = [s.strip() for s in (p[5].split(",") if len(p) > 5 else []) if s.strip()]
            hits[(p[0], p[1], int(p[2]))] = (int(p[3]), p[4] if len(p) > 4 else "", pref)
    return hits, errs, done

def entry(c, ci, n, lab, cnt, fac, pref):
    co = S(D(ci) + dt.timedelta(days=n))
    src = "Recreation.gov" if c["kind"] == "rg" else "ReserveCalifornia"
    what = f"{cnt} site{'s' if cnt != 1 else ''} open" + (f" ({fac})" if fac else "")
    pw = (PREF.get(c["id"]) or [{}])[0].get("w", "")
    nights = f"{n} night{'s' if n != 1 else ''}, {nice(ci)} to {nice(co)}"
    h = (f"<li><b>{html.escape(c['name'])}</b> ({html.escape(c['stop'])}): {html.escape(nights)}"
         + ((f"<br><b>Preferred site{'s' if len(pref) > 1 else ''}: {html.escape(', '.join(pref))}</b>" + (f" <small>({html.escape(pw)})</small>" if pw else "")) if pref else "")
         + f"<br>{html.escape(what)}" + (f"<br><small>{html.escape(lab)}</small>" if lab else "")
         + f"<br><a href=\"{html.escape(c['url'])}\">Book on {src}</a></li>")
    t = ("★ PREFERRED SITE " + ", ".join(pref) + " · " if pref else "") + f"{c['name']} ({c['stop']}): {nights} · {what}" + (f" · {lab}" if lab else "") + " · " + c["url"]
    return h, t

def report(outdir, rg_path, rc_path, fav_path, alerts_path):
    tg = json.load(open(os.path.join(outdir, "targets.json")))
    favs = {d["id"]: d for d in json.load(open(fav_path))}
    alerts = {d["id"]: d for d in json.load(open(alerts_path))}
    rgh, rge, rgd = parse(rg_path, "RGRESULT")
    rch, rce, rcd = parse(rc_path, "RCRESULT")
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0, tzinfo=None).isoformat() + "Z"
    emails, writes = [], {}
    for uid, fdoc in favs.items():
        adoc = alerts.get(uid)
        aitems = dict(((adoc or {}).get("data") or {}).get("items") or {})
        changed = False
        for x in (fdoc.get("data") or {}).get("items", []):
            tl = tg["per"].get(uid + "/" + x["id"])
            if tl is None: continue
            pref_only = bool(x.get("prefOnly"))
            prev = set((aitems.get(x["id"]) or {}).get("sent") or [])
            cur, new = set(), []
            for cid, ci, n, lab in tl:
                c = CAMPS[cid]
                h = (rgh if c["kind"] == "rg" else rch).get((str(c["ref"]), ci, n))
                if not h: continue
                cnt, fac, pref = h
                k = f"{cid}|{ci}|{n}"
                if pref:
                    cur |= {k, k + "|P"}
                    if k + "|P" not in prev: new.append((c, ci, n, lab, cnt, fac, pref))
                elif not pref_only:
                    cur.add(k)
                    if k not in prev: new.append((c, ci, n, lab, cnt, fac, []))
            # keep keys whose site could not be checked this run (avoid re-alerting after an outage)
            if not rgd: cur |= {k for k in prev if k.startswith("rg:")}
            if not rcd: cur |= {k for k in prev if k.startswith("rc:")}
            rec = dict(aitems.get(x["id"]) or {})
            rec["checked"] = now
            rec["sent"] = sorted(cur)
            if new:
                new.sort(key=lambda t: (not t[6], t[1], t[0]["name"]))
                first = new[0]
                end = S(D(first[1]) + dt.timedelta(days=first[2]))
                np_ = sum(1 for t in new if t[6])
                if first[6]:
                    subj = f"★ Preferred site open: {first[0]['name']} site {first[6][0]}, {nice(first[1])}–{nice(end)}"
                else:
                    subj = f"Campsite open: {first[0]['name']}, {nice(first[1])}–{nice(end)}"
                if len(new) > 1: subj += f" (+{len(new) - 1} more)"
                rows_p, rows_o, text = [], [], []
                for t in new[:40]:
                    h, tt = entry(*t)
                    (rows_p if t[6] else rows_o).append(h); text.append(tt)
                more = f"<p>…and {len(new) - 40} more.</p>" if len(new) > 40 else ""
                what_w = NAMES.get(x.get("plan"), "your loop") if x["kind"] == "trip" else ("your route " + str(x.get("name") or "")[:60]).strip() if x["kind"] == "route" else CAMPS.get(x.get("camp"), {}).get("name", "your campground")
                body = ""
                if rows_p:
                    body += ("<div style=\"border:2px solid #b07a12;background:#fff4d6;border-radius:8px;padding:10px 14px;margin:0 0 12px\">"
                             "<p style=\"margin:0 0 4px;font-size:18px\"><b>★ A preferred site is available</b></p>"
                             f"<p style=\"margin:0 0 6px\">One of the sites campers rate best opened up for your watch on <b>{html.escape(what_w)}</b>.</p>"
                             f"<ul>{''.join(rows_p)}</ul></div>")
                    if rows_o: body += f"<p><b>Other open sites</b></p><ul>{''.join(rows_o)}</ul>"
                else:
                    body += f"<p>Sites just opened up for your watch on <b>{html.escape(what_w)}</b>.</p><ul>{''.join(rows_o)}</ul>"
                body += (f"{more}<p>Open sites go fast, so book soon. Availability was checked at {html.escape(now)} UTC and can change at any moment.</p>"
                         f"<p><a href=\"{PAGE}\">Manage your watches</a> (Favorites and alerts tab).</p>")
                lead = (f"★ A PREFERRED SITE IS AVAILABLE ({np_} opening{'s' if np_ != 1 else ''} at preferred sites)\n\n" if np_ else "Sites just opened up:\n\n")
                emails.append(dict(to=x["email"], subject=subj, htmlBody=body, body=lead + "\n".join(text) + f"\n\nManage your watches: {PAGE}"))
                rec["last"] = now
                rec["pref"] = bool(np_)
                rec["text"] = (f"★ Preferred site {first[6][0]} at {first[0]['name']}, {nice(first[1])}" if first[6]
                               else f"{len(new)} new opening{'s' if len(new) != 1 else ''}, first: {first[0]['name']} {nice(first[1])}")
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
