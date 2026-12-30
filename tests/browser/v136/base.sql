create schema auth; do $$begin create role anon;exception when duplicate_object then null;end$$; do $$begin create role authenticated;exception when duplicate_object then null;end$$;
grant usage on schema public,auth to anon,authenticated;
create table auth.users(id uuid primary key,email text unique,pw text,raw_user_meta_data jsonb,raw_app_meta_data jsonb,email_confirmed_at timestamptz,confirmation_sent_at timestamptz,created_at timestamptz default now(),last_sign_in_at timestamptz);
create function auth.uid() returns uuid language sql stable as $$select nullif(current_setting('request.uid',true),'')::uuid$$; grant execute on function auth.uid() to anon,authenticated;
create table auth.sessions(id uuid primary key,user_id uuid references auth.users(id) on delete cascade,created_at timestamptz default now());
create function auth.jwt() returns jsonb language sql stable as $$select jsonb_build_object('session_id',nullif(current_setting('request.sid',true),''))$$; grant execute on function auth.jwt() to anon,authenticated;
create table auth.identities(id uuid primary key default gen_random_uuid(),user_id uuid references auth.users(id) on delete cascade,provider text,provider_id text,identity_data jsonb);
