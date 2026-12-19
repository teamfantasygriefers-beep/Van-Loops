// ---------- Packing: a kit builder, the cooking plan and shopping runs per stop, and a packing list from the weather ----------
// Gear ids are the ones recipes.json lists in "gear" ("a|b" = either). Everything here is saved in this browser.
const KIT = {
  stove: ['Camp stove (1 or 2 burners)', 'cook'], fuel: ['Stove fuel (propane or butane)', 'cook'], skillet: ['Frying pan or skillet, 10–12 in', 'cook'], lid: ['Lid that fits the pan', 'cook'],
  pot: ['Cooking pot, 2–4 qt', 'cook'], kettle: ['Kettle', 'cook'], dutch: ['Dutch oven (cast iron)', 'cook'], grate: ['Grill grate for the fire ring', 'cook'], sticks: ['Roasting sticks or skewers', 'cook'],
  foil: ['Heavy-duty foil', 'cook'], tongs: ['Tongs', 'cook'], spatula: ['Spatula', 'cook'], knife: ['Chef’s knife', 'cook'], board: ['Cutting board', 'cook'], opener: ['Can opener', 'cook'],
  colander: ['Colander or strainer', 'cook'], bowl: ['Mixing bowl', 'cook'], jars: ['Jars or lidded containers', 'cook'], cooler: ['Cooler', 'cook'], fridge: ['12V fridge', 'cook'],
  dishes: ['Plates, bowls, cups and utensils', 'cook'], lighter: ['Lighter or matches', 'cook'], coffee: ['Coffee maker (pour-over, press or percolator)', 'cook'], wash: ['Wash basin, soap and sponge', 'cook'],
  water: ['Water jugs, 5 gal or more', 'cook'], filter: ['Water filter', 'cook'], trash: ['Trash and recycling bags', 'cook'],
  bags: ['Sleeping bags', 'sleep'], pads: ['Sleeping pads or a mattress', 'sleep'], pillows: ['Pillows', 'sleep'], kidsleep: ['Toddler sleep setup (travel crib or kid bag)', 'sleep'], heater: ['Safe indoor heater', 'sleep'],
  coalarm: ['CO and smoke alarm', 'sleep'], fan: ['12V fan or vent fan', 'sleep'], shades: ['Window covers', 'sleep'], tarp: ['Tarp or awning', 'sleep'],
  chairs: ['Camp chairs', 'camp'], table: ['Camp table', 'camp'], headlamps: ['Headlamps', 'camp'], lantern: ['Lantern', 'camp'], power: ['Power station or house battery', 'camp'], solar: ['Solar panel', 'camp'],
  carrier: ['Kid carrier backpack', 'kid'], kidchair: ['Kid camp chair', 'kid'], potty: ['Travel potty', 'kid'], kidpfd: ['Kid life jacket', 'kid'],
  firstaid: ['First aid kit', 'safety'], extinguisher: ['Fire extinguisher', 'safety'], inflator: ['Tire inflator and gauge', 'safety'], jump: ['Jump starter', 'safety'], chains: ['Tire chains or cables', 'safety'], bearspray: ['Bear spray', 'safety'],
  daypack: ['Daypacks', 'play'], bottles: ['Water bottles', 'play'], fishing: ['Fishing rods and tackle', 'play'], pfd: ['Adult life jackets', 'play'], binoculars: ['Binoculars', 'play'], bikes: ['Bikes and helmets', 'play']
};
const KITG = [['cook', 'Cooking and water'], ['sleep', 'Sleep and shelter'], ['camp', 'Camp'], ['kid', 'Kid'], ['safety', 'Safety and the van'], ['play', 'Activities']];
const KITPRE = {
  galley: ['stove', 'fuel', 'skillet', 'lid', 'pot', 'kettle', 'foil', 'tongs', 'spatula', 'knife', 'board', 'opener', 'colander', 'bowl', 'jars', 'cooler', 'dishes', 'lighter', 'coffee', 'wash', 'water', 'trash', 'bags', 'pads', 'pillows', 'shades', 'chairs', 'table', 'headlamps', 'lantern', 'firstaid', 'extinguisher', 'inflator', 'daypack', 'bottles'],
  basic: ['stove', 'fuel', 'skillet', 'pot', 'spatula', 'knife', 'cooler', 'dishes', 'lighter', 'water', 'trash', 'bags', 'pads', 'headlamps', 'firstaid']
};
let KS = { have: [], bag: 30, adults: 2, kids: 1, set: false };
try { const k = JSON.parse(localStorage.getItem('vl_kit') || 'null'); if (k && typeof k === 'object') KS = { have: Array.isArray(k.have) ? k.have.filter(x => KIT[x]) : [], bag: Math.max(-20, Math.min(60, +k.bag || 30)), adults: Math.max(1, Math.min(8, Math.round(+k.adults) || 2)), kids: Math.max(0, Math.min(8, Math.round(+k.kids) || 0)), set: !!k.set }; } catch (e) {}
const saveKit = () => { try { localStorage.setItem('vl_kit', JSON.stringify(KS)); } catch (e) {} };
let PK = {}; try { PK = JSON.parse(localStorage.getItem('vl_pack') || '{}') || {}; if (typeof PK !== 'object' || Array.isArray(PK)) PK = {}; } catch (e) { PK = {}; }
const savePK = () => { try { localStorage.setItem('vl_pack', JSON.stringify(PK)); } catch (e) {} };
const kitHas = id => KS.have.includes(id === 'fire' ? 'lighter' : id);
const reqOK = req => req.split('|').some(kitHas);
const recMissing = r => (r.gear || []).filter(q => !reqOK(q));
const reqLabel = q => q.split('|').map(g => g === 'fire' ? 'a campfire' : (KIT[g] || [g])[0].toLowerCase()).join(' or ');
window.VLRecNeeds = r => KS.set ? recMissing(r).map(reqLabel) : [];   // the itinerary's recipe picker marks what your kit can't make
// amounts: scaled from the recipe's 3 servings (two adults and a toddler) to who's eating
const famF = () => (KS.adults + 0.5 * KS.kids) / 2.5;
const UNITN = { cans: 'can', slices: 'slice', cloves: 'clove', packs: 'pack', pouches: 'pouch', boxes: 'box', ears: 'ear', leaves: 'leaf', packets: 'packet', cartons: 'carton', loaves: 'loaf', rolls: 'roll', bunches: 'bunch', bags: 'bag', sets: 'set' };
const COUNTU = new Set(['', 'can', 'slice', 'clove', 'pack', 'pouch', 'box', 'ear', 'leaf', 'packet', 'carton', 'loaf', 'roll', 'bunch', 'bag', 'set', 'pinch']);
const PLUR = { box: 'boxes', pouch: 'pouches', bunch: 'bunches', leaf: 'leaves', loaf: 'loaves' };
const fracTxt = v => { const w = Math.floor(v + 1e-6), f = v - w, fr = f < 0.13 ? '' : f < 0.29 ? '¼' : f < 0.42 ? '⅓' : f < 0.58 ? '½' : f < 0.71 ? '⅔' : f < 0.88 ? '¾' : ''; const ww = f >= 0.88 ? w + 1 : w; return (ww ? ww : '') + fr || '¼'; };
const amtTxt = (a, u) => { if (COUNTU.has(u)) { const n = Math.max(1, Math.ceil(a - 0.05)); return u === 'pinch' ? 'a pinch' : `${n}${u ? ' ' + (n > 1 ? PLUR[u] || u + 's' : u) : ''}`; } return `${fracTxt(a)} ${u}`; };
function recIngr(r, mult) {   // [{name, amt, unit, keep}] for one meal of this recipe
  const f = famF() * (mult || 1);
  return r.ing.map((nm, i) => { const q = (r.q || [])[i] || [1, '']; const u = UNITN[q[1]] || q[1]; return { name: nm, amt: q[0] * f, unit: u, keep: (r.k || [])[i] || 'p' }; });
}
// typical weather for a stop and dates: daily lows/highs and rain over the same dates in the last 3 years (Open-Meteo's archive, free, no key)
let WXC = {}; try { WXC = JSON.parse(localStorage.getItem('vl_wx') || '{}') || {}; } catch (e) { WXC = {}; }
const WXP = {};
function wxFor(ll, from, nights) {
  if (!ll || !from) return Promise.resolve(null);
  const key = `${ll[0].toFixed(2)},${ll[1].toFixed(2)}|${from.slice(5)}|${nights}`;
  if (WXC[key]) return Promise.resolve(WXC[key]);
  if (WXP[key]) return WXP[key];
  const y = new Date().getFullYear() - 1, md = from.slice(5);
  const reqs = [y - 2, y - 1, y].map(yr => { const s = `${yr}-${md === '02-29' ? '02-28' : md}`, e = addDays(s, Math.max(1, nights));
    return fetch(`https://archive-api.open-meteo.com/v1/archive?latitude=${ll[1].toFixed(3)}&longitude=${ll[0].toFixed(3)}&start_date=${s}&end_date=${e}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&temperature_unit=fahrenheit&precipitation_unit=inch&timezone=auto`).then(r => r.ok ? r.json() : null).catch(() => null); });
  return (WXP[key] = Promise.all(reqs).then(rs => {
    const lo = [], hi = [], wet = []; let el = null;
    rs.forEach(j => { if (!j || !j.daily) return; if (el == null && j.elevation != null) el = Math.round(j.elevation * 3.281); const d = j.daily; (d.temperature_2m_min || []).forEach(v => v != null && lo.push(v)); (d.temperature_2m_max || []).forEach(v => v != null && hi.push(v)); (d.precipitation_sum || []).forEach(v => v != null && wet.push(v >= 0.1 ? 1 : 0)); });
    if (!lo.length) return null;
    const avg = a => a.reduce((x, y) => x + y, 0) / a.length, srt = a => a.slice().sort((x, y) => x - y);
    const o = { lo: Math.round(avg(lo)), cold: Math.round(srt(lo)[Math.floor(lo.length * 0.1)]), hi: Math.round(avg(hi)), hot: Math.round(srt(hi)[Math.ceil(hi.length * 0.9) - 1]), wet: +(avg(wet) || 0).toFixed(2), el };
    WXC[key] = o; const ks = Object.keys(WXC); if (ks.length > 120) ks.slice(0, ks.length - 120).forEach(k => delete WXC[k]);
    try { localStorage.setItem('vl_wx', JSON.stringify(WXC)); } catch (e) {}
    return o; }).catch(() => null));
}
window.VLWx = wxFor;
// when there are no trip dates: a date in the trip's best season
const seasonDate = p => { const s = p.season || {}, best = Object.entries(s).sort((a, b) => (b[1][0] || 0) - (a[1][0] || 0))[0], y = new Date().getFullYear(), m = new Date().getMonth();
  const md = { spring: '05-10', june: '06-15', summer: '07-20', fall: '09-20' }[best ? best[0] : 'summer'] || '07-20'; let d = `${y}-${md}`; if (d < today()) d = `${y + 1}-${md}`; return d; };
const BEARG = [[-117.2, 43.3, -104.0, 49.1], [-170, 54, -129, 71.5], [-139.5, 48.9, -110, 62]];   // grizzly country: northern Rockies, Alaska, western Canada
const BEARB = [[-121.6, 35.4, -117.6, 40.8], [-84.2, 35.3, -82.9, 35.9], [-75.4, 43.0, -73.3, 44.9]]; // black bears with food-storage rules: the Sierra, the Smokies, the Adirondacks
const inBox = (ll, b) => ll && ll[0] >= b[0] && ll[1] >= b[1] && ll[0] <= b[2] && ll[1] <= b[3];
let pkWx = {}, pkMsg = '';
function pkStops(p, it) {   // one entry per camp: its days, nights, place and dates
  const ll = p.stopsLL || (p.stopsXY || []).map(s => unxy(s.xy || s)), from = TD.from || seasonDate(p), out = [];
  it.days.forEach((d, di) => { const L = d.stop; if (L === p.legs.length - 1) return; let s = out.find(x => x.L === L); if (!s) out.push(s = { L, name: p.legs[L].to, days: [], ll: ll[L] }); s.days.push(di); });
  out.forEach(s => { s.from = addDays(from, s.days[0]); s.nights = s.days.length; });
  return { stops: out, from, real: !!TD.from };
}
// the cooking plan: every meal set to Cook, grouped into shopping runs the cooler (about 4 days) or fridge (about a week) can carry
function pkRuns(p, it) {
  const hold = kitHas('fridge') ? 7 : 4, runs = []; let cur = null;
  it.days.forEach((d, di) => {
    const drive = isDriveDay(p, it, di), g = p.legs[d.stop], home = d.stop === p.legs.length - 1;
    if (!cur) cur = { start: di, where: 'at home before you leave', town: START.home ? 'home' : START.name, days: [] };
    else if (drive && !home && di - cur.start >= hold - 1) { runs.push(cur); cur = { start: di, where: `on the drive to ${g.to}`, town: g.to.split(' / ').pop(), days: [] }; }
    else if (!home && di - cur.start >= hold + 1) { runs.push(cur); cur = { start: di, where: `a town run near ${g.to}`, town: g.to.split(' / ').pop(), days: [] }; }
    cur.days.push(di);
  });
  if (cur) runs.push(cur);
  return { runs, hold };
}
function pkAuto(p, it) {   // fill every Cook meal that has no recipe: something your kit can make, varied, quick on drive days, pantry food late in a run
  const used = {}; it.days.forEach(d => MEALS.forEach(([m]) => { const r = ((d.meals || {})[m] || {}).rec; if (r) used[r] = (used[r] || 0) + 1; }));
  const { runs, hold } = pkRuns(p, it); let n = 0;
  runs.forEach(run => run.days.forEach(di => MEALS.forEach(([m]) => {
    const x = mealGet(p, it, di, m), d = it.days[di], home = d.stop === p.legs.length - 1;
    if (x.m !== 'cook' || x.rec || (di === 0 && m === 'b') || (home && m === 'd')) return;
    const drive = isDriveDay(p, it, di), age = (di - run.start) / hold;
    const pool = recFor(m, drive && m !== 'b').filter(r => !/dessert/i.test(r.n) && (!KS.set || !recMissing(r).length));
    if (!pool.length) return;
    const score = r => (used[r.id] || 0) * 3 + (r.k ? r.k.filter(k => k !== 'p').length / r.k.length : 0.5) * age * 2 + (KS.kids && !r.kid ? 1 : 0) + (drive && r.t > 20 ? 1.5 : 0) + Math.random() * 0.4;
    const pick = pool.slice().sort((a, b) => score(a) - score(b))[0];
    d.meals = d.meals || {}; d.meals[m] = Object.assign(d.meals[m] || {}, { rec: pick.id }); used[pick.id] = (used[pick.id] || 0) + 1; n++;
  })));
  return n;
}
const mergeIng = (into, list, tag) => list.forEach(x => { const k = x.name.toLowerCase() + '|' + x.unit; const o = into[k] || (into[k] = { name: x.name, unit: x.unit, amt: 0, keep: x.keep, for: new Set() }); o.amt += x.amt; if (tag) o.for.add(tag); });
function pkShop(p, it) {
  const { runs, hold } = pkRuns(p, it), pantry = {}, gearNeed = {}, fireMeals = [];
  let cookMin = 0, meals = 0;
  runs.forEach(run => { run.ing = {}; run.meals = [];
    run.days.forEach(di => MEALS.forEach(([m, name]) => { const x = mealGet(p, it, di, m), r = x.m === 'cook' && RC.find(y => y.id === x.rec); if (!r) return;
      meals++; cookMin += r.how === 'stove' ? Math.min(r.t, 25) : 0; if (r.how === 'fire') fireMeals.push(`day ${di + 1}`);
      const tag = `day ${di + 1} ${name.toLowerCase()}`; run.meals.push({ di, m, name, r });
      const ing = recIngr(r); mergeIng(run.ing, ing.filter(i => i.keep !== 'p'), r.n); mergeIng(pantry, ing.filter(i => i.keep === 'p'), r.n);
      recMissing(r).forEach(q => { (gearNeed[q] = gearNeed[q] || []).push(`${r.n} (${tag})`); }); })); });
  return { runs, hold, pantry, gearNeed, cookMin, meals, fireMeals };
}
// the packing list: [group, [[id, text, why]]], from the kit, the weather, the places, the plans and who's coming
function pkList(p, it, S, wx) {
  const G = {}, add = (g, id, t, why) => { (G[g] = G[g] || []).push([id, t, why || '']); };
  const nDays = it.days.length, items = it.days.map(d => d.items.map(x => x.text).join(' ')).join(' ').toLowerCase();
  const W = S.stops.map(s => wx[s.L]).filter(Boolean), cold = W.length ? Math.min(...W.map(w => w.cold)) : null, hot = W.length ? Math.max(...W.map(w => w.hot)) : null;
  const coldS = W.length ? S.stops.find(s => wx[s.L] && wx[s.L].cold === cold) : null, hotS = W.length ? S.stops.find(s => wx[s.L] && wx[s.L].hot === hot) : null;
  const wet = W.some(w => w.wet >= 0.25), high = W.some(w => (w.el || 0) >= 7000), mon = +S.from.slice(5, 7);
  // sleeping and layers
  add('Sleep', 'k:bags', `Sleeping bags${KS.set ? ` (yours: rated ${KS.bag}°F)` : ''}`, cold != null ? `coldest typical night about ${cold}°F${coldS ? ' at ' + coldS.name : ''}` : '');
  add('Sleep', 'k:pads', 'Sleeping pads or mattress, pillows');
  if (KS.kids) add('Sleep', 'k:kidsleep', 'Toddler sleep setup, favorite blanket or stuffie, night light');
  if (cold != null && cold <= 40) add('Sleep', 'x:layers', 'Extra blankets and warm sleep layers (beanies, wool socks)', `lows near ${cold}°F`);
  if (cold != null && cold <= 34) add('Sleep', 'x:freeze', 'Keep water jugs and the toddler’s milk inside overnight', 'nights can freeze');
  // clothing
  const ppl = KS.adults + KS.kids;
  add('Clothes', 'x:clothes', `Clothes for ${Math.min(nDays, 7)} days for ${ppl} ${ppl > 1 ? 'people' : 'person'}${nDays > 7 ? `, and a laundry stop around day ${Math.min(7, nDays - 1)}` : ''}`);
  if (cold != null && cold <= 50 || high) add('Clothes', 'x:warm', 'Warm layers: fleece or puffy jackets and beanies for everyone', cold != null ? `mornings around ${cold}°F` : 'high elevation');
  if (wet) add('Clothes', 'x:rain', `Rain jackets${KS.kids ? ' and a toddler rain suit' : ''}, plus camp shoes that can get wet`, 'rain on about a quarter of days or more');
  if (hot != null && hot >= 85) add('Clothes', 'x:sun', 'Sun hats, light long sleeves and sunglasses', `afternoons up to ${hot}°F${hotS ? ' at ' + hotS.name : ''}`);
  if (/swim|beach|lake|wade|splash|river/.test(items)) add('Clothes', 'x:swim', `Swimsuits${KS.kids ? ', swim diapers' : ''} and quick-dry towels`, 'beach, lake or river time on the plan');
  // toddler
  if (KS.kids) {
    add('Kid', 'x:diapers', `Diapers and wipes (about ${nDays * 6} diapers at 6 a day, if still in diapers)`);
    add('Kid', 'x:kidsun', 'Kid sunscreen, sun hat, snacks and a refillable cup');
    if (/hike|trail/.test(items)) add('Kid', 'k:carrier', 'Kid carrier for the hikes', 'hikes on the plan');
    add('Kid', 'k:kidchair', 'Kid camp chair, books and a few small toys');
    if (/kayak|paddle|canoe|boat|swim|lake/.test(items)) add('Kid', 'k:kidpfd', 'Kid life jacket', 'water time on the plan');
  }
  // activities
  if (/hike|trail/.test(items)) add('Activities', 'k:daypack', 'Daypacks, water bottles and trail snacks', 'hikes on the plan');
  if (/fish/.test(items)) add('Activities', 'k:fishing', 'Fishing gear, and a fishing license for each state', 'fishing on the plan');
  if (/kayak|paddle|canoe|sup\b/.test(items)) add('Activities', 'k:pfd', 'Life jackets for the paddling', 'paddling on the plan');
  if (/bike|cycling/.test(items)) add('Activities', 'k:bikes', 'Bikes, helmets and a lock', 'biking on the plan');
  if (/moose|elk|wildlife|bison|bear|goat|whale|bird/.test(items)) add('Activities', 'k:binoculars', 'Binoculars for the wildlife', 'wildlife watching on the plan');
  if (/star|night sky|milky way/.test(items)) add('Activities', 'x:stars', 'Red-light headlamp and a blanket for stargazing');
  // camp, safety and the van
  add('Camp', 'k:headlamps', 'Headlamps and a lantern, with spare batteries or chargers');
  add('Camp', 'k:chairs', 'Camp chairs and table');
  add('Camp', 'x:paper', 'Paper maps or offline maps, and printed reservation confirmations', 'cell service drops out at many of these camps');
  add('Camp', 'x:cash', 'Small bills for firewood and self-pay envelopes');
  if (p.legs.some(g => /\bNP\b|National Park/i.test(g.camp + ' ' + g.to))) add('Camp', 'x:pass', 'America the Beautiful park pass (or entry fees)', 'national parks on this trip');
  add('Health', 'k:firstaid', 'First aid kit, everyone’s medicines and kid fever reducer');
  add('Health', 'x:sunscreen', `Sunscreen and lip balm${mon >= 5 && mon <= 9 ? ', bug spray' : ''}`, high ? 'strong sun at high elevation' : '');
  if (high) add('Health', 'x:alt', 'Extra water and an easy first day up high', `camps above 7,000 ft${W.length ? ' (' + S.stops.filter(s => wx[s.L] && wx[s.L].el >= 7000).map(s => s.name.split(' / ')[0] + ' ' + wx[s.L].el.toLocaleString() + ' ft').join(', ') + ')' : ''}`);
  const grizz = S.stops.filter(s => BEARG.some(b => inBox(s.ll, b))), blk = S.stops.filter(s => BEARB.some(b => inBox(s.ll, b)));
  if (grizz.length) add('Safety', 'k:bearspray', 'Bear spray (one per adult on hikes) and food kept locked away', `grizzly country: ${grizz.map(s => s.name.split(' / ')[0]).join(', ')}`);
  if (blk.length) add('Safety', 'x:bearbox', 'Plan to use the bear boxes: food, coolers and toiletries go in them, not in the van overnight where the park requires it', `black bear rules at ${blk.map(s => s.name.split(' / ')[0]).join(', ')}`);
  add('Safety', 'k:extinguisher', 'Fire extinguisher, CO and smoke alarm');
  add('Van', 'k:inflator', 'Tire inflator and gauge, jump starter, spare tire and jack');
  if (S.stops.some(s => inBox(s.ll, [-121.6, 36, -117.6, 41.5])) && (mon <= 5 || mon >= 10)) add('Van', 'k:chains', 'Tire chains or cables', 'Sierra passes can require chains outside summer');
  if (hot != null && hot >= 88) add('Van', 'k:fan', 'Shade for the van (awning or tarp) and a fan for nap time', `up to ${hot}°F`);
  return G;
}
function pkBuy(p, it, S, wx, shop) {   // what to buy or borrow: gear the chosen recipes and the conditions need that isn't in the kit
  const out = [], seen = new Set(), add = (id, label, why) => { if (seen.has(id)) return; seen.add(id); out.push([label, why]); };
  Object.entries(shop.gearNeed).forEach(([q, uses]) => add(q, q.split('|').map(g => g === 'fire' ? 'Lighter or matches' : KIT[g][0]).join(' or '), `for ${uses.slice(0, 3).join(', ')}${uses.length > 3 ? ` and ${uses.length - 3} more` : ''}`));
  const W = S.stops.map(s => wx[s.L]).filter(Boolean), cold = W.length ? Math.min(...W.map(w => w.cold)) : null;
  if (cold != null && KS.set && KS.bag > cold - 5) add('bagwarm', `Sleeping bags rated ${Math.floor((cold - 10) / 5) * 5}°F or warmer (or extra blankets)`, `yours are rated ${KS.bag}°F and typical lows reach ${cold}°F`);
  if (cold != null && cold <= 36 && !kitHas('coalarm')) add('coalarm', KIT.coalarm[0], 'cold nights: needed if you run any heater');
  if (shop.meals && !kitHas('cooler') && !kitHas('fridge') && Object.values(shop.runs).some(r => Object.keys(r.ing).length)) add('cooler', 'Cooler (or a 12V fridge)', 'for the cold food on your meal plan');
  if (shop.cookMin && !kitHas('fuel')) add('fuel', KIT.fuel[0], 'for the stove meals');
  if (KS.set) {
    if (KS.kids && /hike|trail/.test(it.days.map(d => d.items.map(x => x.text).join(' ')).join(' ').toLowerCase()) && !kitHas('carrier')) add('carrier', KIT.carrier[0], 'hikes on the plan with a toddler');
    ['firstaid', 'extinguisher', 'headlamps', 'water'].forEach(g => { if (!kitHas(g)) add(g, KIT[g][0], 'a basic for any trip'); });
    const grizz = S.stops.some(s => BEARG.some(b => inBox(s.ll, b))); if (grizz && !kitHas('bearspray')) add('bearspray', KIT.bearspray[0], 'grizzly country on this trip (buy it there: it can’t fly)');
  }
  return out;
}
const shopUrl = q => `https://www.google.com/search?tbm=shop&q=${encodeURIComponent(q)}`;
function kitHtml() {
  const ck = id => `<label class="pkk"><input type="checkbox" data-kit="${id}"${KS.have.includes(id) ? ' checked' : ''}> ${esc(KIT[id][0])}</label>`;
  return `<details class="pkkit"${KS.set ? '' : ' open'}><summary><b>My kit</b> <span class="soft">· ${KS.have.length} item${KS.have.length === 1 ? '' : 's'} · ${KS.adults} adult${KS.adults > 1 ? 's' : ''}${KS.kids ? `, ${KS.kids} kid${KS.kids > 1 ? 's' : ''}` : ''} · bags rated ${KS.bag}°F</span></summary>
    <p class="soft">Tick what you already own. Recipes you can't make with it get flagged, and anything a trip needs that you don't have shows up under <b>Buy or borrow</b>.</p>
    <div class="pkpre"><span>Start from:</span><button type="button" class="lnk" data-kitpre="galley">A typical van galley</button><button type="button" class="lnk" data-kitpre="basic">Bare basics</button><button type="button" class="lnk" data-kitpre="none">Clear</button></div>
    <div class="pkwho"><label>Adults <input type="number" min="1" max="8" value="${KS.adults}" data-kitn="adults"></label><label>Kids <input type="number" min="0" max="8" value="${KS.kids}" data-kitn="kids"></label><label>Sleeping bags rated <input type="number" min="-20" max="60" step="5" value="${KS.bag}" data-kitn="bag"> °F</label></div>
    ${KITG.map(([g, gl]) => `<fieldset class="pkg"><legend>${esc(gl)}</legend>${Object.keys(KIT).filter(id => KIT[id][1] === g).map(ck).join('')}</fieldset>`).join('')}</details>`;
}
function drawPack() {
  const el = document.getElementById('vPack'); if (!el) return;
  const groups = {}; D.plans.forEach(p => { (groups[p.group] = groups[p.group] || []).push(p); });
  if (!D.plans.some(p => p.key === itKey)) itKey = (D.plans[window.VL && VL.cur ? VL.cur()[0] : 0] || D.plans[0]).key;
  const p = D.plans.find(x => x.key === itKey), it = itGet(p), S = pkStops(p, it), st = PK[p.key] || (PK[p.key] = { done: [] });
  const wx = {}; S.stops.forEach(s => { const k = `${s.ll ? s.ll.join(',') : ''}|${s.from}|${s.nights}`; if (pkWx[k] !== undefined) wx[s.L] = pkWx[k]; });
  const shop = pkShop(p, it), G = pkList(p, it, S, wx), buy = pkBuy(p, it, S, wx, shop), done = new Set(st.done);
  const ck = (id, html, sub) => `<label class="pki${done.has(id) ? ' done' : ''}"><input type="checkbox" data-pk="${esc(id)}"${done.has(id) ? ' checked' : ''}><span><span class="pkl">${html}</span>${sub ? `<small>${sub}</small>` : ''}</span></label>`;
  let h = `<h2>Packing and food</h2><p class="lead">Your kit, a cooking plan for each stop with what to buy for it, and a packing list from the weather, the places and the plans on this trip. Everything saves on this device.</p>`;
  h += kitHtml();
  h += `<div class="itbar"><label>Trip <select id="pkPlan">${Object.entries(groups).map(([gname, ps]) => `<optgroup label="${esc((typeof GL !== 'undefined' && GL[gname]) || gname)}">${ps.map(x => `<option value="${esc(x.key)}"${x.key === itKey ? ' selected' : ''}>${esc(x.name)} (${esc(x.nights)})</option>`).join('')}</optgroup>`).join('')}</select></label>
    <span class="itdates">${S.real ? `Starts <b>${esc(fmtShort(TD.from))}</b>` : `No trip dates yet, so the weather is typical for <b>${esc(fmtShort(S.from))}</b>. Add Trip dates at the top for yours.`}</span></div>
    <div class="itact"><button class="lnk" data-pkcopy>Copy the lists</button><button class="lnk" data-pkprint>Print</button><button class="lnk" data-pkgo="itin">Open the itinerary</button>${st.done.length ? '<button class="lnk" data-pkclear>Untick everything</button>' : ''}</div>
    ${pkMsg ? `<div class="tmsg" role="status">${pkMsg}</div>` : ''}`;
  // weather strip
  h += `<div class="pkwx">${S.stops.map(s => { const w = wx[s.L]; return `<div class="pkw"><b>${esc(s.name.split(' / ')[0])}</b><span class="soft">${s.nights} night${s.nights > 1 ? 's' : ''} · ${esc(fmtShort(s.from).replace(/^\w+, /, ''))}</span>${w ? `<span class="pkt"><span class="lo">${w.lo}°</span> / <span class="hi">${w.hi}°F</span></span><span class="soft">cold nights ${w.cold}°${w.el != null ? ` · ${w.el.toLocaleString()} ft` : ''}${w.wet >= 0.2 ? ` · rain ${Math.round(w.wet * 100)}% of days` : ''}</span>` : w === null ? '<span class="soft">weather unavailable</span>' : '<span class="soft">looking up the weather…</span>'}</div>`; }).join('')}</div>
    <p class="soft pkwn">Typical lows and highs for these dates over the last three years at each camp (<a href="https://open-meteo.com/" target="_blank" rel="noopener">Open-Meteo</a>), not a forecast.</p>`;
  // buy or borrow
  h += `<section class="pksec"><h3>Buy or borrow ${buy.length ? `<span class="soft">· ${buy.length}</span>` : ''}</h3>${!KS.set ? '<p class="soft">Tick your gear under My kit above and this fills in with only what you are missing.</p>' : ''}${buy.length ? `<ul class="pkbuy">${buy.map(([l, why]) => `<li><b>${esc(l)}</b> <span class="soft">${esc(why)}</span> <a href="${shopUrl(l)}" target="_blank" rel="noopener nofollow">Shop ↗</a></li>`).join('')}</ul>` : KS.set ? '<p class="soft">Your kit covers this trip.</p>' : ''}</section>`;
  // food: shopping runs with their meals
  const recOpts = (di, m, x) => { const d = it.days[di], drive = isDriveDay(p, it, di), rl = recFor(m, drive && m !== 'b'), ok = r => !KS.set || !recMissing(r).length;
    const list = rl.filter(ok).concat(rl.filter(r => !ok(r)));
    return `<select class="itmrec pkrec" data-day="${di}" data-m="${m}" aria-label="Recipe"><option value="">Pick a recipe…</option>${list.map(r => { const miss = KS.set ? recMissing(r) : []; return `<option value="${esc(r.id)}"${r.id === x.rec ? ' selected' : ''}>${esc(r.n)}${miss.length ? ' · needs ' + esc(miss.map(reqLabel).join(', ')) : ''}</option>`; }).join('')}</select>`; };
  const nCook = it.days.reduce((a, d, di) => a + MEALS.filter(([m]) => { const x = mealGet(p, it, di, m); return x.m === 'cook' && !x.rec && !(di === 0 && m === 'b') && !(d.stop === p.legs.length - 1 && m === 'd'); }).length, 0);
  h += `<section class="pksec"><h3>Food: what to cook and what to buy</h3><p class="soft">Meals set to Cook in the itinerary, grouped into shopping runs your ${kitHas('fridge') ? 'fridge' : 'cooler'} can carry (about ${shop.hold} days of cold food). Amounts are for ${KS.adults} adult${KS.adults > 1 ? 's' : ''}${KS.kids ? ` and ${KS.kids} kid${KS.kids > 1 ? 's' : ''}` : ''}.</p>${nCook ? `<p><button type="button" class="vlp-btn" data-pkauto>Fill in ${nCook} open meal${nCook > 1 ? 's' : ''} with recipes${KS.set ? ' my kit can make' : ''}</button></p>` : ''}`;
  shop.runs.forEach((run, ri) => {
    const ing = Object.values(run.ing).sort((a, b) => (a.keep === b.keep ? 0 : a.keep === 'c' ? -1 : 1) || a.name.localeCompare(b.name));
    h += `<div class="pkrun"><div class="pkrh"><b>Shopping run ${ri + 1}</b> · ${esc(run.where)} <span class="soft">· days ${run.days[0] + 1}–${run.days[run.days.length - 1] + 1}</span>${ri ? ` <a href="https://www.google.com/maps/search/?api=1&query=${encodeURIComponent('grocery store near ' + run.town)}" target="_blank" rel="noopener">Groceries near ${esc(run.town)} ↗</a>` : ''}</div><div class="pkrb"><div class="pkmeals">`;
    run.days.forEach(di => { const d = it.days[di], home = d.stop === p.legs.length - 1;
      h += `<div class="pkday"><span class="pkdn">Day ${di + 1}</span>${MEALS.map(([m, name]) => { const x = mealGet(p, it, di, m), fixed = (di === 0 && m === 'b') || (home && m === 'd');
        return `<div class="pkm"><span class="pkmn">${name}</span>${fixed ? '<span class="soft">at home</span>' : x.m === 'cook' ? recOpts(di, m, x) : `<span class="soft">eating out${x.pick ? ': ' + esc(x.pick.split(' · ')[0]) : ''}</span>`}${fixed ? '' : `<button type="button" class="lnk pksw" data-pksw="${di}|${m}|${x.m === 'cook' ? 'out' : 'cook'}">${x.m === 'cook' ? 'eat out' : 'cook'}</button>`}</div>`; }).join('')}</div>`; });
    h += `</div><div class="pkshop">${ing.length ? `<b>Buy ${ri ? 'on this run' : 'before you leave'}</b>${ing.map(x => ck(`i:${ri}:${x.name}|${x.unit}`, `${esc(x.name)} <span class="amt">${esc(amtTxt(x.amt, x.unit))}</span>${x.keep === 'c' ? ' <span class="cold" title="Keep cold">❄</span>' : ''}`, [...x.for].slice(0, 2).join(', '))).join('')}` : '<span class="soft">Pick recipes for this run’s meals and the shopping list fills in.</span>'}</div></div></div>`;
  });
  const pan = Object.values(shop.pantry).sort((a, b) => a.name.localeCompare(b.name));
  if (pan.length) h += `<div class="pkrun"><div class="pkrh"><b>Pantry for the whole trip</b> <span class="soft">· shelf-stable, buy once before you leave</span></div><div class="pkshop pkpan">${pan.map(x => ck(`p:${x.name}|${x.unit}`, `${esc(x.name)} <span class="amt">${esc(amtTxt(x.amt, x.unit))}</span>`, [...x.for].slice(0, 2).join(', '))).join('')}</div></div>`;
  const extras = [];
  if (shop.cookMin) extras.push(ck('c:fuel', `Stove fuel: about ${Math.max(1, Math.ceil(shop.cookMin / 75))} one-pound propane canister${Math.ceil(shop.cookMin / 75) > 1 ? 's' : ''} or the equivalent`, `about ${Math.round(shop.cookMin / 60 * 10) / 10} hours of burner time on your plan`));
  if (!kitHas('fridge') && shop.meals) extras.push(ck('c:ice', `Ice: a bag or block every 2–3 days (${Math.max(1, Math.ceil(it.days.length / 2.5))} or so)`, 'block ice lasts longer than cubes'));
  if (shop.fireMeals.length) extras.push(ck('c:wood', 'Firewood: buy it near camp (moving firewood spreads pests)', `campfire cooking on ${shop.fireMeals.slice(0, 3).join(', ')}; check fire restrictions before you count on it`));
  extras.push(ck('c:water', `Drinking water: about ${Math.ceil((KS.adults + KS.kids * 0.5) * 1)} gal a day, more in the heat`, ''));
  extras.push(ck('c:coffee', 'Coffee, tea, snacks and the toddler’s milk', ''));
  h += `<div class="pkrun"><div class="pkrh"><b>Also for the kitchen</b></div><div class="pkshop pkpan">${extras.join('')}</div></div></section>`;
  // packing list
  h += `<section class="pksec"><h3>Packing list</h3><div class="pkcols">${Object.entries(G).map(([g, rows]) => `<div class="pkcol"><h4>${esc(g)}</h4>${rows.map(([id, t, why]) => { const kid = id.startsWith('k:') ? id.slice(2) : '', own = kid && KS.set && kitHas(kid); return ck(id, `${esc(t)}${kid && KS.set ? (own ? ' <span class="own">in your kit</span>' : ' <span class="miss">not in your kit</span>') : ''}`, why); }).join('')}</div>`).join('')}</div></section>`;
  el.innerHTML = h;
  // look up the weather we don't have yet, then redraw once
  const need = S.stops.filter(s => s.ll && wx[s.L] === undefined);
  if (need.length) Promise.all(need.map(s => wxFor(s.ll, s.from, s.nights).then(w => { pkWx[`${s.ll.join(',')}|${s.from}|${s.nights}`] = w; }))).then(() => { if (!el.hidden) drawPack(); });
}
window.VLDrawPack = drawPack;
function pkText(p, it) {
  const S = pkStops(p, it), wx = {}; S.stops.forEach(s => { const w = pkWx[`${s.ll ? s.ll.join(',') : ''}|${s.from}|${s.nights}`]; if (w) wx[s.L] = w; });
  const shop = pkShop(p, it), G = pkList(p, it, S, wx), buy = pkBuy(p, it, S, wx, shop);
  let t = `Packing and food: ${p.name}\n`;
  if (buy.length) t += `\nBUY OR BORROW\n` + buy.map(([l, w]) => `[ ] ${l} (${w})`).join('\n') + '\n';
  shop.runs.forEach((r, i) => { const ing = Object.values(r.ing); if (!r.meals.length && !ing.length) return; t += `\nSHOPPING RUN ${i + 1}: ${r.where} (days ${r.days[0] + 1}–${r.days[r.days.length - 1] + 1})\n` + r.meals.map(x => `  Day ${x.di + 1} ${x.name.toLowerCase()}: ${x.r.n}`).join('\n') + '\n' + ing.map(x => `[ ] ${x.name}: ${amtTxt(x.amt, x.unit)}${x.keep === 'c' ? ' (cold)' : ''}`).join('\n') + '\n'; });
  const pan = Object.values(shop.pantry); if (pan.length) t += `\nPANTRY (whole trip)\n` + pan.map(x => `[ ] ${x.name}: ${amtTxt(x.amt, x.unit)}`).join('\n') + '\n';
  Object.entries(G).forEach(([g, rows]) => { t += `\n${g.toUpperCase()}\n` + rows.map(([, x, w]) => `[ ] ${x}${w ? ' (' + w + ')' : ''}`).join('\n') + '\n'; });
  return t;
}
(() => {
  const el = document.getElementById('vPack'); if (!el) return;
  el.addEventListener('click', async e => {
    const t = e.target, p = D.plans.find(x => x.key === itKey); if (!p) return; const it = itGet(p);
    const pre = t.closest('[data-kitpre]'); if (pre) { KS.have = pre.dataset.kitpre === 'none' ? [] : KITPRE[pre.dataset.kitpre].slice(); KS.set = true; saveKit(); pkMsg = ''; return drawPack(); }
    if (t.closest('[data-pkauto]')) { const n = pkAuto(p, it); saveItin(); pkMsg = n ? `Picked ${n} recipe${n > 1 ? 's' : ''}. Change any of them below or in the itinerary.` : 'No recipes fit those meals with your kit.'; return drawPack(); }
    const sw = t.closest('[data-pksw]'); if (sw) { const [d, m, v] = sw.dataset.pksw.split('|'), day = it.days[+d]; day.meals = day.meals || {}; day.meals[m] = Object.assign(day.meals[m] || {}, { m: v }); saveItin(); return drawPack(); }
    if (t.closest('[data-pkclear]')) { PK[p.key] = { done: [] }; savePK(); return drawPack(); }
    const go = t.closest('[data-pkgo]'); if (go) { setView(go.dataset.pkgo); window.scrollTo({ top: (document.getElementById('views') || document.body).getBoundingClientRect().top + scrollY - 10, behavior: 'smooth' }); return; }
    if (t.closest('[data-pkprint]')) { document.body.classList.add('pkprint'); setTimeout(() => { try { window.print(); } catch (x) {} document.body.classList.remove('pkprint'); }, 50); return; }
    if (t.closest('[data-pkcopy]')) { const txt = pkText(p, it); let ok = false; try { await navigator.clipboard.writeText(txt); ok = true; } catch (x) {} pkMsg = ok ? 'Copied. Paste it into a note or a shared list.' : `Copy it from here:<textarea class="itta" readonly onfocus="this.select()">${esc(txt)}</textarea>`; return drawPack(); }
  });
  el.addEventListener('change', e => {
    const t = e.target, p = D.plans.find(x => x.key === itKey);
    if (t.id === 'pkPlan') { itKey = t.value; pkMsg = ''; saveItin(); return drawPack(); }
    if (!p) return; const it = itGet(p);
    if (t.dataset.kit) { const id = t.dataset.kit; KS.have = t.checked ? [...new Set(KS.have.concat(id))] : KS.have.filter(x => x !== id); KS.set = true; saveKit(); return drawPack(); }
    if (t.dataset.kitn) { const k = t.dataset.kitn, v = Math.round(+t.value); KS[k] = k === 'bag' ? Math.max(-20, Math.min(60, v || 30)) : k === 'adults' ? Math.max(1, Math.min(8, v || 1)) : Math.max(0, Math.min(8, v || 0)); KS.set = true; saveKit(); return drawPack(); }
    if (t.dataset.pk) { const st = PK[p.key] || (PK[p.key] = { done: [] }), id = t.dataset.pk; st.done = t.checked ? [...new Set(st.done.concat(id))] : st.done.filter(x => x !== id); savePK(); t.closest('.pki') && t.closest('.pki').classList.toggle('done', t.checked); return; }
    if (t.classList.contains('pkrec')) { const d = +t.dataset.day, m = t.dataset.m, day = it.days[d]; day.meals = day.meals || {}; day.meals[m] = Object.assign(day.meals[m] || {}, { rec: t.value }); saveItin(); return drawPack(); }
  });
})();
