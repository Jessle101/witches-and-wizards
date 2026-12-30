-- Witches and Wizards: accounts and saves.
-- Paste all of this into Supabase > SQL Editor and press Run. Running it again is safe and deletes nothing.

create table if not exists public.players (
  id uuid primary key references auth.users(id) on delete cascade,
  name text not null,
  key text not null unique            -- the name in small letters: this is what makes names unique
);
create table if not exists public.saves (
  id uuid primary key references public.players(id) on delete cascade,
  rev bigint not null default 1,      -- goes up by 1 with every save, so an older device cannot overwrite a newer one
  data text not null,
  at timestamptz not null default now()
);
-- Nobody reads or writes the tables directly. Only the functions below can.
alter table public.players enable row level security;
alter table public.saves enable row level security;
revoke all on public.players, public.saves from anon, authenticated;

create or replace function public.ww_clean(p text) returns text language sql immutable set search_path = '' as
$$ select normalize(coalesce(p,''), NFC) $$;

-- 3 to 15 characters: letters A to Z, numbers, Chinese, Japanese, Korean, and at most one space, never first or last.
-- Not only numbers, and no name that looks like the people who run the game
create or replace function public.ww_name_ok(p text) returns boolean language sql immutable set search_path = '' as
$$ select char_length(p) between 3 and 15 and p ~ '^[A-Za-z0-9\u3005\u3041-\u3096\u309D\u309E\u30A1-\u30FA\u30FC-\u30FE\u3131-\u3163\u3400-\u4DBF\u4E00-\u9FFF\uAC00-\uD7A3]+( [A-Za-z0-9\u3005\u3041-\u3096\u309D\u309E\u30A1-\u30FA\u30FC-\u30FE\u3131-\u3163\u3400-\u4DBF\u4E00-\u9FFF\uAC00-\uD7A3]+)?$'
  and p !~ '^[0-9 ]+$' and replace(lower(p), ' ', '') !~ '^(admin|administrator|moderator|mod|support|staff|official|system|developer|owner|guest|yourname)[0-9]*$' $$;

-- a new account: its name is checked and taken here, in the same step, so two people can never get the same one
create or replace function public.ww_new_player() returns trigger language plpgsql security definer set search_path = '' as $$
declare n text := public.ww_clean(new.raw_user_meta_data->>'username');
begin
  if not public.ww_name_ok(n) then raise exception 'bad username'; end if;
  insert into public.players(id, name, key) values (new.id, n, lower(n));
  return new;
end $$;
drop trigger if exists ww_new_player on auth.users;
create trigger ww_new_player after insert on auth.users for each row execute function public.ww_new_player();

-- is this name free? Also clears sign-ups for this name or email that nobody verified within an hour
create or replace function public.ww_name_state(p_name text, p_email text) returns text language plpgsql security definer set search_path = '' as $$
declare n text := public.ww_clean(p_name);
begin
  if not public.ww_name_ok(n) then return 'bad'; end if;
  delete from auth.users u where u.email_confirmed_at is null
    and coalesce(u.confirmation_sent_at, u.created_at) < now() - interval '1 hour'
    and (u.email = lower(btrim(p_email)) or u.id = (select p.id from public.players p where p.key = lower(n)));
  -- your own unverified sign-up does not block you
  if exists (select 1 from public.players p join auth.users u on u.id = p.id where p.key = lower(n)
    and not (u.email_confirmed_at is null and u.email = lower(btrim(p_email)))) then return 'taken'; end if;
  return 'ok';
end $$;

-- Abandon Account Creation: only an unverified account, and only from the device that started it
create or replace function public.ww_abandon(p_email text, p_ticket text) returns void language sql security definer set search_path = '' as $$
  delete from auth.users where email = lower(btrim(p_email)) and email_confirmed_at is null
    and char_length(p_ticket) >= 32 and raw_user_meta_data->>'ticket' = p_ticket $$;

-- right after verifying: take the name you typed, if someone else had started a sign-up with your email
create or replace function public.ww_claim(p_name text) returns text language plpgsql security definer set search_path = '' as $$
declare n text := public.ww_clean(p_name);
begin
  if not public.ww_name_ok(n) then return 'bad'; end if;
  if not exists (select 1 from auth.users where id = auth.uid() and email_confirmed_at > now() - interval '15 minutes') then return 'late'; end if;
  update public.players set name = n, key = lower(n) where id = auth.uid();
  return 'ok';
exception when unique_violation then return 'taken';
end $$;

-- Live since 28 December 2026 (migration ww_min_build). To change it, apply only this block and the two functions below it, never this whole file,
-- because the revoke at the end would switch off the website's own functions.
-- The oldest build of the game that may still load and save. The game sends its build as x-client-info: ww/88.
-- After a release is live: update public.ww_min set build = <game in apps/version.json>;
create table if not exists public.ww_min(one boolean primary key default true check (one), build int not null);
insert into public.ww_min(build) values (0) on conflict do nothing;
alter table public.ww_min enable row level security;
create or replace function public.ww_fresh() returns boolean language plpgsql stable security definer set search_path = '' as $$
declare h text := nullif(current_setting('request.headers', true), '')::json->>'x-client-info';
begin
  if coalesce(substring(h from '^ww/([0-9]{1,6})$')::int, 0) < (select build from public.ww_min) then raise sqlstate 'PT426' using message = 'update required'; end if;
  return true;
end $$;

-- your name and save. The save itself is only sent when it is not the one you already have
create or replace function public.ww_load(p_rev bigint) returns json language sql stable security definer set search_path = '' as $$
  select json_build_object('name', p.name, 'rev', coalesce(s.rev, 0), 'data', case when s.rev is distinct from p_rev then s.data end)
  from public.players p left join public.saves s on s.id = p.id where p.id = auth.uid() and (select public.ww_fresh()) $$;

-- writes your save. p_rev is the save it was made from. The answer is the new number, or -1 when another device saved in between
create or replace function public.ww_save(p_data text, p_rev bigint) returns bigint language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid(); r bigint;
begin
  if me is null then raise exception 'not logged in'; end if;
  perform public.ww_fresh();
  if not public.mx_seated() then raise sqlstate 'PT409' using message = 'logged in elsewhere'; end if;   -- presence.sql of the website
  if octet_length(p_data) > 1000000 or json_typeof(p_data::json) <> 'object' then raise exception 'bad save'; end if;
  if p_rev = 0 then
    insert into public.saves(id, data) values (me, p_data) on conflict (id) do nothing returning rev into r;
  else
    update public.saves set data = p_data, rev = rev + 1, at = now() where id = me and rev = p_rev returning rev into r;
  end if;
  return coalesce(r, -1);
end $$;

revoke execute on all functions in schema public from public, anon, authenticated;
grant execute on function public.ww_name_state(text,text), public.ww_abandon(text,text) to anon, authenticated;
grant execute on function public.ww_claim(text), public.ww_load(bigint), public.ww_save(text,bigint) to authenticated;
