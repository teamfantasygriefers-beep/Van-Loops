// ---------- Itinerary builder: pick a trip, then edit each day (times, order, add/remove), export to calendar or copy ----------
let ITIN = {}; try { ITIN = JSON.parse(localStorage.getItem('vl_itin') || '{}') || {}; } catch (e) {}
let itKey = (() => { try { return localStorage.getItem('vl_itin_key') || ''; } catch (e) { return ''; } })(), itAdd = null, itMsg = '', itDrag = null;
const saveItin = () => { try { localStorage.setItem('vl_itin', JSON.stringify(ITIN)); localStorage.setItem('vl_itin_key', itKey); } catch (e) {} };
const IKIND = { plan: 'Plan', drive: 'Drive', must: 'Must see', hike: 'Hike', eat: 'Eat', kid: 'With the kid', hist: 'History', note: 'Note', leave: 'Before you leave' };
const iid = () => Math.random().toString(36).slice(2, 9);
const kindOf = t => /^Drive\b/i.test(t) ? 'drive' : /hike|trail|loop\b|walk/i.test(t) ? 'hike' : /lunch|dinner|breakfast|eat|café|cafe|bakery|pizza|taco/i.test(t) ? 'eat' : 'plan';
const itSig = p => p.legs.map((g, i) => loopNights(p, i)).join(',');
function itSuggest(p) {
  return loopDays(p).map(x => ({ stop: x.stop, title: x.title, items: x.items.map(t => ({ id: iid(), text: t, time: '', kind: kindOf(t) })).concat(x.leave ? [{ id: iid(), text: x.leave, time: '', kind: 'leave' }] : []) }));
}
function itGet(p) {
  const cur = ITIN[p.key], sug = itSuggest(p), sig = itSig(p);
  if (!cur) { ITIN[p.key] = { sig, days: sug }; return ITIN[p.key]; }
  if (cur.sig !== sig) {
    // nights changed: keep edited days by position, fill new days from the suggestions, drop extra days
    cur.days = sug.map((s, i) => cur.days[i] && cur.days[i].stop === s.stop ? Object.assign(cur.days[i], { title: s.title }) : s);
    cur.sig = sig; itMsg = 'Your nights changed, so the days were re-matched to the stops. Days you edited at the same stop were kept.';
  }
  return cur;
}
function itOptions(p, d) {
  const g = p.legs[d.stop], first = !p.legs.slice(0, d.stop).length || ITIN[p.key].days.findIndex(x => x.stop === d.stop) === ITIN[p.key].days.indexOf(d);
  const last = d.stop === p.legs.length - 1, o = [];
  if (first) { o.push(['drive', `Drive ${g.frm} → ${last ? (p.homeName || 'home') : g.to} (${g.drive.split(' · ')[0]})`]); (HI.W[p.key + '|' + d.stop] || []).forEach(i => o.push(['hist', `Stop on the drive: ${HI.T[i][0]}`])); }
  if (!last) {
    mustSee(g.to).forEach(t => o.push(['must', t]));
    ((g.hk && g.hk.list) || []).filter(h => !K || h.kid).slice(0, 8).forEach(h => o.push(['hike', `Hike: ${h.n}${h.mi ? ` (${h.mi} mi)` : ''}`]));
    (g.todo || []).forEach(t => o.push(['kid', t]));
    (HI.S[g.to] || []).forEach(([i]) => o.push(['hist', `Visit ${HI.T[i][0]}`]));
  }
  (g.eat || []).forEach(t => o.push(['eat', t]));
  const have = new Set(d.items.map(x => x.text));
  return o.filter(([, t]) => !have.has(t));
}
const fmtDay = (i) => TD.from ? fmtShort(addDays(TD.from, i)) : '';
const to12 = t => { if (!t) return ''; const [h, m] = t.split(':').map(Number); return `${(h % 12) || 12}:${String(m).padStart(2, '0')} ${h < 12 ? 'AM' : 'PM'}`; };
function drawItin() {
  const el = document.getElementById('vItin'); if (!el) return;
  const groups = {}; D.plans.forEach(p => { (groups[p.group] = groups[p.group] || []).push(p); });
  if (!D.plans.some(p => p.key === itKey)) itKey = (D.plans[window.VL && VL.cur ? VL.cur()[0] : 0] || D.plans[0]).key;
  const p = D.plans.find(x => x.key === itKey), it = itGet(p);
  let h = `<h2>Itinerary builder</h2><p class="lead">Pick a trip and shape each day: set times, reorder, drop what you won't do and add must-sees, hikes, food, kid stops and history from that day's stop. It saves on this device as you go.</p>
  <div class="itbar"><label>Trip <select id="itPlan">${Object.entries(groups).map(([gname, ps]) => `<optgroup label="${esc((window.VLGroupLabel && VLGroupLabel(gname)) || gname)}">${ps.map(x => `<option value="${esc(x.key)}"${x.key === itKey ? ' selected' : ''}>${esc(x.name)} (${esc(x.nights)})</option>`).join('')}</optgroup>`).join('')}</select></label>
  <span class="itdates">${TD.from ? `Starts <b>${esc(fmtShort(TD.from))}</b> (from Trip dates at the top)` : 'Add Trip dates at the top to put real dates on each day.'}</span></div>
  <div class="itact"><button class="lnk" data-itcal>Add to calendar</button><button class="lnk" data-itcopy>Copy as text</button><button class="lnk" data-itshow>See this trip on the map</button><button class="lnk" data-itreset>Reset to the suggested plan</button></div>
  ${itMsg ? `<div class="tmsg" role="status">${itMsg}</div>` : ''}`;
  it.days.forEach((d, di) => {
    const opts = itAdd === di ? itOptions(p, d) : [];
    h += `<section class="itday" data-day="${di}"><div class="itdh"><span class="dn">Day ${di + 1}</span><b>${esc(d.title)}</b>${fmtDay(di) ? `<span class="itdt">${esc(fmtDay(di))}</span>` : ''}<button class="lnk itsort" data-itsort="${di}" title="Put timed items in order">Sort by time</button></div>
    <ol class="itlist" data-day="${di}">${d.items.map((x, k) => `<li class="itrow k-${esc(x.kind)}" draggable="true" data-day="${di}" data-k="${k}"><span class="itgrip" aria-hidden="true">⋮⋮</span><input class="ittime" type="time" value="${esc(x.time)}" aria-label="Time" data-day="${di}" data-k="${k}"><span class="itkind">${esc(IKIND[x.kind] || 'Plan')}</span><input class="ittext" value="${esc(x.text)}" aria-label="Item" data-day="${di}" data-k="${k}"><span class="itbtns"><button data-itmv="${di}|${k}|-1" aria-label="Move up"${k === 0 ? ' disabled' : ''}>↑</button><button data-itmv="${di}|${k}|1" aria-label="Move down"${k === d.items.length - 1 ? ' disabled' : ''}>↓</button><button data-itdel="${di}|${k}" aria-label="Remove">✕</button></span></li>`).join('') || '<li class="itempty">Nothing planned yet: a rest day, or add something below.</li>'}</ol>
    ${itAdd === di ? `<div class="itadd"><div class="itaddh">Add to day ${di + 1}</div><div class="itchips">${opts.map(([k, t], n) => `<button class="itchip k-${k}" data-itpick="${di}|${n}"><span>${esc(IKIND[k])}</span> ${esc(t.length > 90 ? t.slice(0, 88) + '…' : t)}</button>`).join('') || '<span class="soft">Everything suggested for this stop is already in the day.</span>'}</div>
      <form class="itcustom" data-day="${di}"><input type="time" name="time" aria-label="Time"><input name="text" placeholder="Your own item, e.g. Nap time, Ice cream in town" aria-label="Your own item" maxlength="200"><button>Add</button></form><button class="lnk" data-itaddclose>Done adding</button></div>` : `<button class="lnk itaddb" data-itadd="${di}">+ Add to this day</button>`}</section>`;
  });
  el.innerHTML = h;
  el._opts = itAdd != null ? itOptions(p, it.days[itAdd]) : [];
}
const itP = () => D.plans.find(x => x.key === itKey);
const itSave = (redraw = true) => { saveItin(); if (redraw) drawItin(); };
function itText(p, it) {
  return `${p.name}\n` + it.days.map((d, i) => `\nDay ${i + 1}${fmtDay(i) ? ' (' + fmtDay(i) + ')' : ''}: ${d.title}\n` + d.items.map(x => `  ${x.time ? to12(x.time) + '  ' : '- '}${x.text}`).join('\n')).join('\n');
}
function itIcs(p, it) {
  const now = icsT(new Date()), L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Road Trip Planner//EN', 'CALSCALE:GREGORIAN', 'X-WR-CALNAME:' + icsEsc(p.name + ' itinerary')];
  it.days.forEach((d, i) => {
    const day = addDays(TD.from, i), untimed = d.items.filter(x => !x.time);
    L.push('BEGIN:VEVENT', `UID:${p.key}-it-${i}-${ymd(TD.from)}@road-trip-planner`, 'DTSTAMP:' + now, 'SUMMARY:' + icsEsc(`Day ${i + 1}: ${d.title}`), 'DESCRIPTION:' + icsEsc(d.items.map(x => (x.time ? to12(x.time) + ' ' : '- ') + x.text).join('\n')), 'DTSTART;VALUE=DATE:' + ymd(day), 'DTEND;VALUE=DATE:' + ymd(addDays(day, 1)), 'TRANSP:TRANSPARENT', 'END:VEVENT');
    d.items.filter(x => x.time).forEach((x, k) => { const [hh, mm] = x.time.split(':'); const st = `${ymd(day)}T${hh}${mm}00`, endH = String(Math.min(23, +hh + 1)).padStart(2, '0');
      L.push('BEGIN:VEVENT', `UID:${p.key}-it-${i}-${x.id}@road-trip-planner`, 'DTSTAMP:' + now, 'SUMMARY:' + icsEsc(x.text.length > 70 ? x.text.slice(0, 68) + '…' : x.text), 'DESCRIPTION:' + icsEsc(x.text), 'DTSTART:' + st, 'DTEND:' + `${ymd(day)}T${endH}${mm}00`, 'END:VEVENT'); });
    void untimed;
  });
  L.push('END:VCALENDAR'); return L.map(fold).join('\r\n') + '\r\n';
}
document.addEventListener('click', async e => {
  const t = e.target; if (!t.closest) return;
  const go = t.closest('[data-itgo]'); if (go) { itKey = go.dataset.itgo; itAdd = null; itMsg = ''; saveItin(); setView('itin'); window.scrollTo(0, (document.getElementById('views') || document.body).getBoundingClientRect().top + scrollY - 10); return; }
  if (!t.closest('#vItin')) return;
  const p = itP(); if (!p) return; const it = itGet(p);
  const mv = t.closest('[data-itmv]'), del = t.closest('[data-itdel]'), add = t.closest('[data-itadd]'), pick = t.closest('[data-itpick]'), srt = t.closest('[data-itsort]');
  if (mv) { const [d, k, s] = mv.dataset.itmv.split('|').map(Number), a = it.days[d].items, j = k + s; if (j < 0 || j >= a.length) return; [a[k], a[j]] = [a[j], a[k]]; itMsg = ''; return itSave(); }
  if (del) { const [d, k] = del.dataset.itdel.split('|').map(Number); const x = it.days[d].items.splice(k, 1)[0]; itMsg = `Removed “${esc(x.text.slice(0, 60))}”. <button class="lnk" data-itundo="${d}|${k}">Undo</button>`; it._undo = x; return itSave(); }
  const un = t.closest('[data-itundo]'); if (un && it._undo) { const [d, k] = un.dataset.itundo.split('|').map(Number); it.days[d].items.splice(k, 0, it._undo); delete it._undo; itMsg = ''; return itSave(); }
  if (add) { itAdd = +add.dataset.itadd; itMsg = ''; drawItin(); const f = document.querySelector('.itadd'); if (f) f.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); return; }
  if (t.closest('[data-itaddclose]')) { itAdd = null; return drawItin(); }
  if (pick) { const [d, n] = pick.dataset.itpick.split('|').map(Number), o = document.getElementById('vItin')._opts[n]; if (!o) return; it.days[d].items.push({ id: iid(), text: o[1], time: '', kind: o[0] }); return itSave(); }
  if (srt) { const d = +srt.dataset.itsort, a = it.days[d].items, timed = a.filter(x => x.time).sort((x, y) => x.time.localeCompare(y.time)); let q = 0; it.days[d].items = a.map(x => x.time ? timed[q++] : x); return itSave(); }
  if (t.closest('[data-itreset]')) { if (!it._confirm) { it._confirm = 1; itMsg = 'This replaces your edits for this trip with the suggested plan. <button class="lnk" data-itreset>Yes, reset it</button>'; return drawItin(); } ITIN[p.key] = { sig: itSig(p), days: itSuggest(p) }; itMsg = 'Back to the suggested plan.'; return itSave(); }
  if (t.closest('[data-itshow]')) { setView('loops'); VL.pick(D.plans.indexOf(p), 0); document.body.classList.add('picked'); window.scrollTo({ top: 0, behavior: 'smooth' }); return; }
  if (t.closest('[data-itcopy]')) { const txt = itText(p, it); let ok = false; try { await navigator.clipboard.writeText(txt); ok = true; } catch (x) {} itMsg = ok ? 'Copied. Paste it into a note, message or email.' : `Copy it from here:<textarea class="itta" readonly onfocus="this.select()">${esc(txt)}</textarea>`; return drawItin(); }
  if (t.closest('[data-itcal]')) {
    if (!TD.from) { itMsg = 'Add your Trip dates at the top first; the calendar needs a start date.'; return drawItin(); }
    const r = await saveFile(p.name.replace(/[^\w ]+/g, '').trim().slice(0, 50) + ' itinerary.ics', itIcs(p, it));
    itMsg = r === 'saved' ? 'Calendar file ready: one all-day entry per day with the plan, plus an event for each item you gave a time. Open it to add it to your calendar.' : r === 'declined' ? 'Calendar file not saved.' : 'This view couldn’t save the file.'; return drawItin();
  }
});
document.addEventListener('change', e => {
  const t = e.target; if (!t.closest || !t.closest('#vItin')) return;
  if (t.id === 'itPlan') { itKey = t.value; itAdd = null; itMsg = ''; saveItin(); return drawItin(); }
  const p = itP(); if (!p) return; const it = itGet(p);
  if (t.classList.contains('ittime')) { it.days[+t.dataset.day].items[+t.dataset.k].time = t.value; return itSave(false); }
  if (t.classList.contains('ittext')) { const v = t.value.trim(); if (v) { it.days[+t.dataset.day].items[+t.dataset.k].text = v; itSave(false); } }
});
document.addEventListener('submit', e => {
  const f = e.target; if (!f.classList || !f.classList.contains('itcustom')) return; e.preventDefault();
  const p = itP(), it = itGet(p), v = Object.fromEntries(new FormData(f)), txt = String(v.text || '').trim(); if (!txt) return;
  it.days[+f.dataset.day].items.push({ id: iid(), text: txt, time: v.time || '', kind: 'note' }); itSave();
  const n = document.querySelector(`.itcustom[data-day="${f.dataset.day}"] input[name=text]`); if (n) n.focus();
});
// drag and drop between rows and days (desktop); the arrow buttons do the same on phones
document.addEventListener('dragstart', e => { const r = e.target.closest && e.target.closest('.itrow'); if (!r) return; itDrag = [+r.dataset.day, +r.dataset.k]; r.classList.add('dragging'); try { e.dataTransfer.effectAllowed = 'move'; e.dataTransfer.setData('text/plain', 'it'); } catch (x) {} });
document.addEventListener('dragend', () => { document.querySelectorAll('.itrow.dragging,.itover').forEach(x => x.classList.remove('dragging', 'itover')); itDrag = null; });
document.addEventListener('dragover', e => { if (!itDrag) return; const r = e.target.closest && (e.target.closest('.itrow') || e.target.closest('.itlist')); if (!r) return; e.preventDefault(); document.querySelectorAll('.itover').forEach(x => x.classList.remove('itover')); r.classList.add('itover'); });
document.addEventListener('drop', e => {
  if (!itDrag) return; const r = e.target.closest && (e.target.closest('.itrow') || e.target.closest('.itlist')); if (!r) return; e.preventDefault();
  const p = itP(), it = itGet(p), [d0, k0] = itDrag, x = it.days[d0].items.splice(k0, 1)[0];
  const d1 = +r.dataset.day; let k1 = r.classList.contains('itrow') ? +r.dataset.k : it.days[d1].items.length; if (d1 === d0 && k0 < k1 && r.classList.contains('itrow')) k1--;
  it.days[d1].items.splice(Math.max(0, k1), 0, x); itDrag = null; itMsg = ''; itSave();
});
