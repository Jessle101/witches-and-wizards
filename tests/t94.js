// v1.30: a run inside a multiplayer match
const fs=require('fs'),s=fs.readFileSync(__dirname+'/../index.html','utf8').split('<script id="engine">')[1].split('</script>')[0],E=new Function('performance',s+';return E')(performance);
let bad=0,n=0;const ok=(t,c,x='')=>{n++;if(!c){bad++;console.log('FAIL',t,JSON.stringify(x))}},near=(a,b,d=.002)=>Math.abs(a-b)<d;
const mk=(c,m='apprentice')=>{const r=E.newRun(c,m);if(r.draft)E.pickDeck(r,0);r.queue=[];r.stage='map';E.sync(r);return r};
for(const c in E.CLASSES)for(const m of ['novice','extreme']){const A=mk(c,m),B=mk('merchant',m);A.at=B.at=2;A.hp={l:.4,r:0,k:.7};
 const ka=E.fair(JSON.parse(JSON.stringify(E.duelKit(A)))),kb=E.fair(JSON.parse(JSON.stringify(E.duelKit(B))));ok(c+' kit',!!ka&&ka.deck.length==A.deck.length&&ka.hp.l==.4,ka);if(!ka)continue;
 ok(c+' kit is stable',JSON.stringify(E.fair(JSON.parse(JSON.stringify(ka))))==JSON.stringify(ka));
 const go=()=>{const b=E.duel(77,ka,kb,120);for(let i=0;i<120*30+60&&!b.over;i++){if(i%20==0)for(const z of [0,1])E.duelPlay(b,z,(i/20+z)%4,60+(i*7)%240,z?200:440);E.duelStep(b)}return b},b=go();
 ok(c+' same battle twice',E.tellOf(b)==E.tellOf(go()));ok(c+' ends',!!b.over,b.t);
 const T=b.ents.filter(e=>e.kind=='tower'&&e.s==1&&e.hp>0),kt=T.find(e=>e.at=='k');
 for(const how of ['win','loss','draw','bye']){const r=JSON.parse(JSON.stringify(A));E.raceOn(r,how,how=='bye'?undefined:b,0,'Ann');ok(c+how+' goes on',r.at==3&&r.stage=='chest'&&!r.chest.sig,[r.at,r.stage]);ok(c+how+' chest',how=='win'?r.chest.kind!='satchel':r.chest.kind=='satchel',r.chest.kind);
  if(how=='loss'&&kt){const v=r.hp.k*E.KEEP*E.castle(r).hp;ok(c+' gets the winner\'s castle health',near(Math.min(Math.max(kt.hp,.01*E.KEEP*E.castle(r).hp),E.KEEP*E.castle(r).hp),v,1),[kt.hp,v])}E.openChest(r);E.emptyChest(r)}}
{const r=mk('squire');for(const k of ['knight','giant','bats','zap','wizard','witch'].filter(k=>!r.own.some(e=>e.id==k)))r.own.push(E.entry(k));r.coins=30;const a=r.own.length,z=E.toppled(r,1);ok('first fall exiles 2',r.own.length==a-2&&z.lost.length==2&&r.coins==0&&r.gone.length==2,[a,r.own.length]);ok('towers',r.hp.l==.1&&r.hp.k==.2);E.toppled(r,2);ok('second exiles 4',r.own.length==a-6,r.own.length);E.toppled(r,50);ok('4 cards stay',r.own.length==4,r.own.length);ok('deck is real',r.deck.every(k=>r.own.some(e=>e.id==k)))}
{const r=mk('merchant');r.at=8;E.raceOn(r,'win',E.duel(5,E.fair(E.duelKit(r)),E.fair(E.duelKit(r)),60),0,'Ann');ok('round 9 leads to the next prestige',r.prestige==1&&r.at==0)}
console.log(n+' tests, '+bad+' failed');process.exit(bad?1:0);
