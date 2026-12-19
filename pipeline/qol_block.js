// ---------- Quality of life: road size limits for your rig, bookings, Today, a journal, costs, stretch breaks, search ----------
// Road size limits, checked where a leg's road passes within r km of the point. Sources: NPS Glacier (Going-to-the-Sun Road
// general info) and NPS Zion (Large Vehicles; the limits took effect June 7, 2026). Widths and heights in inches; both parks count mirrors.
const RIGRULE = [
  { id: 'gtsr', name: 'Going-to-the-Sun Road', ll: [-113.7181, 48.6966], r: 7, len: 252, wid: 96, hgt: 120, hgtSoft: true, part: 'between Avalanche Campground and Rising Sun', alt: 'Ride the park shuttle or a tour over Logan Pass, or drive around the park on US 2.', url: 'https://www.nps.gov/glac/planyourvisit/gtsrinfo.htm' },
  { id: 'zion', name: 'Zion–Mt. Carmel Highway', ll: [-112.951, 37.2145], r: 5, len: 429, wid: 94, hgt: 136, part: 'between Canyon Junction and the East Entrance', alt: 'Use one of the alternate routes the park lists on its Large Vehicles page.', url: 'https://www.nps.gov/zion/planyourvisit/large-vehicles.htm' }
];
const RIGW = { transit: 97.4 };                                   // across the mirrors (Ford: 97.4 in extended, 81.3 in folded)
const RIGH = { transit: { low: 82.4, mid: 99, high: 108.6 } };   // Ford roof heights
const ftin = v => `${Math.floor(v / 12)} ft${Math.round(v % 12) ? ' ' + Math.round(v % 12) + ' in' : ''}`;
function rigDims() {
  let c = {}; try { c = JSON.parse(localStorage.getItem('vl_rig') || '{}') || {}; } catch (e) {}
  c = Object.assign({ base: 'transit', roof: 'low', len: 20, name: 'Your rig' }, c);
  const h0 = (RIGH[c.base] || {})[c.roof === 'high' ? 'high' : c.roof === 'mid' ? 'mid' : 'low'], add = (c.rack ? 5 : 0) + (c.solar ? 3 : 0) + (c.rtt ? 12 : 0) + (c.pop && c.pop !== 'none' ? 3 : 0);
  return { name: c.name || 'Your rig', base: c.base, len: (+c.len || 20) * 12, wid: RIGW[c.base] || null, hgt: h0 ? h0 + add : null };
}
const legLL = (p, L) => (p.legsLL && p.legsLL[L]) || ((p.legsGeo || [])[L] || []).map(unxy);
const kmBetween = (a, b) => Math.hypot((a[0] - b[0]) * 111.32 * Math.cos(a[1] * Math.PI / 180), (a[1] - b[1]) * 110.57);
function rigCheck(p, L) {   // [{rule, msg, hard}] for the roads this leg drives
  const pts = legLL(p, L); if (!pts.length) return [];
  const rd = rigDims(), out = [];
  RIGRULE.forEach(R => {
    if (!pts.some(q => kmBetween(q, R.ll) < R.r)) return;
    const lim = `${ftin(R.len)} long, ${ftin(R.wid)} wide (mirrors included) or ${ftin(R.hgt)} tall`, over = [];
    if (rd.len > R.len) over.push(`${ftin(rd.len)} long`);
    if (rd.wid && rd.wid > R.wid) over.push(`about ${ftin(rd.wid)} across the mirrors`);
    const tall = rd.hgt && rd.hgt > R.hgt;
    if (over.length) out.push({ R, hard: true, msg: `${esc(rd.name)} is ${over.join(' and ')}, so it can't drive ${esc(R.name)} ${esc(R.part)}: the limit is ${lim}. ${esc(R.alt)}` });
    else if (tall) out.push({ R, hard: !R.hgtSoft, msg: `${esc(rd.name)} is about ${ftin(rd.hgt)} tall. ${esc(R.name)} ${esc(R.part)} ${R.hgtSoft ? 'has rock overhangs that are tight above' : 'is closed to vehicles over'} ${ftin(R.hgt)}. ${esc(R.alt)}` });
    else if (!rd.wid) out.push({ R, hard: false, msg: `${esc(R.name)} ${esc(R.part)} is closed to vehicles over ${lim}. Measure your rig across the mirrors before you count on it.` });
  });
  return out;
}
const rigHtml = (p, L) => rigCheck(p, L).map(x => `<div class="rigw${x.hard ? ' hard' : ''}">⚠ ${x.msg} <a href="${x.R.url}" target="_blank" rel="noopener">Park rules ↗</a></div>`).join('');
window.VLRigWarn = rigHtml;
// bookings: one record per stop, saved in this browser
let BK = {}; try { BK = JSON.parse(localStorage.getItem('vl_booked') || '{}') || {}; if (typeof BK !== 'object' || Array.isArray(BK)) BK = {}; } catch (e) { BK = {}; }
const saveBK = () => { try { localStorage.setItem('vl_booked', JSON.stringify(BK)); } catch (e) {} };
const bkGet = (p, L) => BK[p.key + '|' + L] || {};
window.VLBooked = (p, L) => !!bkGet(p, L).on;
function bkHtml(p, L) {
  const b = bkGet(p, L), g = p.legs[L], k = esc(p.key + '|' + L), camp = String(g.camp || g.to).split(' · ')[0];
  return `<details class="itbk${b.on ? ' on' : ''}"${b.on ? '' : ''}><summary>${b.on ? `✓ Booked: ${esc(camp)}${b.site ? ', site ' + esc(b.site) : ''}${b.cin ? ' · check in ' + esc(to12(b.cin)) : ''}` : `Booking for ${esc(camp)}: not booked yet`}</summary>
    <div class="itbkf"><label><input type="checkbox" data-bk="${k}" data-f="on"${b.on ? ' checked' : ''}> Booked</label>
    <label>Site <input type="text" data-bk="${k}" data-f="site" value="${esc(b.site || '')}" maxlength="20" placeholder="e.g. 14"></label>
    <label>Confirmation <input type="text" data-bk="${k}" data-f="conf" value="${esc(b.conf || '')}" maxlength="40"></label>
    <label>Check-in <input type="time" data-bk="${k}" data-f="cin" value="${esc(b.cin || '')}"></label>
    <label>Cancel by <input type="date" data-bk="${k}" data-f="cancel" value="${esc(b.cancel || '')}"></label>
    <label class="w">Notes <input type="text" data-bk="${k}" data-f="note" value="${esc(b.note || '')}" maxlength="140" placeholder="gate code, loop, who booked it"></label></div>
    <p class="soft">Saved in this browser. The calendar file adds a reminder the day before each cancel-by date. Booked a campground you're watching? Pause its alert under Favorites and alerts.</p></details>`;
}
document.addEventListener('change', e => { const t = e.target; if (!t.dataset || !t.dataset.bk) return; const k = t.dataset.bk, f = t.dataset.f, b = BK[k] || (BK[k] = {}); b[f] = f === 'on' ? t.checked : String(t.value).slice(0, 140); if (f !== 'on' && t.value && !('on' in b)) b.on = true; if (!b.on && !b.site && !b.conf && !b.cin && !b.cancel && !b.note) delete BK[k]; saveBK(); const d = t.closest('.itbk'); if (d && f === 'on') d.classList.toggle('on', t.checked); });
// trip journal: a few lines, a rating and the best site per day
let JR = {}; try { JR = JSON.parse(localStorage.getItem('vl_journal') || '{}') || {}; if (typeof JR !== 'object' || Array.isArray(JR)) JR = {}; } catch (e) { JR = {}; }
const saveJR = () => { try { localStorage.setItem('vl_journal', JSON.stringify(JR)); } catch (e) {} };
function jrHtml(p, di) {
  const k = p.key + '|' + di, j = JR[k] || {};
  return `<details class="itjr"${j.t ? ' open' : ''}><summary>Journal${j.r ? ' ' + '★'.repeat(j.r) : ''}${j.t ? ' ✎' : ''}</summary><div class="itjrb"><span class="stars" role="group" aria-label="Rate the day">${[1, 2, 3, 4, 5].map(n => `<button type="button" data-jrs="${esc(k)}|${n}" aria-pressed="${(j.r || 0) >= n}" aria-label="${n} star${n > 1 ? 's' : ''}">★</button>`).join('')}</span>
    <textarea data-jr="${esc(k)}" rows="3" maxlength="2000" placeholder="What happened today, what the kid loved, what to do differently">${esc(j.t || '')}</textarea>
    <label>Best site we saw <input type="text" data-jrb="${esc(k)}" value="${esc(j.b || '')}" maxlength="60" placeholder="e.g. Loop B, site 31: shade and a creek"></label></div></details>`;
}
document.addEventListener('input', e => { const t = e.target; if (!t.dataset) return; const k = t.dataset.jr || t.dataset.jrb; if (!k) return; const j = JR[k] || (JR[k] = {}); if (t.dataset.jr) j.t = t.value.slice(0, 2000); else j.b = t.value.slice(0, 60); if (!j.t && !j.b && !j.r) delete JR[k]; saveJR(); });
document.addEventListener('click', e => { const s = e.target.closest && e.target.closest('[data-jrs]'); if (!s) return; const [pk, di, n] = s.dataset.jrs.split('|'), k = pk + '|' + di, j = JR[k] || (JR[k] = {}); j.r = j.r === +n ? 0 : +n; saveJR(); s.parentNode.querySelectorAll('button').forEach((b, i) => b.setAttribute('aria-pressed', String(i < j.r))); });
const jrText = (p, it) => it.days.map((d, di) => { const j = JR[p.key + '|' + di]; return j && (j.t || j.b || j.r) ? `Day ${di + 1}${TD.from ? ' (' + fmtShort(addDays(TD.from, di)) + ')' : ''}: ${d.title}${j.r ? ' ' + '★'.repeat(j.r) : ''}\n${j.t || ''}${j.b ? `\nBest site: ${j.b}` : ''}` : ''; }).filter(Boolean).join('\n\n');
// cost estimate
let CO = { mpg: 0, gas: 4.5, camp: 35, fees: 0 }; try { Object.assign(CO, JSON.parse(localStorage.getItem('vl_cost') || '{}') || {}); } catch (e) {}
const MPG = { transit: 16, sprinter: 18, promaster: 15, classb: 16, classc: 11, suv: 22, teardrop: 20, rtt: 20, camper: 14 };
const legMiles = (p, L) => { const m = String(p.legs[L].drive || '').match(/(\d[\d,]*)\s*mi\b/); if (m) return +m[1].replace(/,/g, ''); const pts = legLL(p, L); let s = 0; for (let i = 1; i < pts.length; i++) s += kmBetween(pts[i - 1], pts[i]); return Math.round(s * 0.621 * 1.15); };
function costHtml(p, it) {
  const rd = rigDims(), mpg = CO.mpg || MPG[rd.base] || 16, mi = p.legs.reduce((a, g, L) => a + legMiles(p, L), 0), nights = Math.max(0, it.days.length - 1);
  const gal = mi / mpg, fuel = gal * CO.gas, camp = nights * CO.camp, tot = fuel + camp + (+CO.fees || 0), $ = v => '$' + Math.round(v).toLocaleString();
  return `<details class="itcost"><summary><b>Trip cost</b> <span class="soft">· about ${$(tot)} (${$(tot / Math.max(1, it.days.length))} a day) for fuel and camping</span></summary>
    <div class="itcf"><label>Miles <b>${mi.toLocaleString()}</b></label><label>MPG <input type="number" min="5" max="60" step="0.5" value="${mpg}" data-co="mpg"></label><label>Gas $/gal <input type="number" min="1" max="15" step="0.05" value="${CO.gas}" data-co="gas"></label><label>Camping $/night <input type="number" min="0" max="300" step="1" value="${CO.camp}" data-co="camp"></label><label>Passes and fees $ <input type="number" min="0" max="5000" step="1" value="${CO.fees}" data-co="fees"></label></div>
    <div class="itcr"><span>Fuel <b>${$(fuel)}</b> <span class="soft">(${Math.round(gal)} gal)</span></span><span>Camping <b>${$(camp)}</b> <span class="soft">(${nights} nights)</span></span>${+CO.fees ? `<span>Fees <b>${$(+CO.fees)}</b></span>` : ''}<span>Total <b>${$(tot)}</b></span></div>
    <p class="soft">Miles from each leg's drive. Put in your own gas price and campsite fees; an America the Beautiful pass covers national park entry for a year. Food is on the Packing tab.</p></details>`;
}
document.addEventListener('change', e => { const t = e.target; if (!t.dataset || !t.dataset.co) return; CO[t.dataset.co] = Math.max(0, +t.value || 0); try { localStorage.setItem('vl_cost', JSON.stringify(CO)); } catch (x) {} if (typeof drawItin === 'function') drawItin(); });
// stretch breaks for a toddler: about every 2 hours of driving, at the nearest town on the road
const townNear = ll => { let best = null, bd = 32; (D.towns || []).forEach(t => { const q = t.ll || (t.xy ? unxy(t.xy) : null); if (!q) return; const d = kmBetween(q, ll); if (d < bd) { bd = d; best = t.name; } }); return best; };
function legPointAt(p, L, f) { const pts = legLL(p, L); if (pts.length < 2) return null; const cum = [0]; for (let i = 1; i < pts.length; i++) cum.push(cum[i - 1] + kmBetween(pts[i - 1], pts[i])); const d = f * cum[cum.length - 1]; let i = 1; while (i < cum.length - 1 && cum[i] < d) i++; const k = (d - cum[i - 1]) / ((cum[i] - cum[i - 1]) || 1); return [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k]; }
window.VLBreaks = (p, L, D0, stops) => {   // [{at, dur, brk, town}] to add to a drive day
  if (!(window.VLKids && window.VLKids() > 0) || D0 < 130) return [];
  const out = []; for (let at = 110; at < D0 - 40; at += 110) { if (stops.some(s => Math.abs(s.at - at) < 45)) continue; const q = legPointAt(p, L, at / D0); out.push({ brk: true, at, dur: 20, town: q ? townNear(q) : null }); }
  return out;
};
// Today: the day you're on (or the first day, before the trip), with tonight's camp, booking and weather
const FCX = {};
function forecast(ll) { const k = ll.map(v => v.toFixed(2)).join(','); if (FCX[k]) return FCX[k];
  return (FCX[k] = fetch(`https://api.open-meteo.com/v1/forecast?latitude=${ll[1].toFixed(3)}&longitude=${ll[0].toFixed(3)}&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&temperature_unit=fahrenheit&timezone=auto&forecast_days=16`).then(r => r.ok ? r.json() : null).catch(() => null)); }
let TODAYFC = {};
function todayHtml() {
  if (!TD.from || !D.plans.some(p => p.key === itKey)) return '';
  const p = D.plans.find(x => x.key === itKey), it = itGet(p); itTimes(p, it);
  const di0 = Math.round((new Date(today() + 'T12:00:00Z') - new Date(TD.from + 'T12:00:00Z')) / 864e5);
  if (di0 >= it.days.length || di0 < -60) return '';
  const di = Math.max(0, di0), d = it.days[di], L = d.stop, home = L === p.legs.length - 1, g = p.legs[L];
  const ll = (p.stopsLL || (p.stopsXY || []).map(s => unxy(s.xy || s)))[L], day = addDays(TD.from, di), b = bkGet(p, L);
  const fk = ll ? ll.map(v => v.toFixed(2)).join(',') : '', fc = TODAYFC[fk], fi = fc && fc.daily ? fc.daily.time.indexOf(day) : -1;
  if (ll && !fc && !home) forecast(ll).then(j => { TODAYFC[fk] = j || { daily: null }; if (view === 'home') drawHome(); });
  const wx = fi >= 0 ? `<span class="tdwx"><b>${Math.round(fc.daily.temperature_2m_max[fi])}° / ${Math.round(fc.daily.temperature_2m_min[fi])}°F</b>${fc.daily.precipitation_probability_max[fi] >= 20 ? ` · ${fc.daily.precipitation_probability_max[fi]}% chance of rain` : ''} <span class="soft">forecast for ${esc(g.to.split(' / ')[0])}</span></span>` : '';
  const items = d.items.filter(x => x.kind !== 'leave').slice(0, 7).map(x => `<li>${x.time ? `<b>${esc(to12(x.time))}</b> ` : ''}${esc(x.text.length > 110 ? x.text.slice(0, 108) + '…' : x.text)}</li>`).join('');
  const meals = MEALS.map(([m, name]) => { const x = mealGet(p, it, di, m), r = RC.find(y => y.id === x.rec); return `${name}: ${x.m === 'cook' ? (r ? esc(r.n) : 'cook') : 'out' + (x.pick ? ' at ' + esc(x.pick.split(' · ')[0]) : '')}`; }).join(' · ');
  const dir = ll && !home ? `https://www.google.com/maps/dir/?api=1&destination=${ll[1]},${ll[0]}&travelmode=driving` : '';
  const head = di0 < 0 ? `Your trip starts in ${-di0} day${di0 === -1 ? '' : 's'}: here's day 1` : `Today · Day ${di + 1} of ${it.days.length}`;
  return `<section class="tdcard" aria-label="Today on your trip"><div class="tdh"><span class="tdk">${esc(head)}</span><b>${esc(p.name)}</b><span class="soft">${esc(fmtShort(day))}</span></div>
    <h3>${esc(d.title)}</h3>${d._t ? `<p class="tddr">Leave ${esc(to12(d._t.leave))} · about ${esc(durTxt(d._t.drive))} driving · arrive around <b>${esc(to12(d._t.arrive))}</b>${d._t.breaks && d._t.breaks.length ? ` · stretch breaks ${esc(d._t.breaks.join(', '))}` : ''}</p>` : ''}
    ${rigHtml(p, L)}${wx}<ul class="tdl">${items}</ul><p class="tdm">${meals}</p>
    ${home ? '' : `<p class="tdc">Tonight: <b>${esc(String(g.camp || g.to).split(' · ')[0])}</b>${b.on ? ` · <span class="ok">booked${b.site ? ', site ' + esc(b.site) : ''}${b.conf ? ', #' + esc(b.conf) : ''}${b.cin ? ', check in ' + esc(to12(b.cin)) : ''}</span>` : ' · <span class="no">not marked booked</span>'}</p>`}
    <div class="tda">${dir ? `<a class="vlp-btn" href="${dir}" target="_blank" rel="noopener">Directions to camp ↗</a>` : ''}<button type="button" class="lnk" data-homego="itin">Full itinerary</button><button type="button" class="lnk" data-homego="pack">Packing and food</button></div></section>`;
}
window.VLTodayHtml = todayHtml;
// site-wide search: trips, campgrounds, hikes and (on the site) every US campground
const slugOf = s => String(s).normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 70);
let SRCH = null;
function srchIndex() {
  if (SRCH) return SRCH; const out = [];
  D.plans.forEach((p, i) => { out.push({ k: 'trip', t: p.name, s: `${p.nights} · ${(p.legs || []).slice(0, -1).map(g => g.to.split(' / ')[0]).slice(0, 4).join(', ')}`, go: () => { setView('loops'); VL.pick(i, 0); document.body.classList.add('picked'); window.scrollTo({ top: 0, behavior: 'smooth' }); } });
    (p.legs || []).forEach((g, L) => { ((g.hk && g.hk.list) || []).forEach(h => out.push({ k: 'hike', t: h.n, s: `${h.mi ? h.mi + ' mi · ' : ''}near ${g.to.split(' / ')[0]} · ${p.name}`, go: () => { setView('loops'); VL.pick(i, L); document.body.classList.add('picked'); window.scrollTo({ top: 0, behavior: 'smooth' }); } })); }); });
  D.camps.forEach(c => out.push({ k: 'camp', t: c.name, s: `${c.stop} · ${c.area}`, go: () => { if (/^https?:$/.test(location.protocol) && document.querySelector('link[rel=manifest]')) location.href = 'camp/' + slugOf(c.name) + '/'; else setView('route'); } }));
  const seen = new Set(); return (SRCH = out.filter(o => { const key = o.k + o.t.toLowerCase(); if (seen.has(key)) return false; seen.add(key); return true; }));
}
function srchOpen() {
  let box = document.getElementById('vlSearch'); if (box) { box.querySelector('input').focus(); return; }
  box = document.createElement('div'); box.id = 'vlSearch'; box.className = 'vlsrch'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Search');
  box.innerHTML = `<div class="vlsi"><input type="search" placeholder="Search trips, campgrounds and hikes" aria-label="Search" autocomplete="off"><button type="button" class="x" aria-label="Close">×</button><div class="vlsr" role="listbox"></div></div>`;
  document.body.appendChild(box); const inp = box.querySelector('input'), res = box.querySelector('.vlsr'); let hits = [], tok = 0;
  const close = () => box.remove();
  const show = async () => { const q = inp.value.trim().toLowerCase(), my = ++tok; if (q.length < 2) { res.innerHTML = '<p class="soft">Type at least two letters.</p>'; return; }
    const words = q.split(/\s+/), sc = o => { const t = o.t.toLowerCase(), s = o.s.toLowerCase(); if (!words.every(w => t.includes(w) || s.includes(w))) return -1; return (t.startsWith(q) ? 3 : 0) + (t.includes(q) ? 2 : 0) + (o.k === 'trip' ? 1 : 0); };
    hits = srchIndex().map(o => [o, sc(o)]).filter(x => x[1] >= 0).sort((a, b) => b[1] - a[1]).slice(0, 14).map(x => x[0]);
    const draw = more => { res.innerHTML = hits.concat(more || []).map((o, i) => `<button type="button" class="vlsh" data-i="${i}"><span class="k k-${o.k}">${{ trip: 'Trip', hike: 'Hike', camp: 'Campground', nw: 'US campground' }[o.k]}</span><b>${esc(o.t)}</b><small>${esc(o.s)}</small></button>`).join('') || '<p class="soft">Nothing found.</p>'; res._all = hits.concat(more || []); };
    draw();
    if (window.VLNWSearch && q.length >= 3) { try { const rows = await window.VLNWSearch(q, []); if (my !== tok) return; draw(rows.slice(0, 6).map(r => ({ k: 'nw', t: r.name, s: r.where, go: () => { if (window.VLRouteAdd && window.VLRouteAdd(r)) { setView('route'); } } }))); } catch (e) {} } };
  inp.addEventListener('input', show); show(); inp.focus();
  box.addEventListener('click', e => { if (e.target === box || e.target.closest('.x')) return close(); const b = e.target.closest('.vlsh'); if (b) { const o = res._all[+b.dataset.i]; close(); o && o.go(); } });
  box.addEventListener('keydown', e => { if (e.key === 'Escape') close(); if (e.key === 'Enter' && e.target === inp) { const f = res.querySelector('.vlsh'); if (f) f.click(); } });
}
(() => { const tabs = document.getElementById('views'); if (!tabs || document.getElementById('vlSrchBtn')) return; const b = document.createElement('button'); b.id = 'vlSrchBtn'; b.type = 'button'; b.className = 'vlsb'; b.setAttribute('aria-label', 'Search'); b.title = 'Search ( / )'; b.textContent = '🔍 Search'; tabs.appendChild(b); b.addEventListener('click', e => { e.stopPropagation(); srchOpen(); });
  document.addEventListener('keydown', e => { if (e.key === '/' && !/input|textarea|select/i.test((e.target.tagName || '')) && !e.target.isContentEditable) { e.preventDefault(); srchOpen(); } }); })();
