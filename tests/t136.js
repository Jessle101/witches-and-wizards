// Boosts that scale: the four tiers, the order of the sums, what grows, what multiplies, what repeats, and when each may turn up
global.WAYS=1;const H=require('./help.js'),{E,C,ok,near,ent,put,play,run}=H;
const D=['knight','goblins','giant','minions','archers','musketeer','valkyrie','cannon'];
const mk=(arts=[],o={})=>{const r=E.newRun('merchant');E.pickDeck(r,0);r.queue=[];r.own=D.map(E.entry);r.deck=[...D];r.coins=0;for(const a of arts)typeof a=='string'?E.gainArt(r,a):r.arts.push(a);Object.assign(r,o);E.sync(r);E.tidy(r);r.queue=[];return r};
const gear=(...a)=>{const r=mk(a.filter(k=>!E.RELICT[k]));r.relics=a.filter(k=>E.RELICT[k]);return E.gearOf(r)},fight=(r)=>{const b=E.start(r,false,false);b.sides[0].ai=b.sides[1].ai=false;for(const S of b.sides)S.nectar=0;for(const e of b.ents)if(e.kind=='tower')e.dmg=0;return b};
const mine=(b,id,x=70,y=400,o={})=>{const n=b.ents.length,u=play(b,0,id,x,y,o);run(b,1.3);return b.ents.find(e=>e.s==0&&e.type==(C[id].squad?C[id].squad[0][0]:id)&&e.kind!='tower')||u};
const win=(r,x={})=>{E.winRound(r,{t:60,ents:['l','r','k'].map(at=>({s:0,at,kind:'tower',hp:80,max:100})),had:[3,3],over:{how:''},sides:[{used:{},kills:0,...x},{}],...x.b});E.openChest(r);if(r.chest)r.chest.sig=null;E.emptyChest(r);r.queue=[]};
// ---- every boost has a tier, a text without gaps, and a different name
for(const k of Object.keys(E.GEMS))ok('tier of '+k,E.TIER[k]&&!/undefined|NaN|\$\{/.test(E.GEMS[k].join()));
for(const k of E.RUNE20)ok('tier of rune '+k,E.TIER['n:'+k]);for(const k of E.RELICS)ok('tier of relic '+k,E.TIER['t:'+k]);for(const k in E.STATS)ok('tier of '+k,E.TIER['s:'+k]);
{const N=Object.keys(E.GEMS).filter(k=>!E.RETIRED.has(k)).map(k=>E.GEMS[k][1]).concat(E.RELICS.map(k=>E.RELICT[k][0]));ok('no name twice',new Set(N).size==N.length,N.filter((n,i)=>N.indexOf(n)!=i))}
// ---- the order of the sums: (base + flat) x percent x times
{const r=mk([{k:'whetstone',n:30},{k:'kingslayer',n:2}]);r.own.find(e=>e.id=='knight').buff=50;const b=fight(r),e=E.outfit(r).find(e=>e.id=='knight'),u=mine(b,'knight',70,400,e),c=C.knight;
 ok('flat, percent, times',near(u.dmg,(c.dmg+12+10)*1.5*E.MULT.slayer**3,.001),[u.dmg,(c.dmg+22)*1.5*E.MULT.slayer**3]);ok('health takes percent and times, and no damage',near(u.max,c.hp*1.5*E.MULT.slayer**3,.001),[u.max,c.hp])}
{const b=H.fresh({on:1,upperhand:1,purse:2,engine:1.2}),a=mine(b,'knight'),t=put(b,1,'giant',200,200),h=t.hp;const q=E.TIMES.upperhand(b,a,t,1)*E.TIMES.purse(b,a,t,2)*E.TIMES.engine(b,a,t,1.2);ok('three multipliers make a product',near(q,1.5*2*1.2));
 const g=put(b,1,'giant',a.x,a.y-30);g.dmg=0;g.sp=0;const was=g.hp;let d=0;run(b,4,()=>{if(!d&&g.hp<was)d=was-g.hp});ok('and a real hit shows it',near(d,C.knight.dmg*3.6,.01),[d,C.knight.dmg*3.6])}
{const b=H.fresh({on:1,upperhand:1}),a=mine(b,'knight'),g=put(b,1,'giant',a.x,a.y-30);g.dmg=0;g.sp=0;g.hp=g.max*.45;const was=g.hp;let d=0;run(b,4,()=>{if(!d&&g.hp<was)d=was-g.hp});ok('Upper Hand stops at half',near(d,C.knight.dmg,.01),d)}
{const b=H.fresh({on:1,upperhand:1}),g=put(b,0,'giant',200,400),a=put(b,1,'knight',200,380);g.dmg=0;g.sp=0;const was=g.hp;let d=0;run(b,4,()=>{if(!d&&g.hp<was)d=was-g.hp});ok('the enemy has none of it',near(d,C.knight.dmg,.01),d)}
// ---- Motley Crew counts families, not cards
{const b=H.fresh({on:1,motley:1});mine(b,'knight',90,430);mine(b,'valkyrie',290,430);run(b,.1);const one=b.clans_;mine(b,'goblins',210,430);mine(b,'giant',150,430);run(b,.1);ok('Motley Crew',one==1&&b.clans_==3,[one,b.clans_]);ok('X1.15 each',near(E.TIMES.motley(b),1.15**3))}
// ---- Extra Helping
{const r=mk(['helping']),L=E.outfit(r),n=id=>E.stat(L.find(e=>e.id==id)).n;ok('3 or more',n('goblins')==Math.floor(C.goblins.n*1.5)&&n('archers')==Math.floor(C.archers.n*1.5)&&n('minions')==C.minions.n&&n('knight')==1,[n('goblins'),n('minions'),n('archers')]);
 for(const id of E.POOL)if(C[id].k=='unit'){const c=E.stat({...ent(id),more:1}),t=c=>c.squad?c.squad.reduce((a,q)=>a+q[1],0):c.n;if(t(C[id])>2)ok('helping '+id,t(c)==Math.floor(t(C[id])*1.5)&&E.layoutFoe({...c,deploy:1},180,200).every(u=>u.x>0&&u.x<360&&u.y>0&&u.y<640),[t(C[id]),t(c)])}}
// ---- what grows
{const r=mk(['whetstone','quiver','widehat','trowel','breath','oak','kingslayer','rhythm'].map(k=>({k,n:0})));r.own[0].beat=5;const G=E.gearOf(r);ok('at the start',G.near==12&&G.far==0&&G.wall==0&&G.oak==1&&E.breathOf(r)==2&&near(E.slayerX(r),E.MULT.slayer)&&!G.rhythm,G.near);
 win(r,{feats:{near:7,far:9,cast:21},slain:{knight:7,goblins:3,nobody:4},b:{ents:[...['l','r','k'].map(at=>({s:0,at,kind:'tower',hp:80,max:100})),{s:0,kind:'bld',hp:5,max:9},{s:0,kind:'bld',hp:5,max:9},{s:1,kind:'bld',hp:5,max:9}]}});const g=E.gearOf(r);
 ok('after a win',g.near==12+2&&g.far==2&&g.wall==60&&near(g.rhythm,.04),[g.near,g.far,g.wall,g.rhythm]);ok('no boss yet',g.oak==1&&E.breathOf(r)==2);ok('each card keeps its own count',r.own.find(e=>e.id=='knight').beat==12&&r.own.find(e=>e.id=='goblins').beat==3);
 ok('spells gain +2',E.outfit({...r,own:[...r.own.slice(1),E.entry('arrows')],deck:[...r.deck.slice(1),'arrows']}).find(e=>e.id=='arrows').gains?.some(x=>x[0]=='widehat'&&x[1]==10));
 r.at=2;r.foes[2].boss=r.foes[2].boss||'hydra';win(r);r.at=5;win(r);const z=E.gearOf(r);ok('two bosses',z.oak==2&&E.breathOf(r)==4&&near(E.slayerX(r),E.MULT.slayer**3),[z.oak,E.breathOf(r),E.slayerX(r)]);for(let i=0;i<3;i++){r.at=5;win(r)}ok('Deep Breath stops at 5',E.breathOf(r)==5)}
{const r=mk([{k:'rhythm',n:3}]);win(r,{b:{had:[3,3],ents:[{s:0,at:'k',kind:'tower',hp:1,max:9}]}});ok('no growth after a lost tower',r.arts[0].n==3);r.arts[0].n=99;ok('Battle Rhythm stops at 100%',E.gearOf(r).rhythm==1)}
{const r=mk(['notch']);r.own[0].beat=13;const e=E.outfit(r)[0];ok('Notches',e.buff==10&&e.gains.some(g=>g[0]=='notch'&&g[1]==10)&&!r.own[0].buff)}
{const r=mk(['bones'],{stats:{kills:1000}});ok('Bone Collector has no end',E.outfit(r)[0].buff==100,E.outfit(r)[0].buff)}
// ---- who beat whom, and the look-ahead counts nothing
{const b=H.fresh({on:1}),a=mine(b,'knight'),m=mine(b,'archers',290,400);for(const [u,x]of[[a,a.x],[m,290]])for(let i=0;i<3;i++){const t=put(b,1,'goblins',x+i*8,u.y-50);t.hp=1;t.dmg=0}run(b,6);const S=b.sides[0];ok('feats',S.feats.near>0&&S.feats.far>0,JSON.stringify(S.feats));ok('slain by card',S.slain.knight>0&&S.slain.archers>0&&S.slain.knight+S.slain.archers==S.kills,JSON.stringify([S.slain,S.kills]))}
// ---- converters
{const b=H.fresh({on:1,iron:1}),a=mine(b,'giant',70,400,{buff:100});const x=E.TIMES.iron(b,a,a,1);ok('Iron Heart adds 10% of the bonus health',near(a.dmg*x-a.dmg,(a.max-C.giant.hp)*.1,.001),x);ok('and walks slower',near(a.sp,C.giant.sp*.9));a.shield=500;ok('shields too',near(a.dmg*E.TIMES.iron(b,a,a,1)-a.dmg,(a.max-C.giant.hp+500)*.1,.001))}
{const r=mk([],{relics:['engine']});ok('Mana Engine',near(E.engineX(r),1.2)&&E.manaUp(r)==10&&near(E.castle(r).hp,.85),[E.engineX(r),E.manaUp(r)]);r.eff=15;ok('more Mana, more damage',near(E.engineX(r),1.5))}
{const r=mk(['purse'],{coins:60});ok('Fat Purse',near(E.purseX(r),1.3));r.coins=9999;ok('up to X3',near(E.purseX(r),3));r.coins=-50;ok('debts do nothing',E.purseX(r)==0)}
// ---- repeats
{const b=H.fresh({on:1,firstact:1});b.ents=b.ents.filter(e=>e.kind=='tower');play(b,0,'knight',90,430);run(b,3);ok('Opening Act',b.ents.filter(e=>e.type=='knight').length==2);play(b,0,'valkyrie',290,430);run(b,3);ok('only the first',b.ents.filter(e=>e.type=='valkyrie').length==1)}
{const hits=g=>{const b=H.fresh(g),a=mine(b,'knight'),t=put(b,1,'giant',a.x,a.y-30);t.dmg=0;t.sp=0;t.max=t.hp=1e6;let n=0,w=t.hp;run(b,13,()=>{n+=Math.round((w-t.hp)/C.knight.dmg);w=t.hp});return n};const a=hits({}),z=hits({on:1,doubletap:1});ok('Double Tap: 4 for 3',z==a+Math.floor(a/3),[a,z])}
{const left=(g,id)=>{const b=H.fresh(g),u=mine(b,id,180,500);const n=new Set(b.ents.map(e=>e.id));E.hurt(b,u,u.max*3);run(b,.1);return b.ents.filter(e=>!n.has(e.id)&&e.s==0).length};for(const id of ['tombstone','golem','lavahound','skeletonbarrel'])if(E.POOL.includes(id)){const a=left({},id),z=left({on:1,lastwords:1},id);ok('Last Words '+id,a>0&&z==2*a,[a,z])}}
// ---- every card dies twice over, with everything on, and nothing breaks
{const G={on:1,near:30,far:30,wall:90,upperhand:1,motley:1,purse:2,engine:1.5,iron:1,firstact:1,lastwords:1,doubletap:1,rhythm:.5,compost:1};for(const id of E.POOL){if(C[id].mirror||C[id].morph)continue;try{const b=H.fresh({...G});put(b,1,'giant',180,300);put(b,1,'goblins',150,300);play(b,0,id,180,C[id].k=='spell'&&!C[id].own&&!['thelog','barbarianbarrel'].includes(id)?300:420,{evo:1,x:1.3,more:1,burst:1});run(b,5,()=>{for(const e of b.ents)if(![e.x,e.y,e.hp,e.max].every(Number.isFinite))throw Error('NaN '+e.type)});for(const e of b.ents)if(e.s==0&&e.kind!='tower')E.hurt(b,e,e.max*3);run(b,6,()=>{for(const e of b.ents)if(![e.x,e.y,e.hp,e.max].every(Number.isFinite))throw Error('NaN '+e.type)});ok(id,b.ents.length<160,b.ents.length)}catch(e){ok(id,false,e.stack.slice(0,300))}}}
// ---- when each may turn up
{const r=mk();r.own=E.POOL.slice(0,60).map(E.entry);r.lords=['hydra'];const roll=(at,p=0,n=6000)=>{r.at=at;r.prestige=p;const c=[0,0,0,0,0],T=p?E.HEAT.boss:E.HEAT.usual,q={};for(let i=0;i<n;i++){const k=E.rollGem(r,T);if(E.CLAN[k])continue;c[E.TIER[k][0]]++;q[E.GEMS[k][0]]=(q[E.GEMS[k][0]]||0)+1}const s=c.reduce((a,b)=>a+b);return c.map(x=>x/s)};
 const a=roll(0),b=roll(4),c=roll(7),d=roll(3,2);console.log('tiers 1 to 4, in %, rounds 1-3, 4-6, 7-9, Endless:',[a,b,c,d].map(x=>x.slice(1).map(v=>Math.round(v*100)).join(' ')).join(' | '));
 ok('no tier 4 before round 7',a[4]==0&&b[4]==0&&c[4]>.05&&d[4]>.05);ok('tier 1 first',a[1]>.7&&b[1]<.5&&c[1]<b[1]+.05);ok('tiers 2 and 3 take over',b[2]+b[3]>a[2]+a[3]&&c[3]>a[3]);
 for(const at of [0,2,5])for(let i=0;i<400;i++){r.at=at;r.prestige=0;for(const k of E.relicOffer(r))ok('no converter yet',k!='ironheart'&&k!='engine');const q=E.rollPick(r,'runeE');ok('no Doubled yet',!q.opts.includes('ru_doubled'))}
 r.at=6;let n=0;for(let i=0;i<400;i++)n+=E.relicOffer(r).some(k=>k=='ironheart'||k=='engine');ok('converters after the boss of round 6',n>60,n);
 r.duel=1;for(let i=0;i<3000;i++)ok('none of it in a match',!E.SOLOART.has(E.rollGem(r,E.HEAT.boss)));delete r.duel}
// ---- an old save
{const r=mk([{k:'oak'},{k:'quiver'},{k:'breath'},{k:'whetstone'}]);const G=E.gearOf(r);ok('an old save works',G.oak==1&&G.near==12&&G.far==0&&E.breathOf(r)==2);win(r,{feats:{near:3}});ok('and grows from there',E.gearOf(r).near==13);for(const a of r.arts)ok('now text '+a.k,!/undefined|NaN/.test(E.gemNow(r,a)),E.gemNow(r,a))}
{const r=mk();for(const k of [...E.SOLOART,'quiver','oak']){r.arts=[];E.gainArt(r,k);const t=E.gemNow(r,r.arts[0]);ok('now text '+k,t!=null&&!/undefined|NaN/.test(t),t);const g=mk([k,'lookglass']);const b=E.start(g,true,true);for(let i=0;i<30*6&&!b.over;i++)E.step(b,1/30);ok('tripled '+k,b.ents.every(e=>Number.isFinite(e.hp)))}}
H.done();
