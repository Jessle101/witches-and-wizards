// Tests the start page of the apps in Chrome with a pretend update site. Needs playwright and Chrome. Run apps/build_www.py first.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),crypto=require('crypto');
const W=path.join(__dirname,'../www'),V=require('../version.json'),SITE='https://jessle101.github.io/witches-and-wizards/',HOME='https://appassets.androidplatform.net/index.html';
const own=fs.readFileSync(W+'/game.html','utf8'),hash=s=>crypto.createHash('sha256').update(s).digest('hex');
const next=own.replace('<title>Witches and Wizards</title>','<title>NEXT</title>');
const feed=(version,required,html,app=V.app)=>({version,required,app,sha256:hash(html)});
let fails=0;const ok=(n,c)=>{console.log(c?'ok  ':'FAIL',n);if(!c)fails++};
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/google-chrome'});
 async function player(){const c=await b.newContext({viewport:{width:390,height:844}}),p=await c.newPage(),net={feed:null,html:own};p.errors=[];p.on('pageerror',e=>p.errors.push(e.message));
  await c.route('**/*',r=>{const u=r.request().url();if(u.startsWith('blob:')||u.startsWith('data:'))return r.continue();const h={'access-control-allow-origin':'*'};
   if(u.startsWith(SITE)){if(!net.feed)return r.abort();return u.includes('app.json')?r.fulfill({json:net.feed,headers:h}):net.html?r.fulfill({body:net.html,headers:h,contentType:'text/html'}):r.abort()}
   if(u.startsWith('https://appassets.androidplatform.net/')){const f=path.join(W,new URL(u).pathname);return fs.existsSync(f)?r.fulfill({path:f}):r.fulfill({status:404})}return r.abort()});
  const open=async()=>{await p.goto(HOME);return look()},look=async()=>{await p.waitForFunction(()=>document.querySelector('canvas')||document.querySelector('#go:not([hidden])'),null,{timeout:20000});return p.evaluate(()=>document.querySelector('#go')?document.querySelector('#title').textContent:'game '+document.title)};
  const age=d=>p.evaluate(d=>{const k='witches-and-wizards-app',s=JSON.parse(localStorage[k]);s.at-=d*864e5;localStorage[k]=JSON.stringify(s)},d);
  return {p,c,net,open,look,age}}
 const G='game Witches and Wizards',tests=[
 async()=>{const a=await player();ok('first start offline is blocked',await a.open()==='Go Online to Play');a.net.feed=feed(V.game,V.required,own);await a.p.click('#go');ok('Try Again plays once online',await a.look()===G);
  await a.p.waitForTimeout(1500);if(process.env.SHOT)await a.p.screenshot({path:process.env.SHOT+'/game.png'});ok('no errors in the game: '+a.p.errors,!a.p.errors.length);
  await a.p.evaluate(()=>localStorage.setItem('witches-and-wizards-test','kept'));a.net.feed=null;ok('offline within 3 days plays',await a.open()===G);ok('saves stay',await a.p.evaluate(()=>localStorage['witches-and-wizards-test'])==='kept');
  await a.age(3.1);ok('offline over 3 days is blocked',await a.open()==='Go Online to Play');await a.age(-6);ok('clock set back is blocked',await a.open()==='Go Online to Play')},
 async()=>{const a=await player();a.net.feed=feed(V.game-1,1,'old');ok('never goes back to an older game',await a.open()===G);a.net.feed=feed(V.game+1,1,next);a.net.html=null;ok('failed optional update still plays',await a.open()===G);
  a.net.feed.required=V.game+1;ok('failed required update is blocked',await a.open()==='Update Required');a.net.html=next+' ';ok('damaged download is refused',await a.open()==='Update Required');
  if(process.env.SHOT)await a.p.screenshot({path:process.env.SHOT+'/required.png'});a.net.feed=null;ok('offline and out of date is blocked',await a.open()==='Update Required');
  a.net.feed=feed(V.game+1,V.game+1,next);a.net.html=next;await a.p.click('#go');ok('update installs',await a.look()==='game NEXT');a.net.feed=null;ok('updated game is kept offline',await a.open()==='game NEXT');
  await a.p.evaluate(()=>location.reload());await a.p.waitForTimeout(500);ok('reload (log out) comes back',await a.look()==='game NEXT')},
 async()=>{const a=await player();a.net.feed=feed(V.game,1,next);a.net.html=next;ok('a fix with the same number installs',await a.open()==='game NEXT');a.net.feed.app=V.app+1;ok('too old app is blocked',await a.open()==='New App Needed');a.net.feed=null;ok('and stays blocked offline',await a.open()==='New App Needed')},
 async()=>{const a=await player();a.net.feed=feed(V.game,1,own);await a.open();await a.age(0.1);a.net.feed=feed(V.game+1,V.game+1,next);a.net.html=next;await a.p.evaluate(()=>dispatchEvent(new Event('visibilitychange')));await a.p.waitForFunction(()=>document.title==='NEXT',null,{timeout:15000}).then(()=>ok('coming back later finds a required update',true),()=>ok('coming back later finds a required update',false))}];
 await Promise.all(tests.map(t=>t().catch(e=>ok(e.message,false))));await b.close();process.exit(fails?1:0)})();
