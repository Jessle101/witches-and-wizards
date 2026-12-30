-- The rules in the website's presence.sql and the VIP flair. Same way to run as social.sql, on a database made with tests/browser/v136/base.sql
\set QUIET on
begin;
create function pg_temp.mk(n text) returns uuid language plpgsql as $$ declare i uuid := gen_random_uuid(); begin insert into auth.users(id,email,raw_user_meta_data,email_confirmed_at,created_at) values (i, lower(n)||'@x.xx', jsonb_build_object('username',n,'dob','1990-01-01'), now(), now() - interval '90 days'); return i; end $$;
create function pg_temp.id(n text) returns uuid language sql as $$ select id from public.players where key=lower(n) $$;
create table pg_temp.k(n text primary key, sid uuid);
create function pg_temp.login(n text, s text) returns void language sql as $$ with a as (insert into auth.sessions(id,user_id) values (gen_random_uuid(), pg_temp.id(n)) returning id) insert into pg_temp.k select n||s, id from a $$;
create function pg_temp.be(n text, s text) returns void language sql as $$ select set_config('request.uid', coalesce(pg_temp.id(n)::text,''), true), set_config('request.sid', coalesce((select sid::text from pg_temp.k where k.n = be.n||s),''), true); select null::void $$;
create function pg_temp.eq(what text, got text, want text) returns void language plpgsql as $$ begin if got is distinct from want then raise exception '%: got %, not %', what, got, want; end if; end $$;
create function pg_temp.no(what text, q text) returns void language plpgsql as $$ begin begin execute q; exception when others then return; end; raise exception 'should fail: %', what; end $$;
create function pg_temp.age(i interval) returns text language plpgsql as $$ begin update public.seats set at = now() - i - interval '1 hour', active = now() - i where player = pg_temp.id('Ann'); return null; end $$;
do $$
declare hid text; off_ text;
begin
  perform pg_temp.mk('Ann'); perform pg_temp.mk('Bob'); perform pg_temp.mk('Cat'); insert into public.friends(player,friend) values (pg_temp.id('Bob'),pg_temp.id('Ann')),(pg_temp.id('Bob'),pg_temp.id('Cat'));
  perform pg_temp.login('Ann',s) from unnest(array['web1','web2','app1','app2']) s; perform pg_temp.login('Bob','web1');
  perform set_config('request.headers','{"x-client-info":"ww/999999"}',true);
  -- one website log-in and one game log-in, and neither ends the other
  perform pg_temp.be('Ann','web1'); perform pg_temp.eq('first', public.mx_sit('site')->>'state','ok'); perform pg_temp.be('Ann','app1'); perform pg_temp.eq('game', public.mx_sit('game',true)->>'state','ok'); perform pg_temp.eq('save', public.ww_save('{"a":1}',0)::text,'1');
  perform pg_temp.be('Ann','web2'); perform pg_temp.eq('an old open page takes nothing', public.mx_sit('site')->>'state','out'); perform pg_temp.eq('a new log-in does', public.mx_sit('site',true)->>'state','ok'); perform pg_temp.eq('again is fine', public.mx_sit('site')->>'state','ok');
  perform pg_temp.be('Ann','web1'); perform pg_temp.eq('older page is out', public.mx_sit('site')->>'state','out'); perform pg_temp.eq('and cannot come back by itself', public.mx_sit('site',true)->>'state','out'); perform pg_temp.eq('its log-in is gone', (select count(*)::text from auth.sessions a join pg_temp.k on k.sid = a.id where k.n = 'Annweb1'),'0');
  perform pg_temp.be('Ann','app1'); perform pg_temp.eq('game stays', public.mx_sit('game')->>'state','ok');
  perform pg_temp.be('Ann','app2'); perform pg_temp.no('save without the place','select public.ww_save(''{"a":2}'',1)'); perform public.mx_sit('game',true); perform pg_temp.eq('newer game saves', public.ww_save('{"a":2}',1)::text,'2');
  perform pg_temp.be('Ann','app1'); perform pg_temp.no('older game cannot save','select public.ww_save(''{"a":3}'',2)'); perform pg_temp.eq('save is safe', (select data from public.saves where id = pg_temp.id('Ann')),'{"a":2}');
  -- the game inside the website uses the website's log-in: losing the game place must not log the website out
  perform pg_temp.be('Ann','web2'); perform pg_temp.eq('play on the site', public.mx_sit('game',true,0,true)->>'state','ok'); perform pg_temp.login('Ann','app3'); perform pg_temp.be('Ann','app3'); perform public.mx_sit('game',true);
  perform pg_temp.be('Ann','web2'); perform pg_temp.eq('game on the site is out', public.mx_sit('game')->>'state','out'); perform pg_temp.eq('website is not', public.mx_sit('site')->>'state','ok'); perform pg_temp.eq('and can take it back', public.mx_sit('game',true,0,true)->>'state','ok');
  -- a place is free after a log-out
  delete from auth.sessions a using pg_temp.k where k.sid = a.id and k.n = 'Annweb2'; perform pg_temp.login('Ann','web4'); perform pg_temp.be('Ann','web4'); perform pg_temp.eq('free after logging out', public.mx_sit('site')->>'state','ok');
  -- online, idle after an hour on both, invisible without a session
  perform pg_temp.be('Bob','web1'); perform pg_temp.eq('online', public.mx_states(array['ann','Cat','Nobody'])::jsonb::text,'{"Cat": "", "ann": "on", "Nobody": ""}'); perform pg_temp.eq('friends', public.mx_friends()#>>'{list,0,st}','on');
  update public.seats set active = now() - interval '61 minutes' where player = pg_temp.id('Ann'); perform pg_temp.eq('idle', public.mx_states(array['Ann'])->>'Ann','idle');
  perform pg_temp.be('Ann','web4'); perform pg_temp.eq('still idle', public.mx_sit('site',false,3700)->>'show','idle'); perform pg_temp.eq('touched', public.mx_sit('site',false,5)->>'show','on'); perform pg_temp.eq('an idle tab does not undo it', public.mx_sit('site',false,9000)->>'show','on');
  -- always invisible gives the same answers as no session
  insert into public.around(player,at,lobby) values (pg_temp.id('Ann'),now(),'{"c":"1234"}'); perform pg_temp.be('Bob','web1'); perform pg_temp.eq('lobby shows', public.mx_ping()#>>'{lobbies,0,name}','Ann');
  perform pg_temp.be('Ann','web4'); perform pg_temp.eq('off at first', public.mx_hide()::text,'false'); perform pg_temp.eq('hide', public.mx_hide(true)::text,'true');
  perform pg_temp.be('Bob','web1'); hid := public.mx_friends()::text||public.mx_states(array['Ann'])::text||(public.mx_ping()::jsonb->'lobbies')::text; perform pg_temp.be('Ann','web4'); perform public.mx_hide(false);
  update public.seats set at = now() - interval '1 day' where player = pg_temp.id('Ann'); update public.around set at = now() - interval '1 day'; perform pg_temp.be('Bob','web1'); off_ := public.mx_friends()::text||public.mx_states(array['Ann'])::text||(public.mx_ping()::jsonb->'lobbies')::text; perform pg_temp.eq('hidden looks the same as away', hid, off_);
  perform pg_temp.be('Nobody',''); perform pg_temp.eq('logged out', public.mx_states(array['Ann'])::text,null); perform pg_temp.no('logged out sit','select public.mx_sit(''site'')');
  -- the line on a public profile
  perform pg_temp.be('Ann','web4'); perform public.mx_sit('site',false,0); perform pg_temp.login('Ann','app9'); perform pg_temp.be('Ann','app9'); perform public.mx_sit('game',true,0,false,'Multiplayer-Ranked'); perform pg_temp.be('Bob','web1');
  perform pg_temp.eq('both', public.mx_page('Ann')->>'line','Online: Multiplayer-Ranked and Browsing Site'); update public.seats set active = now() - interval '125 minutes' where player = pg_temp.id('Ann'); perform pg_temp.eq('idle line', public.mx_page('Ann')->>'line','Idle For: 2 Hours, 5 Minutes');
  for hid, off_ in select * from (values ('20 seconds','1 Minute'),('59 minutes','59 Minutes'),('61 minutes','1 Hour'),('26 hours','1 Day'),('29 days','29 Days'),('65 days','2 Months'),('364 days','11 Months'),('370 days','1 Year'),('430 days','1 Year & 2 Months'),('800 days','2 Years & 2 Months')) v loop perform pg_temp.age(hid::interval); perform pg_temp.eq(hid, public.mx_line(pg_temp.id('Ann')), 'Last Online: '||off_||' Ago'); end loop;
  update public.seats set active = now() where player = pg_temp.id('Ann'); perform pg_temp.be('Ann','web4'); perform public.mx_sit('site'); perform public.mx_hide(true); update public.hidden set at = now() - interval '3 hours'; perform public.mx_sit('site'); perform pg_temp.be('Bob','web1'); perform pg_temp.eq('hidden line', public.mx_page('Ann')->>'line','Last Online: 3 Hours Ago'); delete from public.hidden;
  perform pg_temp.be('Nobody',''); perform pg_temp.eq('logged out sees none', public.mx_page('Ann')->>'line', null);
  -- idle for a day: one busy place keeps both, then both end, and a save still in hand goes through
  update public.seats set at = now(), active = now() - interval '25 hours' where player = pg_temp.id('Ann'); perform pg_temp.be('Ann','web4'); perform pg_temp.eq('touched', public.mx_sit('site',false,10)->>'state','ok'); update public.seats set active = now() - interval '25 hours' where player = pg_temp.id('Ann');
  perform pg_temp.eq('a day', public.mx_sit('site',false,90000)::text, '{"state" : "out", "why" : "idle"}'); perform pg_temp.be('Ann','app9'); perform pg_temp.eq('the game too', public.mx_sit('game')::text, '{"state" : "out", "why" : "idle"}'); perform pg_temp.eq('its save', (public.ww_save('{"a":9}',(select rev from public.saves where id = pg_temp.id('Ann'))) > 0)::text, 'true');
  -- VIP shows by itself, next to the picked flair, until it runs out
  update public.saves set data = '{"seen":["n:wild"]}' where id = pg_temp.id('Ann'); insert into public.vip(player,until,times,played,wins) values (pg_temp.id('Ann'),now() + interval '1 day',1,0,0); perform pg_temp.eq('vip', public.mx_worn(pg_temp.id('Ann')),'vip');
  perform pg_temp.be('Ann','web4'); perform public.mx_wear('wild'); perform pg_temp.eq('vip and pick', public.mx_worn(pg_temp.id('Ann')),'vip wild'); perform public.mx_wear(''); perform pg_temp.eq('cannot be removed', public.mx_worn(pg_temp.id('Ann')),'vip'); perform public.mx_wear('vip'); perform pg_temp.eq('once', public.mx_worn(pg_temp.id('Ann')),'vip');
  update public.vip set until = now() - interval '1 second'; perform pg_temp.eq('runs out', public.mx_worn(pg_temp.id('Ann')),''); perform public.mx_wear('wild'); perform pg_temp.eq('pick stays', public.mx_worn(pg_temp.id('Ann')),'wild');
end $$;
rollback;
\echo presence OK
