/* Loops – access-road badge + filter for the nationwide campground view (task #47).
 * Data: r[19] on each campground row = "2WD" | "HC" | "4x4" | null, written by tools/score_camps.py from
 * data/access/<ST>.json (tools/access_roads.py: OpenStreetMap road tags within ~150 m, overridden by forum notes).
 *
 * HOW TO HOOK IT INTO tools/nationwide_snippet.html (the <!--NW--> block of site_template.html) – 4 small edits:
 *  1. Include this file's contents in a <script> placed BEFORE the nationwide IIFE (it only defines window.VLAccess).
 *  2. NW state (line ~24, `const NW = {...}`): add   acc: window.VLAccess ? VLAccess.load() : 'any'
 *  3. badges(r) (line ~45): before `return out.join('');` add
 *         if (window.VLAccess) out.push(VLAccess(r));
 *  4. nwRender() filters (lines ~95-96, after `if (NW.fit) ...`): add
 *         if (window.VLAccess) list = list.filter(r => VLAccess.pass(r, NW.acc));
 *     Controls row (line ~83, after the "Fits my rig" label): add  ${window.VLAccess ? VLAccess.control(NW.acc) : ''}
 *     The 'change' listener (line ~136): add
 *         if (e.target.id === 'nwacc') { NW.acc = VLAccess.save(e.target.value); NW.shown = 150; return nwRender(); }
 *  Optional: popup(r) can append VLAccess(r) too, and VLNearby dots can skip !VLAccess.pass(r, NW.acc).
 * Unknown roads (most rows) are never hidden: the filter only removes campgrounds known to need more than you have.
 */
(function () {
  const CODES = {
    '2WD': ['2WD OK', 'Paved or graded road within about 150 m (OpenStreetMap, Forest Service road levels, forum reports)', 'acc-2'],
    'HC': ['High clearance', 'Rough tracks only (OpenStreetMap grade 3–4, dirt or sand) or a Forest Service level 2 high-clearance road: fine for a lifted van, slow for a stock 2WD', 'acc-h'],
    '4x4': ['4x4 only', 'Only 4x4 tracks nearby (4wd_only, grade 5 or horrible surface): do not take a 2WD van', 'acc-4'],
  };
  const MODES = { any: 'Any road', '2wd': '2WD van (hide HC + 4x4)', hc: 'High clearance (hide 4x4)' };
  const code = r => (r && r[19]) || null;

  const css = document.createElement('style');
  css.textContent = '.nwb.acc-2{background:#24452a;color:#bfeab0}.nwb.acc-h{background:#5a4512;color:#f6d98c}.nwb.acc-4{background:#5e2216;color:#ffb8a3}';
  (document.head || document.documentElement).appendChild(css);

  /* VLAccess(r) -> badge HTML ('' when the road is unknown). Uses the same .nwb pill class as the other badges. */
  const VLAccess = r => { const c = CODES[code(r)]; return c ? `<span class="nwb ${c[2]}" title="${c[1]}">${c[0]}</span>` : ''; };
  VLAccess.code = code;
  /* pass(r, mode): mode 'any' keeps all; '2wd' drops HC and 4x4; 'hc' drops 4x4. Unknown always passes. */
  VLAccess.pass = (r, mode) => { const c = code(r); return !c || mode === 'hc' ? c !== '4x4' : mode === '2wd' ? c === '2WD' : true; };
  VLAccess.control = mode => `<label>Road <select id="nwacc" aria-label="Access road filter">${Object.entries(MODES).map(([k, v]) => `<option value="${k}"${k === mode ? ' selected' : ''}>${v}</option>`).join('')}</select></label>`;
  VLAccess.load = () => { try { const m = localStorage.getItem('vl_acc'); return MODES[m] ? m : 'any'; } catch (e) { return 'any'; } };
  VLAccess.save = m => { m = MODES[m] ? m : 'any'; try { localStorage.setItem('vl_acc', m); } catch (e) {} return m; };
  window.VLAccess = VLAccess;
})();
