-- Loops passport leaderboard: compare points with friends you invite.
-- Run once in the Supabase SQL Editor (after schema.sql). Safe to run again.
--
-- What is shared: only a summary row (name you choose, points, stamp/park/state/badge counts, rank title),
-- and only with people you are friends with. Friendships are made by sharing an invite code; never your
-- places, dates or locations. Leaving the leaderboard deletes your row.

create table if not exists public.passport_scores (
  user_id      uuid primary key references auth.users (id) on delete cascade,
  display_name text not null default 'Traveler' check (char_length(display_name) between 1 and 40),
  points       integer not null default 0 check (points >= 0),
  stamps       integer not null default 0 check (stamps >= 0),
  parks        integer not null default 0 check (parks >= 0),
  states       integer not null default 0 check (states >= 0),
  badges       integer not null default 0 check (badges >= 0),
  rank         text check (char_length(rank) <= 40),
  updated_at   timestamptz not null default now()
);

create table if not exists public.passport_invites (
  code       text primary key,
  user_id    uuid not null unique references auth.users (id) on delete cascade,
  created_at timestamptz not null default now()
);

create table if not exists public.friendships (
  user_id    uuid not null references auth.users (id) on delete cascade,
  friend_id  uuid not null references auth.users (id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (user_id, friend_id),
  check (user_id <> friend_id)
);
create index if not exists friendships_friend_idx on public.friendships (friend_id);

alter table public.passport_scores  enable row level security;
alter table public.passport_invites enable row level security;
alter table public.friendships      enable row level security;

-- Scores: you see your own row and your friends' rows; you write only your own.
drop policy if exists "scores: read own and friends" on public.passport_scores;
create policy "scores: read own and friends" on public.passport_scores for select to authenticated
  using (user_id = (select auth.uid())
         or exists (select 1 from public.friendships f where f.user_id = (select auth.uid()) and f.friend_id = passport_scores.user_id));
drop policy if exists "scores: insert own" on public.passport_scores;
create policy "scores: insert own" on public.passport_scores for insert to authenticated with check (user_id = (select auth.uid()));
drop policy if exists "scores: update own" on public.passport_scores;
create policy "scores: update own" on public.passport_scores for update to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
drop policy if exists "scores: delete own" on public.passport_scores;
create policy "scores: delete own" on public.passport_scores for delete to authenticated using (user_id = (select auth.uid()));

-- Invites and friendships: read your own; changes only go through the functions below.
drop policy if exists "invites: read own" on public.passport_invites;
create policy "invites: read own" on public.passport_invites for select to authenticated using (user_id = (select auth.uid()));
drop policy if exists "friends: read own" on public.friendships;
create policy "friends: read own" on public.friendships for select to authenticated using (user_id = (select auth.uid()));

grant select, insert, update, delete on public.passport_scores to authenticated;
grant select on public.passport_invites, public.friendships to authenticated;
revoke all on public.passport_scores, public.passport_invites, public.friendships from anon;

-- Your invite code (made the first time you ask). fresh => true replaces it, so old links stop working.
create or replace function public.passport_invite_code(fresh boolean default false)
returns text language plpgsql security definer set search_path = public as $$
declare me uuid := auth.uid(); c text;
begin
  if me is null then raise exception 'sign in first'; end if;
  if fresh then delete from passport_invites where user_id = me; end if;
  select code into c from passport_invites where user_id = me;
  if c is null then
    loop
      c := upper(substr(replace(gen_random_uuid()::text, '-', ''), 1, 8));
      exit when not exists (select 1 from passport_invites where code = c);
    end loop;
    insert into passport_invites (code, user_id) values (c, me);
  end if;
  return c;
end $$;

-- Wrong codes tried, so nobody can guess their way into strangers' leaderboards (30 an hour).
create table if not exists public.passport_invite_misses (
  user_id uuid not null references auth.users (id) on delete cascade,
  at      timestamptz not null default now()
);
create index if not exists passport_invite_misses_idx on public.passport_invite_misses (user_id, at);
alter table public.passport_invite_misses enable row level security;
revoke all on public.passport_invite_misses from anon, authenticated;

-- Accept a friend's code: makes the friendship both ways. Returns their leaderboard name,
-- 'self' for your own code, or null when the code is unknown.
create or replace function public.passport_accept_invite(invite text)
returns text language plpgsql security definer set search_path = public as $$
declare me uuid := auth.uid(); owner uuid; nm text;
begin
  if me is null then raise exception 'sign in first'; end if;
  if (select count(*) from passport_invite_misses m where m.user_id = me and m.at > now() - interval '1 hour') >= 30 then
    raise exception 'too many wrong codes; try again in an hour';
  end if;
  select i.user_id into owner from passport_invites i where i.code = upper(trim(invite));
  if owner is null then
    delete from passport_invite_misses m where m.user_id = me and m.at < now() - interval '1 day';
    insert into passport_invite_misses (user_id) values (me);
    return null;
  end if;
  if owner = me then return 'self'; end if;
  insert into friendships (user_id, friend_id) values (me, owner), (owner, me) on conflict do nothing;
  select s.display_name into nm from passport_scores s where s.user_id = owner;
  return coalesce(nm, 'your friend');
end $$;

-- Unfriend (both ways).
create or replace function public.passport_remove_friend(friend uuid)
returns void language plpgsql security definer set search_path = public as $$
declare me uuid := auth.uid();
begin
  if me is null then raise exception 'sign in first'; end if;
  delete from friendships where (user_id = me and friend_id = friend) or (user_id = friend and friend_id = me);
end $$;

revoke all on function public.passport_invite_code(boolean), public.passport_accept_invite(text), public.passport_remove_friend(uuid) from public, anon;
grant execute on function public.passport_invite_code(boolean), public.passport_accept_invite(text), public.passport_remove_friend(uuid) to authenticated;
