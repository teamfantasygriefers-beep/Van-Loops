-- Loops push alerts: lets a signed-in browser or installed app get campsite alerts as notifications.
-- Run once in the Supabase SQL Editor (after schema.sql and alerts.sql). Safe to run again.

-- One row per device that turned on notifications. Holds only the browser's push address and
-- its encryption keys, which the alerts checker needs to send a notification to that device.
create table if not exists public.push_subscriptions (
  id         bigint generated always as identity primary key,
  user_id    uuid not null references auth.users (id) on delete cascade,
  endpoint   text not null unique check (endpoint ~ '^https://' and char_length(endpoint) < 1000),
  p256dh     text not null check (char_length(p256dh) < 200),
  auth       text not null check (char_length(auth) < 100),
  ua         text check (char_length(ua) <= 200),
  created_at timestamptz not null default now(),
  last_ok    timestamptz
);
create index if not exists push_subscriptions_user_idx on public.push_subscriptions (user_id);
alter table public.push_subscriptions enable row level security;

drop policy if exists "push: read own" on public.push_subscriptions;
create policy "push: read own" on public.push_subscriptions for select to authenticated using (user_id = (select auth.uid()));
drop policy if exists "push: delete own" on public.push_subscriptions;
create policy "push: delete own" on public.push_subscriptions for delete to authenticated using (user_id = (select auth.uid()));

grant select, delete on public.push_subscriptions to authenticated;
grant select, insert, update, delete on public.push_subscriptions to service_role;
revoke all on public.push_subscriptions from anon;

-- Public settings the site reads (only keys starting with "public:"). The alerts checker writes
-- public:vapid, the public half of the push key, so browsers can subscribe.
create table if not exists public.app_config (
  key        text primary key check (key ~ '^public:'),
  value      text not null check (char_length(value) < 2000),
  updated_at timestamptz not null default now()
);
alter table public.app_config enable row level security;
drop policy if exists "config: public read" on public.app_config;
create policy "config: public read" on public.app_config for select to anon, authenticated using (true);
grant select on public.app_config to anon, authenticated;
grant select, insert, update, delete on public.app_config to service_role;

-- Register this browser for the signed-in user. A browser's push address belongs to whoever
-- signed in on it last, so an older row for the same address is replaced.
create or replace function public.push_subscribe(p_endpoint text, p_p256dh text, p_auth text, p_ua text default null)
returns void language plpgsql security definer set search_path = public as $$
declare me uuid := auth.uid();
begin
  if me is null then raise exception 'sign in first'; end if;
  if p_endpoint !~ '^https://' or char_length(p_endpoint) >= 1000 then raise exception 'bad endpoint'; end if;
  delete from push_subscriptions where endpoint = p_endpoint;
  insert into push_subscriptions (user_id, endpoint, p256dh, auth, ua)
    values (me, p_endpoint, left(p_p256dh, 199), left(p_auth, 99), left(p_ua, 200));
end $$;

revoke all on function public.push_subscribe(text, text, text, text) from public, anon;
grant execute on function public.push_subscribe(text, text, text, text) to authenticated;
