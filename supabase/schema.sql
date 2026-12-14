-- Loops: accounts, saved trips, favorites and campsite watches.
-- Paste this whole file into Supabase → SQL Editor → New query → Run.
-- Safe to run again: every statement is idempotent.

create extension if not exists pgcrypto;

-- ---------------------------------------------------------------- profiles
create table if not exists public.profiles (
  id            uuid primary key references auth.users (id) on delete cascade,
  display_name  text check (char_length(display_name) <= 80),
  home_name     text check (char_length(home_name) <= 80),
  home_ll       double precision[] check (home_ll is null or array_length(home_ll, 1) = 2),
  rig_length_ft numeric(4,1) check (rig_length_ft is null or rig_length_ft between 10 and 60),
  vehicle       text check (char_length(vehicle) <= 80),        -- e.g. "2022 Transit 148 low roof, 2WD"
  drive_type    text check (drive_type is null or drive_type in ('2wd','awd','4wd','4wd-high')),
  prefs         jsonb not null default '{}'::jsonb,              -- food/veg/season/hike mode etc.
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now()
);

-- ---------------------------------------------------------------- trips
-- One row per trip saved from "Build a route" (localStorage vl_mytrips).
create table if not exists public.trips (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references auth.users (id) on delete cascade default auth.uid(),
  client_id   text not null check (char_length(client_id) <= 64),   -- the id the site gave the trip in this browser
  name        text not null default 'My trip' check (char_length(name) <= 120),
  data        jsonb not null,                                       -- the full trip object (route R, dates, notes…)
  is_public   boolean not null default false,
  share_slug  text unique check (share_slug is null or share_slug ~ '^[a-z0-9-]{6,64}$'),
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now(),
  unique (user_id, client_id)
);
create index if not exists trips_user_idx on public.trips (user_id, updated_at desc);

-- ---------------------------------------------------------------- favorites
-- Starred campgrounds. campground_ref = the site's camp slug (data/camps [14])
-- or osm_ref / "R<recgov id>" for nationwide rows.
create table if not exists public.favorites (
  user_id        uuid not null references auth.users (id) on delete cascade default auth.uid(),
  campground_ref text not null check (char_length(campground_ref) <= 160),
  name           text check (char_length(name) <= 160),
  state          text check (char_length(state) <= 2),
  note           text check (char_length(note) <= 1000),
  created_at     timestamptz not null default now(),
  primary key (user_id, campground_ref)
);

-- ---------------------------------------------------------------- watches
-- Open-site alerts. kind: camp | trip | route (same as the site's watch list).
create table if not exists public.watches (
  id              uuid primary key default gen_random_uuid(),
  user_id         uuid not null references auth.users (id) on delete cascade default auth.uid(),
  kind            text not null default 'camp' check (kind in ('camp','trip','route')),
  campground_ref  text check (char_length(campground_ref) <= 160),
  recgov_id       text check (char_length(recgov_id) <= 20),
  url             text check (char_length(url) <= 500),
  name            text check (char_length(name) <= 160),
  spec            jsonb not null default '{}'::jsonb,     -- trip plan key / route legs etc.
  from_date       date not null,
  to_date         date not null,
  nights          smallint check (nights is null or nights between 1 and 30),
  preferred_sites text[] not null default '{}',
  pref_only       boolean not null default false,
  email           text check (email is null or email ~* '^[^@\s]+@[^@\s]+\.[^@\s]+$'),
  active          boolean not null default true,
  last_checked    timestamptz,
  last_notified   timestamptz,
  created_at      timestamptz not null default now(),
  updated_at      timestamptz not null default now(),
  check (to_date >= from_date)
);
create index if not exists watches_user_idx   on public.watches (user_id);
create index if not exists watches_active_idx on public.watches (active, from_date) where active;

-- ---------------------------------------------------------------- updated_at
create or replace function public.touch_updated_at() returns trigger
language plpgsql as $$
begin
  new.updated_at := now();
  return new;
end $$;

drop trigger if exists profiles_touch on public.profiles;
create trigger profiles_touch before update on public.profiles
  for each row execute function public.touch_updated_at();
drop trigger if exists trips_touch on public.trips;
create trigger trips_touch before update on public.trips
  for each row execute function public.touch_updated_at();
drop trigger if exists watches_touch on public.watches;
create trigger watches_touch before update on public.watches
  for each row execute function public.touch_updated_at();

-- ---------------------------------------------------------------- profile on signup
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles (id, display_name)
  values (
    new.id,
    left(coalesce(new.raw_user_meta_data->>'full_name',
                  new.raw_user_meta_data->>'name',
                  new.raw_user_meta_data->>'user_name',
                  split_part(new.email, '@', 1)), 80)
  )
  on conflict (id) do nothing;
  return new;
end $$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

-- ---------------------------------------------------------------- row level security
alter table public.profiles  enable row level security;
alter table public.trips     enable row level security;
alter table public.favorites enable row level security;
alter table public.watches   enable row level security;

-- profiles: only your own
drop policy if exists "profiles self read"   on public.profiles;
drop policy if exists "profiles self insert" on public.profiles;
drop policy if exists "profiles self update" on public.profiles;
create policy "profiles self read"   on public.profiles for select to authenticated using (id = (select auth.uid()));
create policy "profiles self insert" on public.profiles for insert to authenticated with check (id = (select auth.uid()));
create policy "profiles self update" on public.profiles for update to authenticated using (id = (select auth.uid())) with check (id = (select auth.uid()));

-- trips: your own, plus anyone may read a trip its owner made public
drop policy if exists "trips self all"    on public.trips;
drop policy if exists "trips public read" on public.trips;
create policy "trips self all" on public.trips for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy "trips public read" on public.trips for select to anon, authenticated
  using (is_public and share_slug is not null);

-- favorites and watches: only your own
drop policy if exists "favorites self all" on public.favorites;
create policy "favorites self all" on public.favorites for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
drop policy if exists "watches self all" on public.watches;
create policy "watches self all" on public.watches for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

-- Table privileges (Supabase grants these by default; repeated here so a fresh project works).
grant usage on schema public to anon, authenticated;
grant select on public.trips to anon;
grant select, insert, update, delete on public.profiles, public.trips, public.favorites, public.watches to authenticated;

-- Cap per-user rows so one account can't flood the free tier.
create or replace function public.enforce_row_caps() returns trigger
language plpgsql security definer set search_path = public as $$
declare n int; cap int;
begin
  cap := case tg_table_name when 'trips' then 200 when 'favorites' then 1000 when 'watches' then 60 end;
  execute format('select count(*) from public.%I where user_id = $1', tg_table_name) into n using new.user_id;
  if n >= cap then
    raise exception 'limit reached: % % per account', cap, tg_table_name using errcode = 'P0001';
  end if;
  return new;
end $$;
drop trigger if exists trips_cap on public.trips;
create trigger trips_cap before insert on public.trips for each row execute function public.enforce_row_caps();
drop trigger if exists favorites_cap on public.favorites;
create trigger favorites_cap before insert on public.favorites for each row execute function public.enforce_row_caps();
drop trigger if exists watches_cap on public.watches;
create trigger watches_cap before insert on public.watches for each row execute function public.enforce_row_caps();
