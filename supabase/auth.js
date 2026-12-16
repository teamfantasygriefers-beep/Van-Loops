// Loops accounts (Supabase). Load as: <script type="module" src="supabase/auth.js"></script>
// Configure first with: window.LOOPS_SUPABASE = { url: 'https://<ref>.supabase.co', key: '<publishable key>' }
// When not configured, window.VLAuth exists but every call is a harmless no-op (returns null / []),
// so the site keeps working exactly as before.
//
// Events on window: 'vl-auth' (detail: user|null) and 'vl-synced' (detail: {trips, favorites, watches}).

const CFG = window.LOOPS_SUPABASE || {};
const ON = !!(CFG.url && CFG.key && /^https:\/\/[a-z0-9-]+\.supabase\.co\/?$/.test(CFG.url));
const SDK = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/+esm';
const REDIRECT = CFG.redirect || (location.origin + location.pathname);

let sb = null, me = null, ready = null;
const subs = new Set();
const ls = {
  get(k, d) { try { const v = JSON.parse(localStorage.getItem(k) || 'null'); return v == null ? d : v; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} },
};
const emit = (name, detail) => { try { window.dispatchEvent(new CustomEvent(name, { detail })); } catch (e) {} };
const pubUser = u => u ? {
  id: u.id,
  email: u.email || '',
  name: (u.user_metadata && (u.user_metadata.full_name || u.user_metadata.name || u.user_metadata.user_name)) || (u.email || '').split('@')[0],
  avatar: (u.user_metadata && u.user_metadata.avatar_url) || '',
  provider: (u.app_metadata && u.app_metadata.provider) || 'email',
} : null;

function setUser(u) {
  const next = pubUser(u);
  const changed = (next && next.id) !== (me && me.id);
  me = next;
  if (changed) {
    subs.forEach(cb => { try { cb(me); } catch (e) {} });
    emit('vl-auth', me);
    if (me) syncLocal().catch(() => {});
  }
}

async function init() {
  if (!ON) return null;
  if (ready) return ready;
  ready = (async () => {
    try {
      const { createClient } = await import(SDK);
      sb = createClient(CFG.url.replace(/\/$/, ''), CFG.key, {
        auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true, flowType: 'pkce', storageKey: 'vl_auth' },
      });
      sb.auth.onAuthStateChange((_ev, session) => setUser(session && session.user));
      const { data } = await sb.auth.getSession();
      setUser(data && data.session && data.session.user);
      // Clean the ?code= / #access_token left by the sign-in redirect.
      if (/[?&]code=|access_token=|error_description=/.test(location.search + location.hash)) {
        const u = new URL(location.href);
        ['code', 'state', 'error', 'error_code', 'error_description'].forEach(k => u.searchParams.delete(k));
        if (/access_token=|error_description=/.test(u.hash)) u.hash = '';
        history.replaceState(null, '', u.pathname + u.search + u.hash);
      }
      return sb;
    } catch (e) {
      console.warn('[Loops] accounts unavailable:', e && e.message);
      sb = null; return null;
    }
  })();
  return ready;
}

const need = async () => { await init(); return sb && me ? sb : null; };
const ok = r => { if (r.error) throw r.error; return r.data; };

// ---------------------------------------------------------------- auth
async function signIn(provider) {
  if (!['google', 'github'].includes(provider)) throw new Error('provider must be google or github');
  const c = await init(); if (!c) return null;
  return ok(await c.auth.signInWithOAuth({ provider, options: { redirectTo: REDIRECT } }));
}
async function signInWithEmail(email) {
  const c = await init(); if (!c) return null;
  email = String(email || '').trim();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) throw new Error('Enter a valid email address.');
  return ok(await c.auth.signInWithOtp({ email, options: { emailRedirectTo: REDIRECT } }));
}
async function signOut() {
  const c = await init(); if (!c) return null;
  await c.auth.signOut(); setUser(null); return true;
}
function onChange(cb) { subs.add(cb); try { cb(me); } catch (e) {} return () => subs.delete(cb); }

// ---------------------------------------------------------------- profile
async function getProfile() {
  const c = await need(); if (!c) return null;
  return ok(await c.from('profiles').select('*').eq('id', me.id).maybeSingle());
}
async function saveProfile(p) {
  const c = await need(); if (!c) return null;
  const row = { id: me.id };
  ['display_name', 'home_name', 'home_ll', 'rig_length_ft', 'vehicle', 'drive_type', 'prefs'].forEach(k => { if (p[k] !== undefined) row[k] = p[k]; });
  return ok(await c.from('profiles').upsert(row).select().single());
}

// ---------------------------------------------------------------- trips (vl_mytrips entries: {id, name, R, ...})
const tripRow = t => ({ client_id: String(t.id).slice(0, 64), name: String(t.name || 'My trip').slice(0, 120), data: stripSync(t) });
const stripSync = t => { const { sy, ...rest } = t || {}; return rest; };
async function saveTrip(t) {
  const c = await need(); if (!c || !t || !t.id) return null;
  return ok(await c.from('trips').upsert({ ...tripRow(t), user_id: me.id }, { onConflict: 'user_id,client_id' }).select().single());
}
async function listTrips() {
  const c = await need(); if (!c) return [];
  return ok(await c.from('trips').select('id,client_id,name,data,is_public,share_slug,updated_at').order('updated_at', { ascending: false }))
    .map(r => ({ ...r.data, id: r.client_id, name: r.name, _row: r.id, _public: r.is_public, _slug: r.share_slug }));
}
async function deleteTrip(clientId) {
  const c = await need(); if (!c) return null;
  ok(await c.from('trips').delete().eq('user_id', me.id).eq('client_id', String(clientId)));
  return true;
}
async function shareTrip(clientId, on = true) {
  const c = await need(); if (!c) return null;
  const slug = on ? (String(clientId).toLowerCase().replace(/[^a-z0-9]+/g, '-').slice(0, 20) + '-' + Math.random().toString(36).slice(2, 8)).replace(/^-+/, '') : null;
  const r = ok(await c.from('trips').update({ is_public: !!on, share_slug: slug }).eq('user_id', me.id).eq('client_id', String(clientId)).select('share_slug').single());
  return r.share_slug ? REDIRECT + '#trip=' + r.share_slug : null;
}
async function loadSharedTrip(slug) {
  const c = await init(); if (!c) return null;
  const r = ok(await c.from('trips').select('name,data').eq('share_slug', slug).eq('is_public', true).maybeSingle());
  return r ? { ...r.data, name: r.name } : null;
}

// ---------------------------------------------------------------- favorites
async function saveFavorite(ref, extra = {}) {
  const c = await need(); if (!c || !ref) return null;
  const row = { user_id: me.id, campground_ref: String(ref).slice(0, 160), name: extra.name || null, state: extra.state || null, note: extra.note || null };
  return ok(await c.from('favorites').upsert(row, { onConflict: 'user_id,campground_ref' }).select().single());
}
async function listFavorites() {
  const c = await need(); if (!c) return [];
  return ok(await c.from('favorites').select('*').order('created_at', { ascending: false }));
}
async function removeFavorite(ref) {
  const c = await need(); if (!c) return null;
  ok(await c.from('favorites').delete().eq('user_id', me.id).eq('campground_ref', String(ref)));
  return true;
}

// ---------------------------------------------------------------- watches (site watch-list items)
// Site item shapes: {kind:'camp', camp, from, to, n, email, prefOnly, on}
//                   {kind:'trip', plan, from, to, email, prefOnly, on}
//                   {kind:'route', name, legs, from, to, email, prefOnly, on}
const watchRow = w => ({
  user_id: me.id,
  kind: ['camp', 'trip', 'route'].includes(w.kind) ? w.kind : 'camp',
  campground_ref: w.camp || w.campground_ref || null,
  recgov_id: w.recgov_id || null,
  url: w.url || null,
  name: (w.name || (Array.isArray(w.checks) && w.checks.length === 1 ? w.checks[0].name : '') || w.camp || w.plan || '').slice(0, 160) || null,
  spec: { plan: w.plan, legs: w.legs, checks: Array.isArray(w.checks) ? w.checks.slice(0, 60) : undefined, notify: w.notify !== false, cid: w.id || undefined },
  from_date: w.from, to_date: w.to,
  nights: w.n || null,
  preferred_sites: Array.isArray(w.preferred_sites) ? w.preferred_sites : [],
  pref_only: !!w.prefOnly,
  email: w.email || me.email || null,
  active: w.on !== false,
});
const rowWatch = r => ({
  _row: r.id, id: (r.spec && r.spec.cid) || r.id, kind: r.kind, checks: r.spec && r.spec.checks, notify: !(r.spec && r.spec.notify === false),
  last_text: r.last_seen && r.last_seen.text, camp: r.campground_ref || undefined, plan: r.spec && r.spec.plan, legs: r.spec && r.spec.legs,
  name: r.kind === 'route' ? r.name : undefined, created: r.created_at, from: r.from_date, to: r.to_date, n: r.nights || undefined,
  email: r.email, prefOnly: r.pref_only, on: r.active, recgov_id: r.recgov_id, url: r.url,
  preferred_sites: r.preferred_sites, last_checked: r.last_checked, last_notified: r.last_notified,
});
async function saveWatch(w) {
  const c = await need(); if (!c || !w || !w.from || !w.to) return null;
  const row = watchRow(w);
  const q = w._row ? c.from('watches').update(row).eq('id', w._row) : c.from('watches').insert(row);
  return rowWatch(ok(await q.select().single()));
}
async function listWatches() {
  const c = await need(); if (!c) return [];
  return ok(await c.from('watches').select('*').order('created_at', { ascending: true })).map(rowWatch);
}
async function deleteWatch(rowId) {
  const c = await need(); if (!c) return null;
  ok(await c.from('watches').delete().eq('id', rowId)); return true;
}
const watchKey = w => [w.kind, w.camp || w.plan || w.name || '', w.from, w.to].join('|');

// ---------------------------------------------------------------- first-sign-in merge
// Pushes this browser's trips (vl_mytrips), rig/start prefs and any in-memory watch
// list the page hands over, then pulls the account's trips back into vl_mytrips.
let syncing = null;
async function syncLocal(opts = {}) {
  if (syncing) return syncing;
  syncing = (async () => {
    const c = await need(); if (!c) return null;
    const out = { trips: 0, favorites: 0, watches: 0 };

    // 1. trips
    const local = (ls.get('vl_mytrips', []) || []).filter(t => t && t.id && t.R);
    const remote = await listTrips();
    const rids = new Set(remote.map(t => t.id));
    const push = local.filter(t => !t.sy || !rids.has(t.id));
    if (push.length) ok(await c.from('trips').upsert(push.map(t => ({ ...tripRow(t), user_id: me.id })), { onConflict: 'user_id,client_id' }));
    out.trips = push.length;
    const lids = new Set(local.map(t => t.id));
    const merged = [...local.map(t => ({ ...t, sy: 1 })), ...remote.filter(t => !lids.has(t.id)).map(({ _row, _public, _slug, ...t }) => ({ ...t, sy: 1 }))];
    ls.set('vl_mytrips', merged);

    // 2. profile prefs: rig length from vl_nw, start point from vl_start
    try {
      const prof = await getProfile() || {};
      const nw = ls.get('vl_nw', {}) || {}, st = ls.get('vl_start', null);
      const patch = {};
      if (prof.rig_length_ft == null && +nw.rig > 0) patch.rig_length_ft = +nw.rig;
      if (!prof.home_ll && st && Array.isArray(st.ll)) { patch.home_ll = st.ll; patch.home_name = String(st.name || 'My start').slice(0, 80); }
      const prefs = { ...(prof.prefs || {}) };
      ['vl_food', 'vl_veg', 'season', 'hikeMode'].forEach(k => { try { const v = localStorage.getItem(k); if (v != null && prefs[k] == null) prefs[k] = v; } catch (e) {} });
      patch.prefs = prefs;
      await saveProfile(patch);
      if (!(+nw.rig > 0) && prof.rig_length_ft) ls.set('vl_nw', { ...nw, rig: +prof.rig_length_ft });
    } catch (e) {}

    // 3. favorites the page passes in (array of refs or {ref,name,state})
    for (const f of opts.favorites || []) {
      const ref = typeof f === 'string' ? f : f.ref;
      try { await saveFavorite(ref, typeof f === 'string' ? {} : f); out.favorites++; } catch (e) {}
    }

    // 4. watches the page passes in (its in-memory items list), skipping ones already saved
    if (opts.watches && opts.watches.length) {
      const have = new Set((await listWatches()).map(watchKey));
      for (const w of opts.watches) {
        if (have.has(watchKey(w))) continue;
        try { await saveWatch(w); out.watches++; } catch (e) {}
      }
    }

    emit('vl-synced', out);
    if (typeof window.VLAfterSync === 'function') { try { window.VLAfterSync(merged); } catch (e) {} }
    return out;
  })().finally(() => { syncing = null; });
  return syncing;
}

// Debounced push of the whole vl_mytrips list (call from the site's saveMT).
let pushT = null;
function pushTrips() {
  if (!ON || !me) return;
  clearTimeout(pushT);
  pushT = setTimeout(async () => {
    const c = await need(); if (!c) return;
    const local = (ls.get('vl_mytrips', []) || []).filter(t => t && t.id && t.R);
    try {
      if (local.length) ok(await c.from('trips').upsert(local.map(t => ({ ...tripRow(t), user_id: me.id })), { onConflict: 'user_id,client_id' }));
      const remote = await listTrips(), keep = new Set(local.map(t => t.id));
      const gone = remote.filter(t => !keep.has(t.id)).map(t => t.id);
      if (gone.length) ok(await c.from('trips').delete().eq('user_id', me.id).in('client_id', gone));
      ls.set('vl_mytrips', local.map(t => ({ ...t, sy: 1 })));
    } catch (e) { console.warn('[Loops] trip sync failed:', e && e.message); }
  }, 600);
}

// ---------------------------------------------------------------- passport leaderboard (friends you invite; see leaderboard.sql)
const num = v => Math.max(0, Math.min(1e9, Math.round(+v || 0)));
async function myScore() {
  const c = await need(); if (!c) return null;
  return ok(await c.from('passport_scores').select('*').eq('user_id', me.id).maybeSingle());
}
async function publishScore(s) {
  const c = await need(); if (!c || !s) return null;
  const row = { user_id: me.id, display_name: (String(s.name || me.name || 'Traveler').trim().slice(0, 40) || 'Traveler'),
    points: num(s.points), stamps: num(s.stamps), parks: num(s.parks), states: num(s.states), badges: num(s.badges),
    rank: String(s.rank || '').slice(0, 40), updated_at: new Date().toISOString() };
  return ok(await c.from('passport_scores').upsert(row).select().single());
}
async function leaveLeaderboard() {
  const c = await need(); if (!c) return null;
  ok(await c.from('passport_scores').delete().eq('user_id', me.id)); return true;
}
async function leaderboard() {
  const c = await need(); if (!c) return [];
  return ok(await c.from('passport_scores').select('user_id,display_name,points,stamps,parks,states,badges,rank,updated_at').order('points', { ascending: false }).limit(200))
    .map(r => ({ ...r, me: r.user_id === me.id }));
}
async function inviteCode(fresh = false) {
  const c = await need(); if (!c) return null;
  return ok(await c.rpc('passport_invite_code', { fresh: !!fresh }));
}
async function acceptInvite(code) {
  const c = await need(); if (!c) return null;
  code = String(code || '').trim().toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 16);
  if (!code) throw new Error('Enter an invite code.');
  return ok(await c.rpc('passport_accept_invite', { invite: code }));
}
async function removeFriend(id) {
  const c = await need(); if (!c || !id) return null;
  ok(await c.rpc('passport_remove_friend', { friend: id })); return true;
}

// ---------------------------------------------------------------- push notifications (see push.sql)
async function pushKey() {
  const c = await init(); if (!c) return null;
  const r = await c.from('app_config').select('value').eq('key', 'public:vapid').maybeSingle();
  return r.error || !r.data ? null : r.data.value;
}
async function savePush(sub) {
  const c = await need(); if (!c || !sub) return null;
  const j = sub.toJSON ? sub.toJSON() : sub, k = j.keys || {};
  ok(await c.rpc('push_subscribe', { p_endpoint: j.endpoint, p_p256dh: k.p256dh, p_auth: k.auth, p_ua: (navigator.userAgent || '').slice(0, 200) }));
  return true;
}
async function deletePush(endpoint) {
  const c = await need(); if (!c || !endpoint) return null;
  ok(await c.from('push_subscriptions').delete().eq('user_id', me.id).eq('endpoint', endpoint)); return true;
}
async function hasPush(endpoint) {
  const c = await need(); if (!c || !endpoint) return false;
  const r = await c.from('push_subscriptions').select('id').eq('endpoint', endpoint).maybeSingle();
  return !r.error && !!r.data;
}

window.VLAuth = {
  enabled: ON,
  ready: init,
  user: () => me,
  signIn, signInWithEmail, signOut, onChange,
  getProfile, saveProfile,
  saveTrip, listTrips, deleteTrip, shareTrip, loadSharedTrip, pushTrips,
  saveFavorite, listFavorites, removeFavorite,
  saveWatch, listWatches, deleteWatch,
  myScore, publishScore, leaveLeaderboard, leaderboard, inviteCode, acceptInvite, removeFriend,
  pushKey, savePush, deletePush, hasPush,
  syncLocal,
};
init();
