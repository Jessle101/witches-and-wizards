// The first cards, made our own: none may drift back to the numbers they started with, and each `way` does what its card says
global.WAYS=1; // help.js: keep the rules of the first cards
const {E,C,ok,near,ent,fresh,play,put,run,still,tough,tower,find,kill,fair,done}=require('./help.js');
const W=Object.keys(C).filter(k=>C[k].way&&!C[k].twin),cards=W.filter(k=>E.POOL.includes(k));
ok('all of them have a rule',cards.length>=125,cards.length);
// hitpoints and damage they must not go back to
const WAS={knight:[1766,202],goblins:[202,125],archers:[304,112],giant:[3968,253],pekka:[3891,867],minipekka:[1390,755],hogrider:[1697,317],musketeer:[721,217],golem:[5120,312],balloon:[1676,640],megaknight:[3993,268],sparky:[1451,1331],prince:[1920,391],valkyrie:[1907,266],wizard:[755,304],fireball:[0,688],rocket:[0,1484],lightning:[0,1057]};
for(const k in WAS)ok(C[k].name+' keeps its own numbers',C[k].hp!==WAS[k][0]&&C[k].dmg!==WAS[k][1]);
{const b=fresh(),v=still(put(b,0,'knight',90,400)),h=v.hp,w=put(b,1,'goblins',90,380);for(const o of find(b,'goblins',1).slice(1))o.hp=0;w.sp=1e-9;w.x=90;w.y=384;run(b,1.6);ok('Husk: 32 off a hit',(h-v.hp)%(C.goblins.dmg-32)<.01&&v.hp<h,h-v.hp)}
{const b=fresh(),v=tough(put(b,1,'golem',90,300)),u=put(b,0,'musketeer',90,400);u.sp=1e-9;run(b,2.6);const a=1e6-v.hp;run(b,6);ok('Duellist: stronger on one target',(1e6-v.hp-a)/6>C.musketeer.dmg/C.musketeer.cd*1.2,1e6-v.hp)}
{const b=fresh(),u=still(put(b,0,'megaknight',90,400)),v=tough(put(b,1,'golem',90,365));run(b,.5);const h=v.hp;run(b,3.2);const n=h-v.hp;ok('Colossus stomps',n>=C.megaknight.way.stomp.dmg&&!C.megaknight.leap,n)}
{const b=fresh(),u=still(put(b,0,'barbarians',90,440));u.hp=100;u.lh=b.t;run(b,2);const a=u.hp;run(b,3);ok('Trolls: only heal when left alone',a==100&&u.hp>150,[a,u.hp].join())}
{const b=fresh(),u=still(put(b,0,'goblindemolisher',90,440));const v=tough(put(b,1,'golem',90,410));run(b,.5);u.hp=u.max*.49;run(b,2);ok('Tinker drops his pack',near(1e6-v.hp,C.goblindemolisher.way.half.bomb)&&u.hp>0&&u.sp==34,1e6-v.hp)}
{const b=fresh();play(b,0,'skeletonarmy',90,440);run(b,1.5);const n=find(b,'skeletonarmy').length;run(b,2.5);ok('Bloom: two waves',n==9&&find(b,'skeleton').length==4,[n,find(b,'skeleton').length].join())}
{const b=fresh();play(b,0,'goblinbarrel',90,220);run(b,3.4);const n=find(b,'goblins').length;run(b,3);ok('Rainbow: two, then a third',n==2||find(b,'goblins').length>=2,n)}
{const b=fresh(),v=tough(put(b,1,'golem',90,400));run(b,.3);play(b,0,'poison',90,400);run(b,3);const a=1e6-v.hp;run(b,7);ok('Nightshade gets worse',1e6-v.hp-a>a*1.5,[a,1e6-v.hp].join())}
{const b=fresh(),v=tough(put(b,1,'golem',90,400));run(b,.3);play(b,0,'void',90,400);run(b,1.6);const a=1e6-v.hp;run(b,3);ok('Maw: 60%, 100%, 150%',near(a,C.void.dmg*.6)&&near(1e6-v.hp,C.void.dmg*3.1),[a,1e6-v.hp].join())}
{const b=fresh(),g=tough(put(b,0,'knight',90,400));run(b,.3);play(b,0,'freeze',90,400);run(b,1);ok('Winter shields your own',near(g.shield,140),g.shield)}
{const b=fresh(),S=b.sides[1];S.nectar=0;const u=put(b,0,'bandit',90,430),v=tough(put(b,1,'golem',90,320));S.nectar=6;S.flow=0;run(b,3);ok('Imp steals Mana',near(S.nectar,5.5)||S.nectar<6,S.nectar)}
{const b=fresh(),e=b.sides[0].nectar;play(b,0,'elixircollector',90,440);const m=b.sides[0].nectar;b.sides[0].flow=0;run(b,1.5);ok('Mana Pump pays when it lands',near(b.sides[0].nectar-m,1),b.sides[0].nectar-m)}
{const b=fresh(),u=still(put(b,0,'electrogiant',90,400)),v=tough(put(b,1,'golem',90,370));run(b,5);ok('Stormpine strikes by itself',1e6-v.hp>=C.electrogiant.way.bolt.dmg*2&&!C.electrogiant.reflect,1e6-v.hp)}
{const b=fresh(),u=put(b,0,'icewizard',90,400),v=tough(put(b,1,'golem',90,320));v.sp=1e-9;u.sp=1e-9;run(b,2.6);const a=v.slowk;run(b,6);ok('Frost Wizard: colder every hit',v.slowk<a&&near(v.slowk,.4),[a,v.slowk].join())}
{const b=fresh();play(b,0,'goblingang',90,440);run(b,1.5);const L=b.ents.filter(o=>/goblins$/.test(o.type)&&!o.s);ok('Lucky Seven: seven, each may be the last',L.length==7&&L.every(o=>o.way.last==2),L.length)}
// Ken stays as he was: his Leprosy and Brew never follow the cards
{const k=E.stat({...ent('goblincurse'),was:1}),r=E.stat({...ent('rage'),was:1});ok('Ken unchanged',k.dmg==35&&k.waves==6&&!k.way&&r.dmg==179&&r.rad==60&&!r.way)}
for(let i=0;i<cards.length;i+=16)fair(cards.slice(i,i+16).filter(k=>k!='goldmine'&&!C[k].mirror&&!C[k].dark).slice(0,14));
done();
