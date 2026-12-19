// Photos for stops, must-sees and hikes (free-licensed, Wikimedia Commons). window.VLPH = {s:{stop:i}, t:{todo:i}, h:{hike:i}, a:[[src,by,lic,page,w,h],...]}
(function () {
  const PH = window.VLPH; if (!PH) return;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const st = document.createElement('style');
  st.textContent = `
.ph-hero{position:relative;margin:10px 0 12px;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:#1a140d;aspect-ratio:3/2;cursor:zoom-in}
.ph-hero img,.ph-hero .ph-pic{width:100%;height:100%;object-fit:cover;display:block}
.ph-pic{display:inline-block;background-repeat:no-repeat;background-color:#1a140d}
.ph-hero figcaption,.ph-cr{position:absolute;left:0;right:0;bottom:0;padding:16px 10px 5px;font-size:11px;line-height:1.3;color:#f3e6c0;background:linear-gradient(transparent,rgba(0,0,0,.72));text-align:right}
.ph-hero figcaption b{float:left;font-size:13px}
.ph-li{display:flex;gap:10px;align-items:center}
.ph-th{flex:none;width:66px;height:44px;border-radius:7px;object-fit:cover;border:1px solid var(--line);cursor:zoom-in;background:#1a140d}
.hk li .ph-th{width:100%;height:auto;aspect-ratio:3/2;margin:0 0 8px;display:block;border-radius:9px}
.ph-strip{display:flex;gap:8px;overflow-x:auto;padding:2px 0 8px;scroll-snap-type:x mandatory}
.ph-strip img,.ph-strip .ph-pic{flex:none;width:150px;height:100px;object-fit:cover;border-radius:8px;border:1px solid var(--line);cursor:zoom-in;scroll-snap-align:start}
.ph-box{position:fixed;inset:0;z-index:99;background:rgba(10,7,4,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:20px;cursor:zoom-out}
.ph-box img{max-width:min(1200px,96vw);max-height:80vh;border-radius:10px;object-fit:contain}
.ph-box .ph-pic{width:min(960px,94vw,calc(80vh * 1.5));aspect-ratio:3/2;border-radius:10px}
.ph-box p{color:#f3e6c0;font-size:14px;margin:10px 0 0;text-align:center;max-width:900px}
.ph-box a{color:#eab04a}
.legs .ph-mini{width:34px;height:34px;border-radius:6px;object-fit:cover;flex:none;margin-left:auto;border:1px solid var(--line)}
@media (max-width:600px){.ph-th{width:60px;height:40px}.ph-strip img,.ph-strip .ph-pic{width:126px;height:84px}}`;
  document.head.appendChild(st);
  const A = i => PH.a[i];
  const credit = a => `Photo: ${esc(a[1] || 'Wikimedia Commons')} · ${esc(a[2])}`;
  // a photo is either a URL or "sheet.jpg#k": slot k of a 4-photo vertical sheet (the Claude page holds at most 512 files)
  const pic = (a, cls, label, attrs) => { const m = /^(.*)#(\d)$/.exec(a[0]);
    if (!m) return `<img class="${cls}" src="${esc(a[0])}" alt="${esc(label)}" loading="lazy" decoding="async"${attrs || ''}>`;
    return `<span class="${cls} ph-pic" role="img" aria-label="${esc(label)}" style="background-image:url('${esc(m[1])}');background-size:100% 400%;background-position:0 ${(+m[2] * 100 / 3).toFixed(3)}%"${attrs || ''}></span>`; };
  const img = (i, cls, label) => pic(A(i), cls, label, ` data-ph="${i}" data-phl="${esc(label)}"`);
  const norm = s => String(s || '').toLowerCase().replace(/\s+/g, ' ').trim();
  const TK = {}; Object.keys(PH.t).forEach(k => TK[norm(k)] = PH.t[k]);
  const HK = {}; Object.keys(PH.h).forEach(k => HK[norm(k)] = PH.h[k]);
  const findItem = txt => { let n = norm(txt); for (let k = 0; k < 2; k++) { const m = n.match(/^([a-z ]{3,24}):\s+(.*)$/); if (m && TK[n] == null) n = m[2]; } if (TK[n] != null) return TK[n]; for (const k in HK) if (n.startsWith(k)) return HK[k]; for (const k in TK) if (n.startsWith(k.slice(0, 40))) return TK[k]; return null; };
  window.VLPhotoFor = name => PH.s[name];
  window.VLPhotoHero = (name, label) => { const i = PH.s[name]; if (i == null) return ''; const a = A(i); return `<figure class="ph-hero" data-ph="${i}" data-phl="${esc(label || name)}">${pic(a, '', label || name)}<figcaption><b>${esc(label || name)}</b>${credit(a)}</figcaption></figure>`; };
  // decorate the trip panel after it draws
  window.VLPhotos = function (panel, p, L, T) {
    const g = p.legs[L], last = L === p.legs.length - 1;
    const h3 = panel.querySelector('.detail h3');
    if (h3 && !last) { const dd = h3.nextElementSibling; (dd || h3).insertAdjacentHTML('afterend', window.VLPhotoHero(g.to)); }
    const seen = new Set([PH.s[g.to]]);
    panel.querySelectorAll('.detail dl dd > ul, .detail .dday > ul').forEach(ul => { if (ul.nextElementSibling && ul.nextElementSibling.classList.contains('ph-strip')) return; const ims = []; ul.querySelectorAll('li').forEach(li => { const t = li.textContent, i = findItem(t); if (i == null || seen.has(i)) return; seen.add(i); ims.push(img(i, '', t.replace(/^[A-Za-z ]{3,24}:\s+/, ''))); }); if (ims.length) ul.insertAdjacentHTML('afterend', `<div class="ph-strip">${ims.join('')}</div>`); });
    panel.querySelectorAll('ul.hk > li').forEach(li => { const b = li.querySelector('.t b'); if (!b || li.querySelector('.ph-th')) return; const i = PH.h[b.textContent]; if (i == null) return; li.insertAdjacentHTML('afterbegin', img(i, 'ph-th', b.textContent)); });
  };
  // lightbox
  document.addEventListener('click', e => {
    const t = e.target.closest('[data-ph]'); if (!t) return;
    const box = document.querySelector('.ph-box'); if (box) return;
    e.preventDefault(); e.stopPropagation();
    const a = A(+t.dataset.ph), d = document.createElement('div'); d.className = 'ph-box';
    d.innerHTML = `${pic(a, '', t.dataset.phl)}<p><b>${esc(t.dataset.phl)}</b><br>${credit(a)} · <a href="${esc(a[3])}" target="_blank" rel="noopener">Source and license ↗</a></p>`;
    d.addEventListener('click', ev => { if (!ev.target.closest('a')) d.remove(); });
    document.addEventListener('keydown', function k(ev) { if (ev.key === 'Escape') { d.remove(); document.removeEventListener('keydown', k); } });
    document.body.appendChild(d);
  }, true);
})();
if (window.VL && window.VL.redraw) try { window.VL.redraw(); } catch (e) {}
