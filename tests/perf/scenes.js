// The scenes, run inside test.html (needs window.__t)
window.__s=(()=>{const wait=ms=>new Promise(r=>setTimeout(r,ms));
const run=(at=1,pr=0,cls='squire')=>{const r=__t.run=E.newRun(cls);E.pickDeck(r,0);r.queue=[];r.at=at;r.prestige=pr;r.stage='map';r.coins=200;return r};
const fight=(at,pr)=>{run(at,pr);__t.go();__t.fight()};
const put=(s,id,x,y,hp=1,evo)=>{const B=__t.B,k=E.stat({...E.entry(id),...(evo?{evo:1}:{})}),L=(s?E.layoutFoe:E.layout)(k,x,y);for(const u of L){u.wait=u.deploy=.4;u.hp=u.max=Math.round(u.max*hp)}B.ents.push(...L)};
const still=()=>{const B=__t.B;B.sides.forEach(S=>{S.ai=false;S.smart=false;S.nectar=0});B.ents=B.ents.filter(e=>e.kind=='tower');for(const e of B.ents)e.hp=e.max=1e7;B.limit=1e5};
const LIST='knight archers giant musketeer minipekka valkyrie wizard babydragon skeletonarmy prince hogrider witch bomber icewizard barbarians megaknight electrowizard princess bowler golem minions royalrecruits lumberjack furnace hunter phoenix pekka magicarcher ramrider nightwitch'.split(' ').filter(k=>E.C[k]&&SP[k]);
// n plays on each side, met in the middle, tough enough to last
const horde=(n,hp=6)=>{still();for(let i=0;i<n;i++)for(const s of [0,1]){const k=LIST[(i*2+s)%LIST.length];put(s,k,[90,270][i%2]+((i*37)%70-35),s?250-(i%5)*34:390+(i%5)*34,hp,i%4==0)}};
// both sides played by the computer, as in a real fight
const auto=(at=7,pr=2)=>{fight(at,pr);const S=__t.B.sides[0];S.ai=true;S.every=1.2;S.think=1;S.flow=2;__t.B.sides[1].flow=2;for(const e of __t.B.ents)if(e.kind=='tower')e.hp=e.max=1e7};
const boss=()=>{const r=run(9,2);let a=9;while(a<60&&!E.isBoss(a,r))a++;auto(a,2)};
const chest=k=>{fight(3,0);const r=__t.run,B=__t.B;B.over={win:true};E.winRound(r,B);r.queue=[];r.stage='chest';r.chest.kind=k;r.chest.seen=1;r.chest.from=null;document.getElementById('scr').hidden=false;__t.STAGE.quit?.();__t.go()};
const all=()=>{__t.seen=new Set(__t.every())};
const shopped=()=>{const r=run(4,1);r.stage='shop';r.own.push(...E.POOL.filter(k=>!r.own.some(e=>e.id==k)).slice(0,14).map(E.entry));E.stock(r);__t.go()};
return{boss,chest,all,shopped,wait,run,fight,put,still,horde,auto,LIST}})();
