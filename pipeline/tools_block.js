// ---------- Trip tools: calendar reminders, share links, offline copy, cross-device sync, fire and closure alerts ----------
const SITE_URL = 'https://teamfantasygriefers-beep.github.io/Van-Loops/';
const ON_SITE = /github\.io$/.test(location.hostname);
const AL = D.AL || { st: {}, np: {}, ll: {} };
let toolMsg = null; // {key, html}
const ymd = d => d.replace(/-/g, '');
// Pacific clock time on a date -> UTC instant (handles daylight saving)
function ptUTC(d, hr) {
  const [y, m, dd] = d.split('-').map(Number);
  for (const off of [7, 8]) { const t = new Date(Date.UTC(y, m - 1, dd, hr + off)); const h = +new Intl.DateTimeFormat('en-US', { timeZone: 'America/Los_Angeles', hour: 'numeric', hourCycle: 'h23' }).format(t); if (h === hr) return t; }
  return new Date(Date.UTC(y, m - 1, dd, hr + 8));
}
const icsT = t => t.toISOString().replace(/[-:]/g, '').replace(/\.\d+/, '');
const hourOf = r => r && r.time ? +(r.time.match(/(\d+)/) || [0, 9])[1] : 0;
// every booking-open reminder and every campground stay for a loop, using the trip dates at the top
function tripEvents(p) {
  if (!TD.from) return [];
  const ev = []; let off = 0;
  p.legs.forEach((g, L) => {
    if (L === p.legs.length - 1) return;
    const n = loopNights(p, L), arr = addDays(TD.from, off), out = addDays(arr, n); off += n;
    const links = (g.book || []).map(b => b.l + ': ' + b.u).join('\n');
    ev.push({ uid: `${p.key}-${L}-stay`, title: `Camp: ${g.to}`, allDay: [arr, out], desc: `${g.camp || ''}\n${links}`.trim() });
    (g.book || []).forEach((b, k) => {
      const st = bookStatus(b.u, g.camp, arr); if (!st || st.cls !== 'soon') return;
      const r = bookRule(b.u, g.camp), hr = hourOf(r);
      ev.push({ uid: `${p.key}-${L}-${k}-book`, title: `Book ${b.l} (${g.to})`, at: hr ? ptUTC(st.open, hr) : null, day: st.open, desc: `Booking opens for ${fmtShort(arr)} – ${fmtShort(out)}${r && r.time ? ' at about ' + r.time : ''}. Popular sites go in minutes.\n${b.u}`, url: b.u });
    });
  });
  return ev;
}
const icsEsc = s => String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n');
const fold = l => { let o = '', s = l; while (s.length > 74) { o += s.slice(0, 74) + '\r\n '; s = s.slice(74); } return o + s; };
function icsFor(p, ev) {
  const now = icsT(new Date()), L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Road Trip Planner//EN', 'CALSCALE:GREGORIAN', 'X-WR-CALNAME:' + icsEsc(p.name)];
  ev.forEach(e => {
    L.push('BEGIN:VEVENT', 'UID:' + e.uid + '-' + ymd(TD.from) + '@road-trip-planner', 'DTSTAMP:' + now, 'SUMMARY:' + icsEsc(e.title), 'DESCRIPTION:' + icsEsc(e.desc));
    if (e.url) L.push('URL:' + e.url);
    if (e.allDay) L.push('DTSTART;VALUE=DATE:' + ymd(e.allDay[0]), 'DTEND;VALUE=DATE:' + ymd(e.allDay[1]), 'TRANSP:TRANSPARENT');
    else if (e.at) L.push('DTSTART:' + icsT(e.at), 'DTEND:' + icsT(new Date(+e.at + 30 * 6e4)));
    else L.push('DTSTART;VALUE=DATE:' + ymd(e.day), 'DTEND;VALUE=DATE:' + ymd(addDays(e.day, 1)));
    if (!e.allDay) L.push('BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + icsEsc(e.title), 'TRIGGER:-P1D', 'END:VALARM', 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + icsEsc(e.title), `TRIGGER:${e.at ? '-PT15M' : 'PT8H'}`, 'END:VALARM');
    L.push('END:VEVENT');
  });
  L.push('END:VCALENDAR');
  return L.map(fold).join('\r\n') + '\r\n';
}
const gcal = e => {
  const dates = e.allDay ? `${ymd(e.allDay[0])}/${ymd(e.allDay[1])}` : e.at ? `${icsT(e.at)}/${icsT(new Date(+e.at + 30 * 6e4))}` : `${ymd(e.day)}/${ymd(addDays(e.day, 1))}`;
  return `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(e.title)}&dates=${dates}&details=${encodeURIComponent(e.desc)}`;
};
window.VLGcal = (p, L, k) => { const e = tripEvents(p).find(x => x.uid === `${p.key}-${L}-${k}-book`); return e ? `<a class="gcal" href="${esc(gcal(e))}" target="_blank" rel="noopener">Add this booking date to Google Calendar ↗</a>` : ''; };
async function saveFile(name, text) {
  try { const dl = await window.claude?.use?.('downloads'); if (dl) { await dl.save({ filename: name, data: text }); return 'saved'; } } catch (e) { return e && e.code === 'declined' ? 'declined' : 'failed'; }
  try { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type: 'text/calendar' })); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 2000); return 'saved'; } catch (e) { return 'failed'; }
}
// ---- share links: built loops as #plan-key[-dYYYYMMDD]; saved trips packed into #trip-<base62>
const B62 = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz';
function enc62(str) { const b = new TextEncoder().encode(str); let n = 0n; for (const x of b) n = n * 256n + BigInt(x); let s = ''; while (n > 0n) { s = B62[Number(n % 62n)] + s; n /= 62n; } return s; }
function dec62(s) { let n = 0n; for (const c of s) { const i = B62.indexOf(c); if (i < 0) throw new Error('bad'); n = n * 62n + BigInt(i); } const b = []; while (n > 0n) { b.unshift(Number(n % 256n)); n /= 256n; } return new TextDecoder().decode(new Uint8Array(b)); }
const planLink = p => SITE_URL + '#plan-' + p.key.toLowerCase() + (TD.from ? '-d' + ymd(TD.from) : '');
const tripLink = t => SITE_URL + '#trip-' + enc62(JSON.stringify({ n: t.name, R: t.R, s: t.st || null }));
function shareBox(key, url, what) {
  const copy = async () => { try { await navigator.clipboard.writeText(url); return true; } catch (e) { return false; } };
  copy().then(ok => { const m = document.querySelector(`[data-tmsg="${key}"] .shst`); if (m) m.textContent = ok ? 'Link copied.' : 'Copy the link below.'; });
  return `<b>Share ${esc(what)}</b> <span class="shst">Copying…</span><input class="shin" readonly value="${esc(url)}" aria-label="Share link" onfocus="this.select()"><small>Anyone with the link can open it in the web app${TD.from && key.startsWith('p:') ? ', with your trip dates filled in' : ''}. A shared custom trip is added to their My trips.</small>`;
}
// ---- offline copy (web app only): cache the page and the trip's photos
let OFF = {}; try { OFF = JSON.parse(localStorage.getItem('vl_offline') || '{}') || {}; } catch (e) {}
function tripPhotoUrls(p) {
  const PH = window.VLPH; if (!PH || !PH.a) return [];
  const out = new Set(), add = i => { if (i != null && PH.a[i]) out.add(PH.a[i][0]); };
  p.legs.forEach(g => { add(PH.s && PH.s[g.to]); (g.todo || []).forEach(t => add(PH.t && PH.t[t])); ((g.hk && g.hk.list) || []).forEach(h => add(PH.h && PH.h[h.n])); });
  return [...out].filter(u => /^https:\/\//.test(u));
}
async function saveOffline(p) {
  if (!('caches' in window)) return 'This browser can’t keep an offline copy.';
  const c = await caches.open('rtp-trips'), urls = tripPhotoUrls(p); let ok = 0;
  await Promise.all(['./', './index.html'].map(u => c.add(u).catch(() => {})));
  for (let i = 0; i < urls.length; i += 6) await Promise.all(urls.slice(i, i + 6).map(u => c.add(new Request(u, { mode: 'no-cors' })).then(() => ok++).catch(() => {})));
  OFF[p.key] = today(); try { localStorage.setItem('vl_offline', JSON.stringify(OFF)); } catch (e) {}
  return `Saved for offline: the trip plan, day-by-day, booking links and ${ok} photo${ok === 1 ? '' : 's'}. Open this page from your home screen or bookmark when you have no signal. Live fire alerts and the satellite map still need a connection.`;
}
window.VLTools = p => {
  const m = toolMsg && toolMsg.key === 'p:' + p.key ? `<div class="tmsg" data-tmsg="p:${esc(p.key)}" role="status">${toolMsg.html}</div>` : '';
  return `<div class="ttools"><button class="lnk" data-tcal="${esc(p.key)}">Add booking dates to calendar</button><button class="lnk" data-tshare="${esc(p.key)}">Share this trip</button>${ON_SITE ? `<button class="lnk" data-toff="${esc(p.key)}">${OFF[p.key] ? 'Saved offline ✓ · update' : 'Save for offline'}</button>` : `<a class="lnk" href="${esc(SITE_URL + '#plan-' + p.key.toLowerCase())}" target="_blank" rel="noopener">Use offline in the web app ↗</a>`}</div>${m}`;
};
document.addEventListener('click', async e => {
  const t = e.target, c = t.closest('[data-tcal]'), s = t.closest('[data-tshare]'), o = t.closest('[data-toff]'), ms = t.closest('[data-mtshare]');
  if (!c && !s && !o && !ms) return;
  if (ms) { const tr = MT.find(x => x.id === ms.dataset.mtshare); if (!tr) return; toolMsg = { key: 'm:' + tr.id, html: shareBox('m:' + tr.id, tripLink(tr), '“' + tr.name + '”') }; render(); return; }
  const p = D.plans.find(x => x.key === (c || s || o).dataset[c ? 'tcal' : s ? 'tshare' : 'toff']); if (!p) return;
  const key = 'p:' + p.key, redraw = () => { if (VL.redraw) VL.redraw(); };
  if (s) { toolMsg = { key, html: shareBox(key, planLink(p), 'this trip') }; return redraw(); }
  if (o) { toolMsg = { key, html: 'Saving an offline copy…' }; redraw(); const txt = await saveOffline(p); toolMsg = { key, html: esc(txt) }; return redraw(); }
  if (!TD.from) { toolMsg = { key, html: 'Add your trip dates at the top of the page first; the reminders are worked out from them.' }; return redraw(); }
  const ev = tripEvents(p), nb = ev.filter(x => !x.allDay).length;
  const r = await saveFile(p.name.replace(/[^\w ]+/g, '').trim().slice(0, 60) + ' booking dates.ics', icsFor(p, ev));
  const g = ev.filter(x => !x.allDay).map(x => `<li><a href="${esc(gcal(x))}" target="_blank" rel="noopener">${esc(x.title)} · ${esc(fmtShort(x.day))} ↗</a></li>`).join('');
  toolMsg = { key, html: (r === 'saved' ? `Calendar file ready: ${nb} booking reminder${nb === 1 ? '' : 's'} (a day before and 15 minutes before each opens) plus each campground stay. Open it to add it to Apple, Google or Outlook calendar.` : r === 'declined' ? 'Calendar file not saved.' : 'This view couldn’t save the file; use the Google Calendar links below.') + (nb ? '' : ' Every campground on this trip is already bookable or first-come, so there are no booking reminders, just the stays.') + (g ? `<ul class="gl">${g}</ul>` : '') };
  redraw();
});
// opening a shared link
function openFromHash(h) {
  let m = h && h.match(/^#plan-[a-z0-9]+-d(\d{4})(\d\d)(\d\d)$/);
  if (m) { const d = `${m[1]}-${m[2]}-${m[3]}`, f = document.getElementById('tdFrom'); if (d >= today() && f) { f.value = d; f.dispatchEvent(new Event('change')); } return; }
  m = h && h.match(/^#trip-([0-9A-Za-z]{10,4000})$/); if (!m) return;
  let o; try { o = JSON.parse(dec62(m[1])); } catch (e) { return; }
  if (!o || !o.R || !Array.isArray(o.R.camps)) return;
  const camps = o.R.camps.filter(id => CAMP[id] && STOPI[CAMP[id].stop] != null); if (!camps.length) return;
  if (o.s && Array.isArray(o.s.ll)) setStart(String(o.s.name || 'Shared start').slice(0, 60), o.s.ll);
  Object.assign(R, { camps, mine: Array.isArray(o.R.mine) ? o.R.mine.filter(Number.isInteger) : [], nights: o.R.nights && typeof o.R.nights === 'object' ? o.R.nights : {}, loop: o.R.loop !== false, order: o.R.order === 'mine' ? 'mine' : 'best', start: typeof o.R.start === 'string' ? o.R.start : '' });
  syncMine(); saveR();
  const P = plan(), name = String(o.n || 'Shared trip').slice(0, 80), same = MT.find(x => x.name === name && JSON.stringify(x.R.camps) === JSON.stringify(camps));
  if (!same) { const nm = MT.some(x => x.name === name) ? name + ' (shared)' : name; MT.unshift({ id: Date.now().toString(36), name: nm, saved: today(), R: JSON.parse(JSON.stringify({ camps: R.camps, mine: R.mine, nights: R.nights, loop: R.loop, order: R.order, start: R.start })), st: o.s || null, stops: P.stops.length, nights: P.nights, names: P.stops.map(x => RB.names[x.s]) }); saveMT(); }
  rbMsg = `Opened the shared trip “${name}”${same ? '' : ' and added it to My trips'}.`;
  setView('route');
}
setTimeout(() => openFromHash(window.VLLastHash || location.hash), 0);
window.addEventListener('hashchange', () => openFromHash(window.VLLastHash || location.hash));
// ---- My trips sync between devices (signed in to the claude.ai page)
let mtPush = null;
window.VLSyncMT = () => { if (!db || !uid || !canWrite) return; clearTimeout(mtPush); mtPush = setTimeout(async () => { try { await db.doc('mytrips/' + uid).set({ trips: MT.map(({ sy, ...t }) => t), updated: new Date().toISOString() }); MT.forEach(t => { t.sy = 1; }); try { localStorage.setItem('vl_mytrips', JSON.stringify(MT)); } catch (e) {} } catch (e) {} }, 400); };
function mergeMT(rem) {
  const fresh = MT.filter(t => !t.sy), ids = new Set(fresh.map(t => t.id));
  MT = [...fresh, ...rem.filter(t => t && t.id && t.R && !ids.has(t.id)).map(t => ({ ...t, sy: 1 }))];
  try { localStorage.setItem('vl_mytrips', JSON.stringify(MT)); } catch (e) {}
  if (fresh.length) window.VLSyncMT();
  render();
}
// ---- fire, closure and campfire alerts for each stop
const ROADS = { CA: ['Caltrans QuickMap', 'https://quickmap.dot.ca.gov/'], NV: ['NVroads', 'https://www.nvroads.com/'], OR: ['TripCheck', 'https://www.tripcheck.com/'], WA: ['WSDOT travel map', 'https://wsdot.com/travel/real-time/map/'], ID: ['Idaho 511', 'https://511.idaho.gov/'], UT: ['UDOT Traffic', 'https://udottraffic.utah.gov/'], AZ: ['AZ511', 'https://www.az511.gov/'], CO: ['COtrip', 'https://www.cotrip.org/'], WY: ['WYDOT road info', 'https://www.wyoroad.info/'], MT: ['Montana 511', 'https://www.511mt.net/'], NM: ['NMRoads', 'https://nmroads.com/'], AK: ['Alaska 511', 'https://511.alaska.gov/'], BC: ['DriveBC', 'https://www.drivebc.ca/'], AB: ['Alberta 511', 'https://511.alberta.ca/'], YT: ['Yukon 511', 'https://511yukon.ca/'] };
const RMCC = ['Rocky Mountain fire restrictions', 'https://gacc.nifc.gov/rmcc/fire_restrictions.php'];
const FIRE = { CA: [['California campfire permit (free)', 'https://www.readyforwildfire.org/permits/'], ['BLM California restrictions', 'https://www.blm.gov/programs/fire/regional-info/california/fire-restrictions']], OR: [['Oregon fire restrictions', 'https://www.oregon.gov/odf/fire/pages/restrictions.aspx']], ID: [['Idaho fire restrictions finder', 'https://www.idl.idaho.gov/fire-management/fire-restrictions-finder/']], CO: [RMCC], WY: [RMCC], SD: [RMCC], NE: [RMCC], KS: [RMCC], NM: [['New Mexico fire restrictions', 'https://emnrd.state.nm.us/sfd/find-current-fire-restrictions/']], UT: [['BLM Utah fire restrictions', 'https://blm.gov/Utah/fire']], ND: [['North Dakota burn restrictions', 'https://ndresponse.gov/burn-ban-restrictions-fire-danger-maps']], AB: [['Alberta fire bans', 'https://www.albertafirebans.ca/']], BC: [['BC fire bans', 'https://www2.gov.bc.ca/gov/content/safety/wildfire-status/prevention/fire-bans-and-restrictions']] };
const WEST = new Set(['NV', 'WA', 'MT', 'AZ', 'AK']);
const CAN = new Set(['AB', 'BC', 'YT']);
const llOfStop = n => STOPI[n] != null ? RB.ll[STOPI[n]] : AL.ll[n] || null;
const AC = {};
function haversineMi(a, b) { const t = Math.PI / 180, x = Math.sin((b[1] - a[1]) * t / 2) ** 2 + Math.cos(a[1] * t) * Math.cos(b[1] * t) * Math.sin((b[0] - a[0]) * t / 2) ** 2; return 3959 * 2 * Math.asin(Math.sqrt(x)); }
async function liveAlerts(name) {
  const ll = llOfStop(name), st = AL.st[name], np = AL.np[name]; if (!ll) return null;
  const k = 'vl_al_' + name; try { const c = JSON.parse(sessionStorage.getItem(k) || 'null'); if (c && Date.now() - c.t < 20 * 6e4) return c.d; } catch (e) {}
  const get = u => fetch(u).then(r => r.ok ? r.json() : Promise.reject(r.status));
  const us = !CAN.has(st);
  const [w, f, n] = await Promise.allSettled([
    us ? get(`https://api.weather.gov/alerts/active?point=${ll[1].toFixed(4)},${ll[0].toFixed(4)}`) : Promise.reject('n/a'),
    us ? get(`https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/WFIGS_Incident_Locations_Current/FeatureServer/0/query?where=1%3D1&geometry=${ll[0]},${ll[1]}&geometryType=esriGeometryPoint&inSR=4326&distance=30&units=esriSRUnit_StatuteMile&outFields=IncidentName,IncidentSize,PercentContained,IncidentTypeCategory,FireDiscoveryDateTime&returnGeometry=true&outSR=4326&f=json`) : Promise.reject('n/a'),
    np ? get(`https://developer.nps.gov/api/v1/alerts?parkCode=${np}&limit=6&api_key=DEMO_KEY`) : Promise.reject('n/a')]);
  const d = { ok: w.status === 'fulfilled' || f.status === 'fulfilled' || n.status === 'fulfilled', us,
    wx: w.status === 'fulfilled' ? (w.value.features || []).map(x => x.properties).map(x => [x.event, x.ends || x.expires || '', x.severity]).slice(0, 5) : null,
    fires: f.status === 'fulfilled' && !f.value.error ? (f.value.features || []).map(x => ({ n: x.attributes.IncidentName, a: x.attributes.IncidentSize, c: x.attributes.PercentContained, rx: x.attributes.IncidentTypeCategory === 'RX', mi: x.geometry ? Math.round(haversineMi(ll, [x.geometry.x, x.geometry.y])) : null })).sort((a, b) => a.rx - b.rx || (a.mi || 99) - (b.mi || 99)) : null,
    nps: n.status === 'fulfilled' ? (n.value.data || []).map(a => [a.category, a.title, a.url]).slice(0, 5) : null };
  if (d.ok) try { sessionStorage.setItem(k, JSON.stringify({ t: Date.now(), d })); } catch (e) {}
  return d;
}
const FIREWX = /red flag|fire weather|smoke|air quality|extreme fire/i;
function liveHtml(name, d) {
  if (!d || !d.ok) return `<p class="soft">${navigator.onLine === false ? 'You’re offline, so live alerts can’t load. The links below work once you have signal.' : 'Live alerts couldn’t load right now; use the links below.'}</p>`;
  let h = '';
  if (d.fires) {
    const wf = d.fires.filter(x => !x.rx), rx = d.fires.filter(x => x.rx);
    h += wf.length ? `<div class="alrow bad"><b>${wf.length} active wildfire${wf.length > 1 ? 's' : ''} within 30 miles</b><ul>${wf.slice(0, 4).map(x => `<li>${esc(x.n)}${x.a ? ` · ${Math.round(x.a).toLocaleString()} acres` : ''}${x.c != null ? ` · ${x.c}% contained` : ''}${x.mi != null ? ` · ${x.mi} mi away` : ''}</li>`).join('')}</ul></div>` : `<div class="alrow ok">No active wildfires reported within 30 miles.</div>`;
    if (rx.length) h += `<div class="alrow soft">${rx.length} prescribed burn${rx.length > 1 ? 's' : ''} nearby (planned, so expect some smoke).</div>`;
  }
  if (d.wx) h += d.wx.length ? `<div class="alrow ${d.wx.some(x => FIREWX.test(x[0])) ? 'bad' : 'warn'}"><b>Weather alerts here now</b><ul>${d.wx.map(x => `<li>${esc(x[0])}${x[1] ? ` until ${esc(new Date(x[1]).toLocaleString('en-US', { weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric' }))}` : ''}</li>`).join('')}</ul></div>` : `<div class="alrow ok">No weather alerts here right now (no red flag warning).</div>`;
  if (d.nps) h += d.nps.length ? `<div class="alrow ${d.nps.some(x => /closure|danger/i.test(x[0])) ? 'warn' : ''}"><b>Park alerts</b><ul>${d.nps.map(x => `<li><span class="alcat">${esc(x[0])}</span> ${/^https:\/\//.test(x[2] || '') ? `<a href="${esc(x[2])}" target="_blank" rel="noopener">${esc(x[1])} ↗</a>` : esc(x[1])}</li>`).join('')}</ul></div>` : `<div class="alrow ok">No park alerts posted right now.</div>`;
  return h + `<p class="soft alnote">These are today’s conditions. Check again a few days before you go.</p>`;
}
function fillAlerts() {
  if (!ON_SITE) return;
  document.querySelectorAll('[data-allive]:not([data-done])').forEach(el => {
    el.dataset.done = '1'; const name = el.dataset.allive;
    if (AC[name]) { el.innerHTML = liveHtml(name, AC[name]); return; }
    liveAlerts(name).then(d => { if (d && d.ok) AC[name] = d; document.querySelectorAll(`[data-allive="${CSS.escape(name)}"]`).forEach(x => { x.innerHTML = liveHtml(name, d); }); }).catch(() => { el.innerHTML = liveHtml(name, null); });
  });
}
new MutationObserver(() => fillAlerts()).observe(document.body, { childList: true, subtree: true });
window.VLAlerts = (p, L) => {
  const g = p.legs[L], name = g.to, st = AL.st[name], np = AL.np[name], ll = llOfStop(name);
  let h = ON_SITE ? `<div class="allive" data-allive="${esc(name)}"><p class="soft">Checking current fires, weather alerts${np ? ' and park alerts' : ''}…</p></div>` : `<p class="soft">Live fire, red-flag and park alerts show in the <a href="${esc(SITE_URL + '#plan-' + p.key.toLowerCase())}" target="_blank" rel="noopener">web app ↗</a>. Quick links:</p>`;
  const links = [['Fire and smoke map', 'https://fire.airnow.gov/']];
  if (ll && !CAN.has(st)) links.push(['Forecast and warnings here', `https://forecast.weather.gov/MapClick.php?lat=${ll[1].toFixed(4)}&lon=${ll[0].toFixed(4)}`]);
  if (np) links.push(['Park closures and conditions', `https://www.nps.gov/${np}/planyourvisit/conditions.htm`]);
  links.push(ROADS[st] ? ['Road closures: ' + ROADS[st][0], ROADS[st][1]] : ['Road closures by state', 'https://www.fhwa.dot.gov/trafficinfo/']);
  h += `<ul class="allinks">${links.map(([t, u]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)} ↗</a></li>`).join('')}</ul>`;
  const fr = FIRE[st] || (WEST.has(st) ? [['BLM fire restrictions by state', 'https://www.blm.gov/programs/public-safety-and-fire/fire/state-info']] : []);
  const camp = (g.book || [])[0];
  h += `<div class="alfire"><b>Campfires</b> ${st === 'CA' ? 'In California you need a free campfire permit for fires and stoves outside developed campgrounds on federal land, and national forests often restrict fires from summer into late fall.' : CAN.has(st) ? 'Provincial fire bans can cover campground fire pits too.' : 'Fire bans change with the weather.'} Stage 1 restrictions usually still allow fires in campground rings; Stage 2 usually bans all campfires, though gas stoves with a shut-off valve are often allowed. ${camp ? `The campground’s <a href="${esc(camp.u)}" target="_blank" rel="noopener">booking page ↗</a> posts its own fire bans and closures.` : 'Ask the camp host on arrival.'}${fr.length ? `<ul class="allinks">${fr.map(([t, u]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)} ↗</a></li>`).join('')}</ul>` : ''}</div>`;
  return h;
};
