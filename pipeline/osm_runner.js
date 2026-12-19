window.__osm = {done:0, total:0, res:[], err:[]};
(async () => {
const ITEMS = __ITEMS__;
const W = window.__osm; W.total = ITEMS.length;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const esc = s => s.replace(/\\/g,'\\\\').replace(/"/g,'\\"');
async function q(ql) {
  for (let t = 0; t < 4; t++) {
    try {
      const r = await fetch('/api/interpreter', {method:'POST', body:'data=' + encodeURIComponent(ql)});
      if (r.status === 200) return await r.json();
      await sleep(5000 * (t + 1));
    } catch (e) { await sleep(5000); }
  }
  throw new Error('overpass failed');
}
const R = 6371000, rad = d => d*Math.PI/180;
const dist = (a,b) => { const x = rad(b[0]-a[0])*Math.cos(rad((a[1]+b[1])/2)), y = rad(b[1]-a[1]); return R*Math.hypot(x,y); };
function dp(pts, tol) { if (pts.length < 3) return pts; let md=0, idx=0; const a=pts[0], b=pts[pts.length-1];
  for (let i=1;i<pts.length-1;i++){ const p=pts[i]; const ab=dist(a,b)||1e-9; const d=Math.abs(((b[0]-a[0])*Math.cos(rad(a[1]))*(a[1]-p[1])-(a[0]-p[0])*Math.cos(rad(a[1]))*(b[1]-a[1])))*Math.PI/180*R/ab; if(d>md){md=d;idx=i;} }
  if (md > tol) return dp(pts.slice(0, idx+1), tol).slice(0,-1).concat(dp(pts.slice(idx), tol)); return [a,b]; }
function enc(pts){ let out='', pl=0, pg=0; const e=v=>{v=v<0?~(v<<1):(v<<1); let s=''; while(v>=0x20){s+=String.fromCharCode((0x20|(v&0x1f))+63); v>>=5;} return s+String.fromCharCode(v+63);};
  for (const [lon,lat] of pts){ const la=Math.round(lat*1e5), lo=Math.round(lon*1e5); out+=e(la-pl)+e(lo-pg); pl=la; pg=lo; } return out; }
for (const [n, mi, T, D, cx, cy] of ITEMS) {
  const out = {n, d:null, l:[]};
  try {
    let anchor = [cx, cy];
    if (D) {
      const j = await q(`[out:json][timeout:25];(node(around:90000,${cy},${cx})["name"~"${esc(D)}",i];way(around:90000,${cy},${cx})["name"~"${esc(D)}",i];);out center 40;`);
      let best=null, bd=1e12;
      for (const el of j.elements) { const p = el.type==='node' ? [el.lon, el.lat] : (el.center ? [el.center.lon, el.center.lat] : null); if (!p) continue; const d=dist(p,[cx,cy]); if (d<bd){bd=d;best=p;} }
      if (best) { out.d = [+best[0].toFixed(5), +best[1].toFixed(5)]; anchor = best; }
      await sleep(1200);
    }
    if (T) {
      const r = out.d ? Math.max(1500, mi*1609/2 + 800) : 70000;
      const j = await q(`[out:json][timeout:25];way(around:${Math.round(r)},${anchor[1]},${anchor[0]})["highway"~"path|footway|track|steps|bridleway|pedestrian|cycleway"]["name"~"${esc(T)}",i];out geom;`);
      let ways = j.elements.filter(e=>e.geometry).map(e=>({nodes:e.nodes, g:e.geometry.map(p=>[p.lon,p.lat])}));
      // connected components via shared nodes
      const comp = ways.map((_,i)=>i); const find=i=>comp[i]===i?i:(comp[i]=find(comp[i]));
      const byNode = {}; ways.forEach((w,i)=>w.nodes.forEach(nd=>{ if(byNode[nd]!==undefined) comp[find(i)]=find(byNode[nd]); else byNode[nd]=i; }));
      const groups = {}; ways.forEach((w,i)=>{ (groups[find(i)] ||= []).push(w); });
      let bestG=null, bgd=1e12;
      for (const g of Object.values(groups)) { let md=1e12; for (const w of g) for (const p of w.g) md=Math.min(md, dist(p, anchor)); if (md<bgd){bgd=md;bestG=g;} }
      if (bestG && bgd < (out.d ? 3000 : 70000)) {
        const lim = (mi*1609/2 + 1200) * 1.3;
        const a2 = out.d ? anchor : bestG[0].g[0];
        for (const w of bestG) {
          let seg=[];
          for (const p of w.g) { if (!out.d || dist(p, a2) <= lim) seg.push(p); else { if (seg.length>1) out.l.push(enc(dp(seg,12))); seg=[]; } }
          if (seg.length>1) out.l.push(enc(dp(seg,12)));
        }
      }
      await sleep(1200);
    }
  } catch (e) { W.err.push(n + ': ' + e.message); }
  W.res.push(out); W.done++;
  try { localStorage.setItem('osm_res', JSON.stringify(W.res)); } catch(e) {}
}
W.finished = true;
})();
'started';
