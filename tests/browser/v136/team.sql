create or replace function public.mx_team(p_player uuid) returns boolean language sql stable security definer set search_path = '' as $$ select exists (select 1 from auth.users u where u.id = p_player and u.email_confirmed_at is not null and right(lower(u.email), 13) = '@mystix.games') $$;
revoke execute on function public.mx_team(uuid) from public, anon, authenticated;
create table if not exists public.pictures(player uuid primary key references public.players(id) on delete cascade, pic text not null check(char_length(pic)<=80000)); alter table public.pictures enable row level security;
create table if not exists public.reviews(game text, player uuid, stars int2, body text, at timestamptz default now(), primary key(game,player));create table if not exists public.apps_open(player uuid primary key);create table if not exists public.downloads(game text, system text, url text);
create or replace function public.mx_found(p uuid) returns integer language sql as 'select 0';
