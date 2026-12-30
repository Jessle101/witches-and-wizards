// A stand-in for Supabase on a real Postgres with every server file: sign-in, rpc and realtime. node fake.js is not run by itself.
const http=require('http'),{spawn}=require('child_process'),fs=require('fs'),path=require('path'),crypto=require('crypto');
const PG=['-h','/tmp','-p','5544','-U','postgres','-d',process.env.DB||'ww','-qtAX','-v','ON_ERROR_STOP=1'];
const lit=v=>v==null?'null':typeof v=='boolean'?String(v):typeof v=='number'?String(v):Array.isArray(v)?'array['+v.map(lit).join(',')+']::text[]':typeof v=='object'?"'"+JSON.stringify(v).replace(/'/g,"''")+"'::jsonb":"'"+String(v).replace(/'/g,"''")+"'";
const sql=(q)=>new Promise((f,r)=>{const p=spawn('psql',PG);let o='',e='';p.stdout.on('data',d=>o+=d);p.stderr.on('data',d=>e+=d);p.on('close',c=>c?r(new Error(e)):f(o.trim()));p.stdin.end(q)});
const F={mailDown:false,confirm:false,log:[],sql,tok:{},sid:{}};
const b64=o=>Buffer.from(JSON.stringify(o)).toString('base64url');
F.session=async(id,email,meta={},sid='')=>{if(!sid){sid=crypto.randomUUID();await sql(`insert into auth.sessions(id,user_id) values('${sid}','${id}')`)}const t='h.'+b64({sub:id,session_id:sid,n:Math.random()})+'.s';F.tok[t]=id;F.sid[t]=sid;return{access_token:t,refresh_token:`r${sid} ${id} ${email}`,expires_in:3600,user:{id,email,user_metadata:meta}}};
// Google, Discord and GitHub: F.who is who logs in there, F.on which are switched on
F.on={google:true,discord:true,github:true};F.who={email:'x@x.xx',sub:'1',ok:true};const codes=new Map;
F.other=async u=>{const p=u.searchParams.get('provider'),{email,sub,ok}=F.who,back=u.searchParams.get('redirect_to');
 try{let id=await sql(`select user_id from auth.identities where provider='${p}' and provider_id='${sub}'`),d=lit(JSON.stringify({email,email_verified:ok}));
  if(!id){id=await sql(`select id from auth.users where email='${email}'`);const n=!id;id||=crypto.randomUUID();await sql(`begin;${n?`insert into auth.users(id,email,raw_user_meta_data,raw_app_meta_data,email_confirmed_at) values('${id}','${email}','{"full_name":"X"}','{"provider":"${p}"}',now());`:''}insert into auth.identities(user_id,provider,provider_id,identity_data) values('${id}','${p}','${sub}',${d});commit;`)}
  const code=crypto.randomUUID();codes.set(code,{id,email,c:u.searchParams.get('code_challenge')});return back+'?code='+code}catch(e){F.last=e.message;return back+'?error=server_error&error_description=x'}};
F.api=async(u,b,tok)=>{if(u.pathname.endsWith('/settings'))return[200,{external:{email:true,...F.on}}];
 if(u.search.includes('grant_type=pkce')){const k=codes.get(b.auth_code);codes.delete(b.auth_code);return k&&crypto.createHash('sha256').update(b.code_verifier).digest('base64url')==k.c?[200,await F.session(k.id,k.email)]:[400,{error_code:'bad_code_verifier'}]}
 const p=u.pathname,uid=F.tok[tok]||'';F.log.push([p.split('/').pop(),b]);
 if(p.includes('/rpc/')){const f=p.split('/').pop();try{const o=await sql(`begin;select set_config('request.uid','${uid}',true),set_config('request.sid','${F.sid[tok]||''}',true),set_config('request.headers','{"x-client-info":"ww/999999"}',true) \\g /dev/null\nset local role ${uid?'authenticated':'anon'};select to_json(public.${f}(${Object.entries(b).map(([k,v])=>k+'=>'+lit(v)).join(',')}));commit;`);return[200,o?JSON.parse(o):null]}catch(e){return/logged in elsewhere/.test(e.message)?[409,{code:'PT409',message:'logged in elsewhere'}]:[/does not exist/.test(e.message)?404:400,{code:'P0001',message:e.message}]}}
 if(p.endsWith('/signup')){if(F.mailDown)return[500,{code:500,error_code:'unexpected_failure',msg:'Error sending confirmation email'}];const id=crypto.randomUUID();try{await sql(`insert into auth.users(id,email,pw,raw_user_meta_data,email_confirmed_at) values('${id}',${lit(b.email)},${lit(b.password)},${lit(b.data)},now())`)}catch(e){return/users_email/.test(e.message)?[422,{error_code:'user_already_exists'}]:[500,{error_code:'unexpected_failure',msg:'Database error saving new user'}]}return[200,await F.session(id,b.email,b.data)]}
 if(p.endsWith('/recover'))return F.mailDown?[500,{error_code:'unexpected_failure',msg:'Error sending recovery email'}]:[200,{}];
 if(u.search.includes('grant_type=password')){const o=await sql(`select id from auth.users where email=${lit(b.email)} and pw=${lit(b.password)}`);return o?[200,await F.session(o,b.email)]:[400,{error_code:'invalid_credentials'}]}
 if(u.search.includes('grant_type=refresh')){const [sid,id,em]=b.refresh_token.slice(1).split(' '),o=await sql(`select 1 from auth.sessions where id='${sid}'`);return o?[200,await F.session(id,em,{},sid)]:[400,{error_code:'refresh_token_not_found'}]}
 if(p.endsWith('/logout')&&F.sid[tok]){await sql(u.search.includes('others')?`delete from auth.sessions where user_id='${uid}' and id<>'${F.sid[tok]}'`:`delete from auth.sessions where id='${F.sid[tok]}'`);return[200,{}]}
 if(p.endsWith('/user'))return[200,{email:'me@x.xx'}];return[200,{}]};
F.make=async(name,age,{team,play=1000,ach=0,medals=0}={})=>{const id=crypto.randomUUID(),d=age==null?'null':`to_char(current_date-interval '${age} years','YYYY-MM-DD')`,em=(name.replace(/ /g,'')+(team?'@mystix.games':'@x.xx')).toLowerCase();
 await sql(`insert into auth.users(id,email,pw,raw_user_meta_data,email_confirmed_at) values('${id}','${em}','Passw0rd!',jsonb_strip_nulls(jsonb_build_object('username',${lit(name)},'dob',${d})),now());insert into public.saves(id,data) values('${id}','{"stats":{"n":{"open":${play}}}}');${medals?`insert into public.medals(player,n) values('${id}',${medals});`:''}${ach?`insert into public.ach_count(player,n) values('${id}',${ach}) on conflict(player) do update set n=excluded.n;`:''}`);
 const s=await F.session(id,em);return{id,name,at:s.access_token,rt:s.refresh_token,exp:9e9,email:em}};
F.clean=()=>sql("delete from auth.users;delete from public.chat;delete from public.chat_words;insert into public.chat_words values('badword')");
// realtime, the parts the game uses. tops is shared by every page
const tops=new Map;let seq=0;
F.realtime=ws=>{const mine=new Set,out=(w,topic,event,payload,ref=null)=>{try{w.send(JSON.stringify({topic,event,payload,ref}))}catch{}},leave=t=>{const T=tops.get(t),z=T?.get(ws);T?.delete(ws);mine.delete(t);if(z?.meta)for(const w of T.keys())out(w,t,'presence_diff',{joins:{},leaves:{[z.key]:{metas:[z.meta]}}})};
 ws.onMessage(m=>{m=JSON.parse(m);const{topic:t,event:e,payload:p,ref:r}=m;
  if(e=='phx_join'){if(!tops.has(t))tops.set(t,new Map);const T=tops.get(t);T.set(ws,{key:p.config.presence.key});mine.add(t);out(ws,t,'phx_reply',{status:'ok',response:{}},r);out(ws,t,'presence_state',Object.fromEntries([...T.values()].filter(z=>z.meta).map(z=>[z.key,{metas:[z.meta]}])))}
  else if(e=='presence'){const T=tops.get(t),z=T?.get(ws);if(!z)return;const old=z.meta;z.meta={...p.payload,phx_ref:String(++seq)};for(const w of T.keys())out(w,t,'presence_diff',{joins:{[z.key]:{metas:[z.meta]}},leaves:old?{[z.key]:{metas:[old]}}:{}})}
  else if(e=='broadcast'){for(const w of tops.get(t)?.keys()||[])if(w!=ws)out(w,t,'broadcast',p)}
  else if(e=='phx_leave')leave(t);else if(t=='phoenix')out(ws,t,'phx_reply',{status:'ok',response:{}},r)});
 ws.onClose(()=>[...mine].forEach(leave))};
F.route=async(ctx,files)=>{const C={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'},fonts='/home/claude/witches-and-wizards/fonts';
 await ctx.route('**/*',async r=>{const u=new URL(r.request().url()),q=r.request();
  if(u.hostname.endsWith('supabase.co')){if(q.method()=='OPTIONS')return r.fulfill({status:204,headers:C});if(u.pathname.endsWith('/authorize'))return r.fulfill({contentType:'text/html',body:`<script>location.replace(${JSON.stringify(await F.other(u))})</script>`});const[s,d]=await F.api(u,JSON.parse(q.postData()||'{}'),(q.headers().authorization||'').slice(7));return r.fulfill({status:s,headers:C,contentType:'application/json',body:JSON.stringify(d)}).catch(()=>{})}
  if(u.hostname=='fonts.googleapis.com')return r.fulfill({contentType:'text/css',body:[['Alegreya Sans',500,'alegreya-sans-latin-500'],['Alegreya Sans',700,'alegreya-sans-latin-700'],['Alegreya Sans',800,'alegreya-sans-latin-800'],['Alegreya Sans',900,'alegreya-sans-latin-900'],['Grenze Gotisch',700,'grenze-gotisch-latin-700']].map(([n,w,f])=>`@font-face{font-family:'${n}';font-weight:${w};src:url(https://fonts.gstatic.com/${f}-normal.woff2)}`).join('')});
  if(u.hostname=='fonts.gstatic.com')return r.fulfill({path:fonts+u.pathname,headers:C,contentType:'font/woff2'});
  if(u.hostname=='challenges.cloudflare.com')return r.fulfill({contentType:'text/javascript',body:"window.turnstile={render:(b,o)=>setTimeout(()=>o.callback('tok-'+o.sitekey),200)};ready()"});
  if(u.hostname=='mystix.games'&&!files(u).startsWith('/home/claude/mystix-site'))return r.fulfill({path:'/home/claude/mystix-site'+u.pathname});
  if(u.pathname.endsWith('app.json'))return r.fulfill({body:'{"required":1}',headers:C});
  const f=files(u);return f&&fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404,body:''})});
 await ctx.routeWebSocket(/realtime/,ws=>F.realtime(ws))};
F.launch=async()=>{const m=await import('/home/claude/tools/node_modules/@sparticuz/chromium/build/index.js');return require('/opt/node22/lib/node_modules/playwright').chromium.launch({executablePath:await m.default.executablePath(),args:['--no-sandbox','--disable-gpu','--disable-background-timer-throttling','--disable-renderer-backgrounding']})};
module.exports=F;
