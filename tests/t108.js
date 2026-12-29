// Commanders and the Main Castle: our own numbers, one rule each, and Ken exactly as he was
global.WAYS=1;const {E,C,ok,near,put,run,still,tough,done}=require('./help.js');const T=E.CMD;
ok('Ken unchanged',JSON.stringify([T.ken.hp,T.ken.dmg,T.ken.cd,T.ken.first,T.ken.range,T.ken.shot,T.ken.ken,T.ken.way])=='[3052,109,1.23,0.8,150,"flask",{"calm":25,"mad":15,"reach":20,"r":60},null]',JSON.stringify(T.ken));
const WAS={towerprincess:[3052,109,.8],wizardcmd:[2747,304,3.3],witchcmd:[3205,87,.96],royalchef:[2703,109,1],cannoneer:[2616,320,2.2],motherwitch:[2899,109,.8],daggerduchess:[2768,107,.5]};
for(const k in WAS)ok(T[k].name+' has its own numbers',T[k].hp!=WAS[k][0]&&T[k].dmg!=WAS[k][1]&&T[k].cd!=WAS[k][2]);
const mk=(cmd,evo=0)=>{const D=['knight','goblins','giant','minions','archers','musketeer','valkyrie','cannon'].map(k=>E.entry(k)),b=E.battle({gear:{},me:{deck:D,ai:false,cmd,cmdEvo:evo},foe:{deck:D.map(e=>({...e})),ai:false}});for(const S of b.sides){S.nectar=0;S.flow=0}for(const e of b.ents)if(e.s)e.dmg=0;return b},L=b=>b.ents.find(e=>e.kind=='tower'&&!e.s&&e.at=='l');
const hits=(cmd,secs,id='golem',evo=0)=>{const b=mk(cmd,evo),t=L(b),v=tough(put(b,1,id,t.x,t.y-80));for(const e of b.ents)if(e.kind=='tower'&&e!=t)e.dmg=0;let h=v.hp,out=[];run(b,secs,()=>{if(v.hp<h-.5){out.push(Math.round(h-v.hp));h=v.hp}});return{out,v,b,t}};
{const d=T.towerprincess.dmg,{out}=hits('towerprincess',9);ok('Sentry: every fourth is double',out[3]==d*2&&out[0]==d&&out[7]==d*2,out.join())}
{const {v,b}=hits('wizardcmd',2);ok('Pyro sets them on fire',v.ven?.d>0||1e6-v.hp>T.wizardcmd.dmg,1e6-v.hp)}
{const {v,b}=hits('witchcmd',2);ok('Gardener: mud',v.paceT>b.t&&near(v.paceK,.85),v.paceK)}
{const d=T.cannoneer.dmg,{out}=hits('cannoneer',6);ok('Gunner: the first shot hits harder',out[0]==Math.round(d*1.35)&&out[1]==d,out.join())}
{const {v,b}=hits('motherwitch',2);ok('Hag weakens',v.hardT>b.t&&near(v.hardK,.85),v.hardK)}
{const d=T.daggerduchess.dmg,{out}=hits('daggerduchess',12);ok('Juggler: the sixth knife, once a set',out[5]==d*3&&out.filter(n=>n==d*3).length==1,out.join())}
{const b=mk('royalchef'),a=still(put(b,0,'giant',180,500)),c=still(put(b,0,'knight',120,520));for(const e of b.ents)if(e.kind=='tower')e.dmg=0;a.way=c.way=0;a.act=c.act=0;c.hp=c.max*.4;run(b,16);ok('Cook: the most hurt one, 30% and +2',near(c.hp/c.max,.7,.02)&&c.fed==1&&!a.fed&&near(c.max,C.knight.hp*1.1),[c.hp/c.max,a.fed].join())}
{const b=mk('towerprincess'),k=b.ents.find(e=>e.keep&&!e.s),v=tough(put(b,1,'golem',k.x,k.y-90)),w=tough(put(b,1,'golem',k.x+58,k.y-90));k.nap=0;for(const e of b.ents)if(e.kind=='tower'&&e!=k)e.dmg=0;v.x=w.x-50;run(b,8);ok('Main Castle: every fifth shot is wide',k.max==E.KEEP&&k.dmg==E.KEEPER.dmg&&v.hp<1e6&&w.hp<1e6,[1e6-v.hp,1e6-w.hp].join())}
for(const cmd of Object.keys(T))for(const evo of [0,1]){const D=['knight','goblins','giant','minions','archers','fireball','valkyrie','cannon'].map(k=>E.entry(k)),b=E.battle({gear:{},me:{deck:D,ai:true,cmd,cmdEvo:evo},foe:{deck:D.map(e=>({...e})),smart:true,think:1,cmd,cmdEvo:evo}});for(let i=0;i<2400&&!b.over;i++)E.step(b,1/30);ok(T[cmd].name+' whole battle',b.ents.every(e=>isFinite(e.x+e.y+e.hp)))}
done();
