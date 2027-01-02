-- Witches and Wizards: older copies of every online save, so that a bad one can be undone. Run once, after setup.sql. It only adds things:
-- no save, table or function that is there changes, and the game does not need it. Running it again is safe and deletes nothing.
-- Way back: drop trigger ww_keep on public.saves;

-- at = when that save was made, kept = when it was replaced. why: 'less' = the new one had fewer achievements, purchases or points ever earned, 'hour' = the usual copy, at most one an hour
create table if not exists public.saves_past (
  player uuid not null references public.players(id) on delete cascade,
  rev bigint not null, data text not null, at timestamptz not null, kept timestamptz not null default now(), why text not null,
  primary key (player, rev)
);
alter table public.saves_past enable row level security;
revoke all on public.saves_past from public, anon, authenticated;

-- what never goes down in a save: [achievements, things bought, Prestige Points ever earned]
create or replace function public.ww_sum(p_data text) returns numeric[] language plpgsql immutable set search_path = '' as $$
declare d json := p_data::json;
begin
  return array[
    case when json_typeof(d #> '{ui,ach}') = 'object' then (select count(*) from json_object_keys(d #> '{ui,ach}')) else 0 end,
    case when json_typeof(d -> 'bought') = 'array' then json_array_length(d -> 'bought') else 0 end,
    case when (d #>> '{stats,n,points}') ~ '^[0-9]{1,15}(\.[0-9]+)?$' then (d #>> '{stats,n,points}')::numeric else 0 end];
end $$;

-- before a save is replaced. A save must never fail because of this
create or replace function public.ww_keep() returns trigger language plpgsql security definer set search_path = '' as $$
declare a numeric[]; b numeric[]; w text;
begin
  begin
    if new.data is not distinct from old.data then return new; end if;
    a := public.ww_sum(old.data); b := public.ww_sum(new.data);
    if b[1] < a[1] or b[2] < a[2] or b[3] < a[3] then w := 'less';
    elsif not exists (select 1 from public.saves_past p where p.player = old.id and p.kept > now() - interval '1 hour') then w := 'hour'; end if;
    if w is not null then
      insert into public.saves_past (player, rev, data, at, why) values (old.id, old.rev, old.data, old.at, w) on conflict do nothing;
      -- the newest 20, every 'less' of the last 30 days up to 40, and the last copy of each of the last 30 days
      delete from public.saves_past p where p.player = old.id
        and p.rev not in (select x.rev from public.saves_past x where x.player = old.id order by x.kept desc, x.rev desc limit 20)
        and p.rev not in (select x.rev from public.saves_past x where x.player = old.id and x.why = 'less' and x.kept > now() - interval '30 days' order by x.kept desc limit 40)
        and p.rev not in (select distinct on (x.kept::date) x.rev from public.saves_past x where x.player = old.id and x.kept > now() - interval '30 days' order by x.kept::date, x.kept desc, x.rev desc);
    end if;
  exception when others then null; end;
  return new;
end $$;
drop trigger if exists ww_keep on public.saves;
create trigger ww_keep before update of data on public.saves for each row execute function public.ww_keep();

-- For the team only, in the SQL Editor. Nobody can call these from the game or the website.
-- Look:    select * from public.ww_past('Max');
-- Restore: select public.ww_restore('Max', 123);      the save that is there now is kept as well
create or replace function public.ww_past(p_name text) returns table(rev bigint, made timestamptz, replaced timestamptz, why text, achievements numeric, bought numeric, earned numeric, points text) language sql stable security definer set search_path = '' as $$
  select h.rev, h.at, h.kept, h.why, s.v[1], s.v[2], s.v[3], h.data::json ->> 'points' from public.players p join public.saves_past h on h.player = p.id, lateral (select public.ww_sum(h.data) as v) s where p.key = lower(p_name) order by h.rev desc $$;
create or replace function public.ww_restore(p_name text, p_rev bigint) returns bigint language plpgsql security definer set search_path = '' as $$
declare me uuid := (select id from public.players where key = lower(p_name)); d text; r bigint;
begin
  select data into d from public.saves_past where player = me and rev = p_rev;
  if d is null then raise exception 'no such copy'; end if;
  insert into public.saves_past (player, rev, data, at, why) select id, rev, data, at, 'restore' from public.saves where id = me on conflict do nothing;
  update public.saves set data = d, rev = rev + 1, at = now() where id = me returning rev into r;
  return r;
end $$;
revoke execute on function public.ww_sum(text), public.ww_keep(), public.ww_past(text), public.ww_restore(text, bigint) from public, anon, authenticated;
