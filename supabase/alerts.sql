-- Loops: availability alerts (run after schema.sql).
-- Paste this whole file into Supabase → SQL Editor → New query → Run. Safe to run again.

create extension if not exists pgcrypto;

-- ---------------------------------------------------------------- watch state used by the checker
alter table public.watches add column if not exists last_seen   jsonb not null default '{}'::jsonb;  -- open sites seen on the last check
alter table public.watches add column if not exists notified_at timestamptz;                         -- last alert email sent
alter table public.watches add column if not exists unsub_token uuid not null default gen_random_uuid();
create unique index if not exists watches_unsub_token_idx on public.watches (unsub_token);

-- ---------------------------------------------------------------- alert log
-- One row per alert email (or attempt). Written only by the checker (service role); users can read their own.
create table if not exists public.alert_log (
  id         bigint generated always as identity primary key,
  watch_id   uuid references public.watches (id) on delete set null,
  user_id    uuid references auth.users (id) on delete cascade,
  sent_at    timestamptz not null default now(),
  email      text,
  subject    text check (char_length(subject) <= 300),
  sites      jsonb not null default '[]'::jsonb,
  ok         boolean not null default true,
  error      text check (char_length(error) <= 1000)
);
create index if not exists alert_log_watch_idx on public.alert_log (watch_id, sent_at desc);
create index if not exists alert_log_user_idx  on public.alert_log (user_id, sent_at desc);

alter table public.alert_log enable row level security;
drop policy if exists "alert_log: read own" on public.alert_log;
create policy "alert_log: read own" on public.alert_log for select to authenticated using (user_id = auth.uid());
grant select on public.alert_log to authenticated;

-- ---------------------------------------------------------------- one-click unsubscribe
-- Called from the link in every alert email; works without signing in. Only turns the one watch off.
create or replace function public.unsubscribe(token uuid)
returns text
language plpgsql
security definer
set search_path = public
as $$
declare n int;
begin
  if token is null then return 'not_found'; end if;
  update public.watches set active = false where unsub_token = token and active;
  get diagnostics n = row_count;
  if n > 0 then return 'stopped'; end if;
  if exists (select 1 from public.watches where unsub_token = token) then return 'already_stopped'; end if;
  return 'not_found';
end $$;

revoke all on function public.unsubscribe(uuid) from public;
grant execute on function public.unsubscribe(uuid) to anon, authenticated;

-- ---------------------------------------------------------------- checker access
-- The hourly checker signs in with the secret (service_role) key. That role skips row-level
-- security, but newer projects don't grant it table access by default, so grant it here.
grant usage on schema public to service_role;
grant select, update on public.watches to service_role;
grant select, insert on public.alert_log to service_role;
grant usage, select on all sequences in schema public to service_role;

notify pgrst, 'reload schema';
