-- The rules in the website's social.sql. Run on a throwaway Postgres that has accounts/setup.sql and all the website's server files: psql -v ON_ERROR_STOP=1 -f social.sql
\set QUIET on
begin;
create function pg_temp.mk(n text, dob text, mail text default null) returns uuid language plpgsql as $$ declare i uuid := gen_random_uuid(); begin
  insert into auth.users(id,email,raw_user_meta_data,email_confirmed_at) values (i, coalesce(mail, lower(replace(n,' ',''))||'@x.xx'), jsonb_strip_nulls(jsonb_build_object('username',n,'dob',dob)), now()); return i; end $$;
create function pg_temp.id(n text) returns uuid language sql as $$ select id from public.players where key=lower(n) $$;
create function pg_temp.be(n text) returns void language sql as $$ select set_config('request.uid', coalesce(pg_temp.id(n)::text,''), true) $$;
create function pg_temp.eq(what text, got text, want text) returns void language plpgsql as $$ begin if got is distinct from want then raise exception '%: got %, not %', what, got, want; end if; end $$;
create function pg_temp.no(what text, q text) returns void language plpgsql as $$ begin begin execute q; exception when others then return; end; raise exception 'should fail: %', what; end $$;
create function pg_temp.play(n text) returns void language sql as $$ insert into public.saves(id,data) values (pg_temp.id(n),'{"stats":{"n":{"open":1000}}}') $$;
do $$
declare y text := to_char(current_date - interval '20 years','YYYY-MM-DD'); kid text := to_char(current_date - interval '15 years','YYYY-MM-DD'); r text; j json; i bigint; g text := 'witches-and-wizards';
begin
  -- dates of birth
  perform pg_temp.mk('Ann',y); perform pg_temp.mk('Bob',y); perform pg_temp.mk('Cat',y); perform pg_temp.mk('Kid',kid); perform pg_temp.mk('Old',null); perform pg_temp.mk('Boss',y,'boss@mystix.games'); perform pg_temp.mk('Modi',y);
  perform pg_temp.no('3 years old', format('select pg_temp.mk(''Baby'',%L)', to_char(current_date - interval '4 years' + interval '1 day','YYYY-MM-DD')));
  perform pg_temp.mk('Four', to_char(current_date - interval '4 years','YYYY-MM-DD')); perform pg_temp.mk('Aged', to_char(current_date - interval '126 years' + interval '1 day','YYYY-MM-DD'));
  perform pg_temp.no('126', format('select pg_temp.mk(''Anci'',%L)', to_char(current_date - interval '126 years','YYYY-MM-DD')));
  perform pg_temp.no('no date', 'select pg_temp.mk(''Nope'',''2000-02-31'')'); perform pg_temp.no('text', 'select pg_temp.mk(''Nope'',''hello'')');
  perform pg_temp.be('Old'); perform pg_temp.eq('no dob', public.mx_chat(g,0)->>'state','age'); perform pg_temp.eq('no dob say', public.mx_say(g,'hi'),'age'); perform pg_temp.eq('bad', public.mx_age(current_date),'bad');
  perform pg_temp.eq('give', public.mx_age(kid::date),'minor'); perform pg_temp.eq('once', public.mx_age(y::date),'minor'); perform pg_temp.eq('minor', public.mx_chat(g,0)->>'state','minor');
  -- friends
  perform pg_temp.be('Ann'); perform pg_temp.eq('nobody', public.mx_friend('Zed','ask'),'nobody'); perform pg_temp.eq('self', public.mx_friend('ann','ask'),'self'); perform pg_temp.eq('ask', public.mx_friend('BOB','ask'),'ok'); perform pg_temp.eq('sent', public.mx_friends()#>>'{sent,0,name}','Bob');
  perform pg_temp.eq('not yet', public.mx_dm('Bob','hi'),'no'); perform pg_temp.eq('no self accept', public.mx_friend('Bob','accept'),'gone');
  perform pg_temp.be('Bob'); perform pg_temp.eq('asks', public.mx_ping()->>'asks','1'); perform pg_temp.eq('accept', public.mx_friend('Ann','accept'),'friends'); perform pg_temp.eq('list', public.mx_friends()#>>'{list,0,name}','Ann'); perform pg_temp.eq('fav', public.mx_friend('Ann','fav'),'ok'); perform pg_temp.eq('is fav', public.mx_friends()#>>'{list,0,fav}','true');
  perform pg_temp.be('Ann'); perform pg_temp.eq('my side', public.mx_friends()#>>'{list,0,fav}','false'); perform pg_temp.eq('already', public.mx_friend('Bob','ask'),'already');
  perform public.mx_friend('Kid','ask'); perform pg_temp.be('Kid'); perform pg_temp.eq('crossed asks', public.mx_friend('Ann','ask'),'friends');
  -- direct messages: only between friends who are both adults
  perform pg_temp.eq('kid sends', public.mx_dm('Ann','hi'),'no'); perform pg_temp.eq('kid reads', public.mx_dms('Ann')->>'state','no'); perform pg_temp.eq('kid has none', public.mx_friends()->>'dm','false');
  perform pg_temp.be('Ann'); perform pg_temp.eq('to kid', public.mx_dm('Kid','hi'),'no'); perform pg_temp.eq('dm', public.mx_dm('Bob','  hello   there '),'ok'); perform pg_temp.eq('dm slow', public.mx_dm('Bob','again'),'slow'); perform pg_temp.eq('dm empty', public.mx_dm('Bob',' '),'bad');
  perform pg_temp.be('Cat'); perform pg_temp.eq('stranger', public.mx_dms('Bob')->>'state','no'); select id into i from public.dms; perform pg_temp.eq('stranger report', public.mx_dm_report(i),'gone');
  perform pg_temp.be('Bob'); perform pg_temp.eq('unread', public.mx_ping()->>'unread','1'); perform pg_temp.eq('unread by', public.mx_friends()#>>'{list,0,unread}','1'); perform pg_temp.eq('read', public.mx_dms('Ann')#>>'{list,0,body}','hello there'); perform pg_temp.eq('now read', public.mx_ping()->>'unread','0'); perform pg_temp.eq('report', public.mx_dm_report(i),'ok');
  -- friendly battles
  perform pg_temp.be('Ann'); perform pg_temp.eq('battle', public.mx_battle('Bob','1234'),'ok'); perform pg_temp.eq('one a minute', left(public.mx_battle('Kid','1234'),5),'slow '); perform pg_temp.eq('not a friend', public.mx_battle('Cat','1234'),'gone'); perform public.mx_ping('{"c":"4321","n":1}');
  perform pg_temp.be('Bob'); perform pg_temp.eq('invite', public.mx_ping()#>>'{battles,0,code}','1234'); perform pg_temp.eq('lobby', public.mx_ping()#>>'{lobbies,0,l,c}','4321'); perform public.mx_battle_done('Ann'); perform pg_temp.eq('answered', public.mx_ping()->>'battles','[]');
  perform pg_temp.be('Cat'); perform pg_temp.eq('strangers see no lobby', public.mx_ping()->>'lobbies','[]'); perform pg_temp.be('Ann'); perform pg_temp.eq('an answer does not reset the minute', left(public.mx_battle('Bob','1234'),5),'slow ');
  -- the chat, moderators, mutes and bans
  perform pg_temp.play('Ann'); perform pg_temp.play('Bob'); perform pg_temp.play('Modi'); perform pg_temp.eq('say', public.mx_say(g,'hello all'),'ok'); perform pg_temp.eq('slow', public.mx_say(g,'x'),'slow'); select max(id) into i from public.chat;
  perform pg_temp.no('not a moderator', format('select public.mx_hush(%s,''mute'',60)',i)); perform pg_temp.no('not team', 'select public.mx_set_mod(''Ann'',true)');
  perform pg_temp.be('Boss'); perform pg_temp.eq('make mod', public.mx_set_mod('Modi',true),'ok'); perform pg_temp.eq('boss says', public.mx_say(g,'team'),'ok');
  perform pg_temp.be('Modi'); perform pg_temp.eq('mod says', public.mx_say(g,'mod'),'ok'); perform pg_temp.no('mods make no mods', 'select public.mx_set_mod(''Ann'',true)'); perform pg_temp.eq('mod on team', public.mx_hush((select max(c.id) from public.chat c where c.player=pg_temp.id('Boss')),'ban',60),'team');
  perform pg_temp.eq('mute', public.mx_hush(i,'mute',930),'ok'); perform pg_temp.eq('mute for good', public.mx_hush(i,'mute',-1),'bad'); perform pg_temp.eq('sees it', (public.mx_chat(g,0)#>>'{list,0,mute}' is not null)::text,'true');
  update public.chat set at = at - interval '1 minute';
  perform pg_temp.be('Ann'); perform pg_temp.eq('muted', left(public.mx_say(g,'x'),6),'muted '); perform pg_temp.eq('can read', public.mx_chat(g,0)->>'state','ok'); update public.dms set at = at - interval '1 minute'; perform pg_temp.eq('muted dm', public.mx_dm('Bob','still here'),'ok');
  perform pg_temp.be('Modi'); perform pg_temp.eq('ban', public.mx_hush(i,'ban',90061),'ok'); perform pg_temp.be('Ann'); j := public.mx_chat(g,0); perform pg_temp.eq('banned', j->>'state','banned'); perform pg_temp.eq('no list', j->>'list',null); perform pg_temp.eq('until', (j->>'until' is not null)::text,'true'); update public.dms set at = at - interval '1 minute'; perform pg_temp.eq('banned dm', public.mx_dm('Bob','and here'),'ok');
  perform pg_temp.be('Modi'); perform pg_temp.eq('for good', public.mx_hush(i,'ban',-1),'ok'); perform pg_temp.be('Ann'); perform pg_temp.eq('no dm', public.mx_dm('Bob','x'),'no'); perform pg_temp.be('Bob'); perform pg_temp.eq('nor to them', public.mx_dm('Ann','x'),'no');
  perform pg_temp.be('Modi'); perform pg_temp.eq('lift', public.mx_hush(i,'ban',0),'ok'); perform public.mx_hush(i,'mute',0); perform pg_temp.be('Ann'); perform pg_temp.eq('back', public.mx_say(g,'back'),'ok');
  -- 1000 messages, and old ones stay
  insert into public.chat(game,player,body,at) select g, pg_temp.id('Cat'), 'n'||n, now() - interval '90 days' from generate_series(1,1200) n; update public.chat set at = at - interval '1 minute'; perform public.mx_say(g,'last'); perform pg_temp.eq('1000', (select count(*) from public.chat)::text,'1000'); perform pg_temp.eq('newest', (select body from public.chat order by id desc limit 1),'last');
  perform pg_temp.eq('page', json_array_length(public.mx_chat(g,0)->'list')::text,'50'); perform pg_temp.eq('older', (public.mx_chat(g,0,(public.mx_chat(g,0)#>>'{list,0,id}')::bigint)#>>'{list,49,body}'),'n1151');
  -- block
  perform pg_temp.be('Bob'); perform pg_temp.eq('block', public.mx_friend('Ann','block'),'ok'); perform pg_temp.eq('gone', public.mx_friends()->>'list','[]'); perform pg_temp.be('Ann'); perform pg_temp.eq('looks the same', public.mx_friend('Bob','ask'),'ok'); perform pg_temp.be('Bob'); perform pg_temp.eq('but is not', public.mx_friends()->>'asks','[]');
  -- the admin page: the team and nobody else
  perform pg_temp.be('Modi'); perform pg_temp.no('mod admin','select public.mx_admin()'); perform pg_temp.no('mod log','select public.mx_admin_log()'); perform pg_temp.no('mod reports','select public.mx_admin_reports()'); perform pg_temp.no('mod admin chat','select public.mx_admin_chat()'); perform pg_temp.no('mod says','select public.mx_admin_say(''x'')'); perform pg_temp.no('mod done','select public.mx_admin_done(''dm'',1,true)');
  perform pg_temp.be('Boss'); j := public.mx_admin('ann@x'); perform pg_temp.eq('found', j->>'found','1'); perform pg_temp.eq('email', j#>>'{list,0,email}','ann@x.xx'); perform pg_temp.eq('no dob in it', (public.mx_admin()::text ~ 'dob')::text,'false');
  j := public.mx_admin_reports(); perform pg_temp.eq('dm report', j#>>'{0,body}','hello there'); perform pg_temp.eq('by', j#>>'{0,by_name}','Bob'); perform pg_temp.eq('handled', public.mx_admin_done('dm',(j#>>'{0,no}')::bigint,true),'ok'); perform pg_temp.eq('gone from the list', public.mx_admin_reports()::text,'[]'); perform pg_temp.eq('in the other', public.mx_admin_reports(true)#>>'{0,kind}','dm');
  perform pg_temp.eq('team chat', public.mx_admin_say('hi team'),'ok'); perform pg_temp.eq('team reads', public.mx_admin_chat()#>>'{0,body}','hi team');
  perform pg_temp.eq('log', (select string_agg(what||':'||name||':'||coalesce(by_name,''),' ' order by id) from public.admin_log where what <> 'new'),'report:Ann:Bob mod:Modi:Boss mute:Ann:Modi ban:Ann:Modi ban:Ann:Modi unban:Ann:Modi unmute:Ann:Modi'); perform pg_temp.eq('new accounts', (select count(*) from public.admin_log where what = 'new')::text,'9');
  perform pg_temp.no('guest', $q$ select set_config('request.uid','',true); select public.mx_friends() $q$);
end $$;
-- closed to everyone else
do $$ declare t text; begin
  if exists (select 1 from pg_class c where c.relnamespace='public'::regnamespace and c.relkind='r' and not c.relrowsecurity and c.relname in ('mods','friends','friend_asks','battles','around','dms','dm_reports','admin_chat','admin_log')) then raise exception 'a table is open'; end if;
  foreach t in array array['mods','friends','friend_asks','battles','around','dms','dm_reports','chat_people','admin_chat','admin_log'] loop if has_table_privilege('authenticated','public.'||t,'select') or has_table_privilege('anon','public.'||t,'select') then raise exception 'readable: %', t; end if; end loop;
  select string_agg(proname,', ') into t from pg_proc where pronamespace='public'::regnamespace and proname ~ '^(mx_(friends?|dms?|dm_.*|admin.*|battle.*|ping|hush|set_mod|mod|chat.*|say|born_ok|age)|ww_claim)$' and has_function_privilege('anon',oid,'execute'); if t is not null then raise exception 'open to anyone: %', t; end if;
  select string_agg(proname,', ') into t from pg_proc where pronamespace='public'::regnamespace and proname in ('mx_mod','mx_dm_ok','mx_dm_pair','mx_chat_state','mx_adult') and has_function_privilege('authenticated',oid,'execute'); if t is not null then raise exception 'inside only: %', t; end if;
end $$;
rollback;
\echo social rules OK
