// ---------- Build a route ----------
const RB = D.RB, RBA = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_';
const RDEC = {}; for (let i = 0; i < 64; i++) RDEC[RBA[i]] = i;
const NS = RB.names.length, PACE = 1.15, MAXH = 420, MAXSTOPS = 14;
const mat = (i, j) => { const o = (i * NS + j) * 4, s = RB.m; return [RDEC[s[o]] * 64 + RDEC[s[o + 1]], RDEC[s[o + 2]] * 64 + RDEC[s[o + 3]]]; };
const dmin = (i, j) => mat(i, j)[0] * PACE, dmi = (i, j) => mat(i, j)[1];
const KX = Math.cos(38.5 * Math.PI / 180), pxy = (lo, la) => [(lo + 124.7) * KX * 100, (42.2 - la) * 100];
const SXY = RB.ll.map(p => pxy(p[0], p[1]));
const STOPI = Object.fromEntries(RB.names.map((n, i) => [n, i]));
const PATHS = D.paths && D.paths.length ? D.paths : (RB.paths || []);
const LIVE = {}, TRIED = {};
let R = { camps: [], mine: [], nights: {}, loop: true, order: 'best', start: '', area: 'all' }, rbForm = false, rbCopy = '', rbMsg = '';
try { const s = JSON.parse(localStorage.getItem('vl_route') || '{}'); if (s && typeof s === 'object') Object.assign(R, s); } catch (e) {}
R.camps = (Array.isArray(R.camps) ? R.camps : []).filter(id => CAMP[id] && STOPI[CAMP[id].stop] != null);
const stopOf = id => STOPI[CAMP[id].stop];
function syncMine() {
  const want = [...new Set(R.camps.map(stopOf))];
  R.mine = (Array.isArray(R.mine) ? R.mine : []).filter(s => want.includes(s));
  want.forEach(s => { if (!R.mine.includes(s)) R.mine.push(s); });
}
syncMine();
const saveR = () => { try { localStorage.setItem('vl_route', JSON.stringify(R)); } catch (e) {} };
const nightsAt = s => Math.max(1, Math.min(14, +R.nights[s] || 2));
const legCost = (a, b) => { const m = dmin(a, b); return m + Math.max(0, m - MAXH) * 3; };
function seqCost(q, loop) { let t = 0, p = 0; for (const s of q) { t += legCost(p, s); p = s; } return t + (loop && q.length ? legCost(p, 0) : 0); }
function bestOrder(st, loop) {
  const n = st.length; if (n < 2) return st.slice();
  if (n <= 11) {
    const F = 1 << n, dp = new Float64Array(F * n).fill(Infinity), par = new Int8Array(F * n).fill(-1);
    for (let j = 0; j < n; j++) dp[(1 << j) * n + j] = legCost(0, st[j]);
    for (let m = 1; m < F; m++) for (let j = 0; j < n; j++) {
      const v = dp[m * n + j]; if (v === Infinity || !(m & (1 << j))) continue;
      for (let k = 0; k < n; k++) { if (m & (1 << k)) continue; const nm = m | (1 << k), c = v + legCost(st[j], st[k]); if (c < dp[nm * n + k]) { dp[nm * n + k] = c; par[nm * n + k] = j; } }
    }
    let bj = 0, bc = Infinity; const full = F - 1;
    for (let j = 0; j < n; j++) { const c = dp[full * n + j] + (loop ? legCost(st[j], 0) : 0); if (c < bc) { bc = c; bj = j; } }
    const out = []; let m = full, j = bj;
    while (j >= 0) { out.push(st[j]); const pj = par[m * n + j]; m ^= 1 << j; j = pj; }
    return out.reverse();
  }
  let left = st.slice(), q = [], p = 0;
  while (left.length) { left.sort((a, b) => legCost(p, a) - legCost(p, b)); p = left.shift(); q.push(p); }
  for (let imp = true; imp;) {
    imp = false;
    for (let i = 0; i < n - 1; i++) for (let k = i + 1; k < n; k++) {
      const t = q.slice(0, i).concat(q.slice(i, k + 1).reverse(), q.slice(k + 1));
      if (seqCost(t, loop) + 1e-6 < seqCost(q, loop)) { q = t; imp = true; }
    }
  }
  return q;
}
function plan() {
  const seq = R.order === 'best' ? bestOrder(R.mine.slice(), R.loop) : R.mine.slice();
  const stops = []; let off = 0, prev = 0;
  for (const s of seq) {
    const n = nightsAt(s);
    stops.push({ s, off, n, from: prev, m: dmin(prev, s), mi: dmi(prev, s), camps: R.camps.filter(id => stopOf(id) === s) });
    off += n; prev = s;
  }
  const back = R.loop && seq.length ? { from: prev, m: dmin(prev, 0), mi: dmi(prev, 0) } : null;
  return { seq, stops, back, nights: off };
}
const hrs = m => m < 55 ? `${Math.max(5, Math.round(m / 5) * 5)} min` : `${(Math.round(m / 6) / 10).toFixed(1)} hr`;
const sName = i => i === 0 ? 'Home' : RB.names[i];
const gll = i => `${RB.ll[i][1]},${RB.ll[i][0]}`;
const gdir = (a, b) => `https://www.google.com/maps/dir/?api=1&origin=${gll(a)}&destination=${gll(b)}&travelmode=driving`;
function gwhole(pts) {
  const out = [];
  for (let i = 0; i < pts.length - 1; i += 9) {
    const c = pts.slice(i, i + 10); if (c.length < 2) break;
    const w = c.slice(1, -1).map(gll).join('|');
    out.push(`https://www.google.com/maps/dir/?api=1&origin=${gll(c[0])}&destination=${gll(c[c.length - 1])}${w ? '&waypoints=' + encodeURIComponent(w) : ''}&travelmode=driving`);
  }
  return out;
}
const dayDate = d => R.start ? new Date(addDays(R.start, d) + 'T12:00:00Z').toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', timeZone: 'UTC' }) : '';
function geoFor(a, b) {
  const f = RB.geo[a + ',' + b], r = RB.geo[b + ',' + a], g = (k, rev) => { const p = D.plans[k[0]]; let pts = p.legsGeo ? p.legsGeo[k[1]] : (p.legsLL[k[1]] || []).map(c => pxy(c[0], c[1])); return rev ? pts.slice().reverse() : pts; };
  if (f) return g(f, false); if (r) return g(r, true);
  return LIVE[a + ',' + b] || (LIVE[b + ',' + a] ? LIVE[b + ',' + a].slice().reverse() : null);
}
function fetchLive(pairs) {
  if (!RB.live) return;
  pairs.filter(([a, b]) => !TRIED[a + ',' + b] && !geoFor(a, b)).slice(0, 12).forEach(([a, b]) => {
    TRIED[a + ',' + b] = 1;
    fetch(`https://router.project-osrm.org/route/v1/driving/${RB.ll[a][0]},${RB.ll[a][1]};${RB.ll[b][0]},${RB.ll[b][1]}?overview=simplified&geometries=geojson`)
      .then(r => r.json()).then(j => { const c = j && j.routes && j.routes[0] && j.routes[0].geometry.coordinates; if (c) { LIVE[a + ',' + b] = c.map(p => pxy(p[0], p[1])); if (view === 'route') drawMapOnly(); } }).catch(() => {});
  });
}
function mapSvg(P) {
  const pts = [0, ...P.seq], legs = [];
  for (let i = 0; i < pts.length - 1; i++) legs.push([pts[i], pts[i + 1]]);
  if (P.back) legs.push([pts[pts.length - 1], 0]);
  const geo = legs.map(([a, b]) => ({ a, b, g: geoFor(a, b), long: dmin(a, b) > MAXH }));
  fetchLive(legs);
  let xs = [], ys = [];
  const addp = p => { xs.push(p[0]); ys.push(p[1]); };
  if (P.seq.length) { pts.forEach(i => addp(SXY[i])); geo.forEach(o => o.g && o.g.forEach(addp)); } else SXY.forEach(addp);
  let x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  let w = Math.max(x1 - x0, 60), h = Math.max(y1 - y0, 60);
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  if (w / h < 1.25) w = h * 1.25; if (h / w < 0.62) h = w * 0.62;
  w *= 1.22; h *= 1.22; x0 = cx - w / 2; y0 = cy - h / 2;
  const k = w / 700, inS = new Set(P.seq);
  let s = `<svg class="rbmap" id="rbMap" viewBox="${x0.toFixed(1)} ${y0.toFixed(1)} ${w.toFixed(1)} ${h.toFixed(1)}" role="img" aria-label="Map of your route">`;
  s += PATHS.map(p => `<path class="st" d="${p.d}" stroke-width="${(1.1 * k).toFixed(2)}"/>`).join('');
  RB.names.forEach((n, i) => { if (i && !inS.has(i)) s += `<circle class="cand" data-rbstop="${i}" cx="${SXY[i][0].toFixed(1)}" cy="${SXY[i][1].toFixed(1)}" r="${(4 * k).toFixed(2)}"><title>${esc(n)}: click to add</title></circle>`; });
  geo.forEach(o => {
    const g = o.g || [SXY[o.a], SXY[o.b]];
    s += `<polyline class="seg${o.g ? '' : ' ap'}${o.long ? ' long' : ''}" stroke-width="${(3 * k).toFixed(2)}" ${o.g ? '' : `stroke-dasharray="${(5 * k).toFixed(1)} ${(5 * k).toFixed(1)}"`} points="${g.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}"/>`;
  });
  const hm = SXY[0];
  s += `<rect class="hm" x="${(hm[0] - 7 * k).toFixed(1)}" y="${(hm[1] - 7 * k).toFixed(1)}" width="${(14 * k).toFixed(1)}" height="${(14 * k).toFixed(1)}" rx="${(3 * k).toFixed(1)}" stroke-width="${(1.5 * k).toFixed(2)}"/><text class="pn" x="${hm[0].toFixed(1)}" y="${hm[1].toFixed(1)}" font-size="${(9 * k).toFixed(1)}">H</text>`;
  P.stops.forEach((o, j) => {
    const p = SXY[o.s];
    s += `<circle class="pin" data-rbstop="${o.s}" cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="${(9 * k).toFixed(2)}" stroke-width="${(1.5 * k).toFixed(2)}"><title>${esc(RB.names[o.s])}: click to remove</title></circle><text class="pn" x="${p[0].toFixed(1)}" y="${p[1].toFixed(1)}" font-size="${(10 * k).toFixed(1)}">${j + 1}</text>`;
    s += `<text class="lb" x="${(p[0] + 12 * k).toFixed(1)}" y="${(p[1] + 4 * k).toFixed(1)}" font-size="${(12 * k).toFixed(1)}" stroke-width="${(3 * k).toFixed(1)}">${esc(RB.names[o.s])}</text>`;
  });
  return s + '</svg>';
}
function drawMapOnly() { const m = document.getElementById('rbMap'); if (m) m.outerHTML = mapSvg(plan()); }
function routeText(P) {
  const L = [`Van route from home: ${P.stops.length} stop${P.stops.length > 1 ? 's' : ''}, ${P.nights} nights${R.start ? ', starting ' + dayDate(0) : ''}`, ''];
  P.stops.forEach((o, j) => {
    L.push(`Drive ${sName(o.from)} → ${RB.names[o.s]}: about ${hrs(o.m)}, ${o.mi} mi${o.m > MAXH ? ' (over 7 hours)' : ''}`);
    L.push(`Stop ${j + 1}: ${RB.names[o.s]}, ${o.n} night${o.n > 1 ? 's' : ''} (day ${o.off + 1}${R.start ? ', ' + dayDate(o.off) : ''})`);
    o.camps.forEach(id => { const c = CAMP[id]; L.push(`  • ${c.name}: ${c.url}${c.best ? ' · best sites ' + c.best[0].sites : ''}`); });
  });
  if (P.back) L.push(`Drive ${RB.names[P.back.from]} → Home: about ${hrs(P.back.m)}, ${P.back.mi} mi`);
  return L.join('\n');
}
function routeForm(P) {
  const f = R.start && R.start >= today() ? R.start : addDays(today(), 60);
  const nm = 'My route: ' + P.stops.map(o => RB.names[o.s]).join(' → ');
  return `<form class="wform" id="rbForm">
    <label style="grid-column:1/-1">Name<input name="name" maxlength="90" value="${esc(nm.slice(0, 90))}" required></label>
    <label>Earliest start date<input type="date" name="from" min="${today()}" value="${f}" required></label>
    <label>Latest start date<input type="date" name="to" min="${today()}" value="${addDays(f, 14)}" required></label>
    <label>Email the alert to<input type="email" name="email" value="${esc(email0)}" placeholder="you@example.com" required></label>
    <label class="chk"><input type="checkbox" name="prefOnly"> Only email me for the ★ best sites</label>
    <div class="act"><button class="go" type="submit">Save to favorites</button><button type="button" data-rbcancel>Cancel</button></div>
    <p class="msg">Each stop is checked for its own nights, for every start day in the window. The watch shows up in ★ Favorites and alerts.</p></form>`;
}
function drawRoute() {
  const keep = vRoute.querySelector('.rblist'), top = keep ? keep.scrollTop : 0;
  const P = plan(), list = D.camps.filter(c => STOPI[c.stop] != null && (R.area === 'all' || c.area === R.area));
  let h = `<h2>Build a route</h2><p class="lead">Tick the campgrounds you want, or click dots on the map. The planner puts the stops in the shortest driving order from home, adds the nights and drive times, and flags any day over 7 hours behind the wheel. Your picks are saved in this browser.</p>`;
  h += `<div class="rbwrap"><div class="rbpick"><label style="font-size:13px;font-weight:700">Start from one of the loops<select id="rbFrom"><option value="">Choose a loop to copy…</option>${D.plans.map(p => `<option value="${esc(p.key)}">Plan ${esc(p.key)} · ${esc(p.name)}</option>`).join('')}</select></label>`;
  h += `<div class="afilt" role="group" aria-label="Filter by area"><button data-rbarea="all" aria-pressed="${R.area === 'all'}">All</button>${D.areas.map(a => `<button data-rbarea="${esc(a)}" aria-pressed="${R.area === a}">${esc(a)}</button>`).join('')}</div><div class="rblist">`;
  let last = '';
  for (const c of list) {
    if (c.area !== last) { h += `<div class="carea">${esc(c.area)}</div>`; last = c.area; }
    h += `<label class="rbc"><input type="checkbox" data-rbcamp="${esc(c.id)}"${R.camps.includes(c.id) ? ' checked' : ''}><span><b>${esc(c.name)}</b><small>${esc(c.stop)} · ${esc(srcName(c))}${c.best ? ' · ★' : ''}</small></span></label>`;
  }
  h += `</div></div><div class="rbout">`;
  h += `<div class="rbopts"><span class="seg" role="group" aria-label="Stop order"><button data-rborder="best" aria-pressed="${R.order === 'best'}">Best order</button><button data-rborder="mine" aria-pressed="${R.order === 'mine'}">My order</button></span>
    <label><input type="checkbox" id="rbLoop"${R.loop ? ' checked' : ''}> Drive back home at the end</label>
    <label>Start date <input type="date" id="rbStart" value="${esc(R.start || '')}"></label>
    ${R.camps.length ? '<button class="lnk" data-rbclear>Clear all</button>' : ''}</div>`;
  h += mapSvg(P);
  h += `<div class="rbkey">Solid lines follow the real roads of a loop leg; dashed lines are straight-line stand-ins for legs no loop drives${RB.live ? ' (real roads load in a moment)' : ''}. Red means more than 7 hours. Drive times are van-pace estimates without stops.</div>`;
  if (rbMsg) h += `<div class="notice">${esc(rbMsg)}</div>`;
  if (!P.stops.length) h += `<div class="rbempty">Nothing picked yet. Tick a few campgrounds on the left, click dots on the map, or copy one of the loops to tweak it.</div>`;
  else {
    const legs = P.stops.map(o => o.m).concat(P.back ? [P.back.m] : []), tm = legs.reduce((a, b) => a + b, 0), tmi = P.stops.reduce((a, o) => a + o.mi, 0) + (P.back ? P.back.mi : 0), lg = Math.max(...legs), over = legs.filter(m => m > MAXH).length;
    h += `<div class="rbtot"><div><b>${P.stops.length}</b>stops</div><div><b>${P.nights}</b>nights</div><div><b>${hrs(tm)}</b>driving</div><div><b>${tmi.toLocaleString()} mi</b>total</div><div><b>${hrs(lg)}</b>longest day${over ? ` · <span style="color:light-dark(#a3261b,#ff8f84);font-weight:700">${over} over 7 hr</span>` : ''}</div></div><ol class="rbit">`;
    P.stops.forEach((o, j) => {
      const long = o.m > MAXH;
      h += `<li><div class="rbleg${long ? ' long' : ''}">${j === 0 ? 'From home' : 'From ' + esc(RB.names[o.from])}: about ${hrs(o.m)} · ${o.mi} mi${long ? ' · over 7 hours, consider an extra stop' : ''} · <a href="${gdir(o.from, o.s)}" target="_blank" rel="noopener">Directions ↗</a></div>
      <div class="rbstop"><div class="rbsh"><span class="num">${j + 1}</span><b>${esc(RB.names[o.s])}</b><span class="d">Day ${o.off + 1}${o.n > 1 ? '–' + (o.off + o.n + 1) : '–' + (o.off + 2)}${R.start ? ' · ' + esc(dayDate(o.off)) + ' to ' + esc(dayDate(o.off + o.n)) : ''}</span>
        <span class="ctl"><label>Nights <input type="number" min="1" max="14" value="${o.n}" data-rbn="${o.s}" aria-label="Nights at ${esc(RB.names[o.s])}"></label>${R.order === 'mine' ? `<button data-rbup="${o.s}" aria-label="Move earlier"${j === 0 ? ' disabled' : ''}>↑</button><button data-rbdn="${o.s}" aria-label="Move later"${j === P.stops.length - 1 ? ' disabled' : ''}>↓</button>` : ''}</span></div>
        ${o.camps.map(id => { const c = CAMP[id]; return `<div class="rbcamp"><b>${esc(c.name)}</b> · ${c.url.startsWith('https://') ? `<a href="${esc(c.url)}" target="_blank" rel="noopener">Book on ${esc(srcName(c))} ↗</a>` : c.url.startsWith('tel:') ? `<a href="${esc(c.url)}">Call to book</a>` : esc(srcName(c))}${c.best ? `<div class="best"><span class="star">★ Best sites</span> ${esc(c.best[0].sites)} <span class="why">· ${esc(c.best[0].why)}</span></div>` : ''}</div>`; }).join('')}</div></li>`;
    });
    if (P.back) h += `<li><div class="rbleg${P.back.m > MAXH ? ' long' : ''}">Home from ${esc(RB.names[P.back.from])}: about ${hrs(P.back.m)} · ${P.back.mi} mi${P.back.m > MAXH ? ' · over 7 hours' : ''} · <a href="${gdir(P.back.from, 0)}" target="_blank" rel="noopener">Directions ↗</a></div></li>`;
    h += `</ol>`;
    const wl = gwhole([0, ...P.seq, ...(P.back ? [0] : [])]);
    h += `<div class="rbact">${wl.map((u, i) => `<a href="${u}" target="_blank" rel="noopener">${wl.length > 1 ? `Google Maps, part ${i + 1} ↗` : 'Whole route in Google Maps ↗'}</a>`).join('')}<button data-rbcopy>Copy itinerary</button>${ready && db && canWrite ? `<button class="go" data-rbwatch>Watch this route for open campsites</button>` : ''}</div>`;
    if (rbCopy) h += `<p class="cm">${esc(rbCopy)}</p>${rbCopy.startsWith('Copying') ? `<textarea class="rbtext" id="rbText" readonly>${esc(routeText(P))}</textarea>` : ''}`;
    if (rbForm) h += routeForm(P);
    else if (!(ready && db && canWrite)) h += accessNote();
  }
  h += `</div></div>`;
  vRoute.innerHTML = h;
  const nl = vRoute.querySelector('.rblist'); if (nl) nl.scrollTop = top;
  const ta = document.getElementById('rbText'); if (ta) ta.select();
}
function rbChanged() { rbMsg = ''; rbCopy = ''; syncMine(); saveR(); drawRoute(); }
function toggleStop(s) {
  const here = R.camps.filter(id => stopOf(id) === s);
  if (here.length) R.camps = R.camps.filter(id => stopOf(id) !== s);
  else {
    if (R.mine.length >= MAXSTOPS) { rbMsg = `Keep it to ${MAXSTOPS} stops or fewer.`; return drawRoute(); }
    const cs = D.camps.filter(c => c.stop === RB.names[s]); const c = cs.find(monitored) || cs[0]; if (c) R.camps.push(c.id);
  }
  rbChanged();
}
vRoute.addEventListener('click', async e => {
  const t = e.target;
  const ar = t.closest('[data-rbarea]'); if (ar) { R.area = ar.dataset.rbarea; saveR(); vRoute.querySelector('.rblist') && (vRoute.querySelector('.rblist').scrollTop = 0); return drawRoute(); }
  const st = t.closest('[data-rbstop]'); if (st) return toggleStop(+st.dataset.rbstop);
  const od = t.closest('[data-rborder]'); if (od) { if (od.dataset.rborder === 'mine' && R.order === 'best') R.mine = plan().seq; R.order = od.dataset.rborder; return rbChanged(); }
  const up = t.closest('[data-rbup],[data-rbdn]'); if (up) { const s = +(up.dataset.rbup ?? up.dataset.rbdn), i = R.mine.indexOf(s), j = i + (up.dataset.rbup != null ? -1 : 1); if (i >= 0 && j >= 0 && j < R.mine.length) [R.mine[i], R.mine[j]] = [R.mine[j], R.mine[i]]; return rbChanged(); }
  if (t.closest('[data-rbclear]')) { R.camps = []; R.mine = []; rbForm = false; return rbChanged(); }
  if (t.closest('[data-rbwatch]')) { rbForm = true; drawRoute(); const f = document.getElementById('rbForm'); f && f.scrollIntoView({ block: 'nearest' }); return; }
  if (t.closest('[data-rbcancel]')) { rbForm = false; return drawRoute(); }
  if (t.closest('[data-rbcopy]')) {
    const txt = routeText(plan());
    try { await navigator.clipboard.writeText(txt); rbCopy = 'Itinerary copied. Paste it into a note or message.'; }
    catch (err) { rbCopy = 'Copying is blocked here, so the itinerary is selected below. Copy it with Ctrl+C or ⌘C.'; rbCopy = 'Copying ' + rbCopy.slice(8); }
    return drawRoute();
  }
});
vRoute.addEventListener('change', e => {
  const t = e.target;
  if (t.dataset.rbcamp) {
    const id = t.dataset.rbcamp;
    if (t.checked) { const s = stopOf(id); if (!R.mine.includes(s) && R.mine.length >= MAXSTOPS) { rbMsg = `Keep it to ${MAXSTOPS} stops or fewer.`; return drawRoute(); } R.camps.push(id); }
    else R.camps = R.camps.filter(x => x !== id);
    return rbChanged();
  }
  if (t.dataset.rbn) { R.nights[t.dataset.rbn] = Math.max(1, Math.min(14, Math.round(+t.value) || 2)); return rbChanged(); }
  if (t.id === 'rbLoop') { R.loop = t.checked; return rbChanged(); }
  if (t.id === 'rbStart') { R.start = t.value; return rbChanged(); }
  if (t.id === 'rbFrom' && t.value) {
    const legs = D.trips[t.value] || [];
    R.camps = []; R.mine = []; R.nights = {};
    legs.forEach(l => { const ids = l.camps.filter(id => CAMP[id] && STOPI[CAMP[id].stop] != null); if (!ids.length) return; const s = stopOf(ids[0]); if (R.mine.includes(s) || R.mine.length >= MAXSTOPS) return; R.mine.push(s); R.nights[s] = l.n; ids.forEach(id => R.camps.push(id)); });
    R.order = 'mine'; R.loop = true; rbForm = false;
    rbChanged(); rbMsg = `Copied Plan ${t.value} in its own order. Add or remove stops, or switch to Best order.`; drawRoute();
  }
});
vRoute.addEventListener('submit', async e => {
  e.preventDefault(); const f = e.target, v = Object.fromEntries(new FormData(f)), msg = f.querySelector('.msg');
  const P = plan();
  const legs = P.stops.map(o => ({ to: RB.names[o.s], off: o.off, n: o.n, camps: o.camps.filter(id => monitored(CAMP[id])) }));
  const bad = !legs.some(l => l.camps.length) ? 'None of these campgrounds can be checked automatically (only Recreation.gov and ReserveCalifornia can).' : v.from < today() ? 'The earliest start is in the past.' : v.to < v.from ? 'The latest start has to be on or after the earliest.' : nightsBetween(v.from, v.to) > 60 ? 'Keep the window to 60 days or less.' : !okMail(v.email) ? 'Enter a valid email address.' : '';
  if (bad) { msg.textContent = bad; msg.classList.add('err'); return; }
  if (await addItem({ kind: 'route', name: String(v.name || '').trim().slice(0, 90) || 'My route', legs, from: v.from, to: v.to, email: v.email.trim(), prefOnly: !!v.prefOnly }, msg)) { rbForm = false; rbMsg = 'Saved. You can see it under ★ Favorites and alerts.'; drawRoute(); }
});

