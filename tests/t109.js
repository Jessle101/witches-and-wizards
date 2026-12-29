// Unbound forms: learn one once and you are always right. No counting hits, no building up, no luck
global.WAYS=1;const {E,C,ok,near,ent,fresh,play,put,run,still,tough,tower,find,kill,done}=require('./help.js');
const src=require('fs').readFileSync(process.argv[2]||__dirname+'/../index.html','utf8').split('<script id="engine">')[1].split('</script>')[0];
const forms=src.split('\n').filter(l=>/^ [a-z0-9]+:EV\(/.test(l));ok('found them',forms.length>240,forms.length);
ok('no form counts hits',!forms.some(l=>/every\((a|u|b),'n/.test(l)),forms.filter(l=>/every\((a|u|b),'n/.test(l)).map(l=>l.slice(0,30)).join());
const luck=forms.filter(l=>/rand\(\)/.test(l));ok('no form rolls dice',!luck.length,luck.map(l=>l.slice(0,30)).join());
ok('nor says so',!Object.values(E.EVOS).some(e=>/\b(every (second|third|fourth|fifth|tenth|other)|random|% chance)\b/i.test(e.d)),Object.values(E.EVOS).filter(e=>/\b(every (second|third|fourth|fifth|tenth|other)|random|% chance)\b/i.test(e.d)).map(e=>e.n).join());
const U=(k,y=440,o={})=>{const b=fresh(),u=play(b,0,k,90,y,{evo:1,...o});return{b,u}},log=(b,v,t)=>{let h=v.hp;const L=[];run(b,t,()=>{if(v.hp<h-.01){L.push(Math.round(h-v.hp));h=v.hp}});return L};
for(const k of ['minions','megaminion','flyingmachine','musketeer','berserker','bats','minipekka','valkyrie','megaknight','ronin','barbarians']){const {b,u}=U(k);run(b,1.6);const v=tough(put(b,1,'golem',90,400));v.bulk=1;for(const o of find(b,k).slice(1))o.hp=0;for(const e of b.ents)if(e.kind=='tower')e.dmg=0;const L=log(b,v,9);ok(E.EVOS[k].n+': every hit the same',L.length>3&&new Set(L).size==1,L.join())}
{const {b}=U('minions');run(b,1.2);const v=tough(put(b,1,'golem',90,380));for(const e of b.ents)if(e.type=='minions')e.dmg=1e-9;run(b,.3);const h=v.hp;for(const e of find(b,'minions')){e.x=v.x;e.y=v.y}kill(b,find(b,'minions')[0]);ok('Dive Bomb: 150 for each that dies',find(b,'minions').length<2&&near(h-v.hp,150*(2-find(b,'minions').length),.05),h-v.hp)}
{const {b}=U('skeledragons'),calm=()=>{for(const e of b.ents)if(!e.s)e.dmg=0};run(b,1.3);calm();kill(b,find(b,'skeledragons')[0]);run(b,4.5);const L=find(b,'skeledragons');ok('Reborn: back',L.length==2,L.length);calm();kill(b,L.find(o=>o.again));run(b,5);ok('but only once',find(b,'skeledragons').length==1,find(b,'skeledragons').length)}
{const {b}=U('goblingang');run(b,8);ok('Lucky Nine',find(b,'goblins').length==5,find(b,'goblins').length)}
{const {b}=U('skeletonking');run(b,3);ok('Head Start: two Shelfcaps',find(b,'guards').length==2,find(b,'guards').length)}
{const {b,u}=U('megaminion');run(b,1.2);ok('Thick Iron: a shield',u.shield==400,u.shield)}
{const {b,u}=U('flyingmachine');run(b,1.2);const k=put(b,1,'musketeer',90,350);k.sp=0;u.dmg=0;u.hp=u.max=1e6;u.sp=1e-9;const L=log(b,u,k.cd*4+1);ok('Barrel Roll: two hits, then no more',L.length>=1&&L.length<=3,L.length)}
{const {b}=U('mortar');const v=tough(put(b,1,'golem',90,300));v.sp=1e-9;run(b,20);ok('Stowaway: one a shell',find(b,'skeleton').length>=2,find(b,'skeleton').length)}
{const {b,u}=U('goblinhut');run(b,1.2);kill(b,u);run(b,1);ok('Live Music: a Fiddler',find(b,'dartgoblin').length==1&&!find(b,'speargoblins').length,find(b,'dartgoblin').length)}
{const b=fresh(),S=b.sides[1];S.flow=0;S.nectar=6;play(b,0,'electrowizard',90,440,{evo:1});run(b,2);ok('Short Circuit: 1 Mana',near(S.nectar,5),S.nectar)}
{const b=fresh(),v=still(put(b,1,'knight',90,420));run(b,.2);play(b,0,'icewizard',90,440,{evo:1});let n=0;run(b,1.6,()=>{if(v.frozen>1)n=1});ok('Cold Snap: freezes as he lands',n)}
{const {b,u}=U('electrogiant');still(u);const L=[0,1,2].map(i=>tough(put(b,1,'golem',70+i*20,395)));u.dmg=0;run(b,4);ok('Overload: two at once',L.filter(v=>v.hp<1e6).length>=2,L.map(v=>1e6-v.hp).join())}
{const {b,u}=U('giant');still(u);const k=still(put(b,0,'knight',90,470));k.hp=500;run(b,1.2);const h=k.hp;run(b,3);ok('Shade: 40 a second',near(k.hp-h,120,.1),k.hp-h)}
{const b=fresh(),v=put(b,1,'giant',90,300);v.hp=v.max=1e6;run(b,.3);play(b,0,'rocket',90,300,{evo:1});run(b,6);ok('Crater slows',v.slow>0&&near(v.slowk,.5),v.slowk)}
{const {b,u}=U('flmagnum'),T=tower(b,1);run(b,1.2);const h=T.hp;kill(b,u);run(b,3);ok('Pop the Cork: 900, once it breaks',near(h-T.hp,900,.05),h-T.hp)}
{const {b,u}=U('gcoldhand');const k=still(put(b,0,'giant',90,425));run(b,2);ok('High Five: a shield',k.shield==250||!u.fives,k.shield)}
{const g=()=>{const {b}=U('piharpoon',470);const S=[];run(b,25,()=>{for(const e of b.ents)if(!e.s&&e.kind=='unit'&&e.type!='piharpoon'&&!S.includes(e.type))S.push(e.type)});return S.join()};ok('Gone Fishing: always Swabbies',g()=='piswab',g())}
{const {b}=U('sfowl');run(b,1.2);ok('Special Delivery: Winter',b.sides[0].q[0].id=='freeze'&&b.sides[0].q[0].gratis,b.sides[0].q[0].id)}
{const b=fresh(),k=put(b,1,'knight',90,420);k.sp=1e-9;k.hp=k.max=1e6;play(b,0,'hvbumble',90,440,{evo:1});run(b,2);ok('Pollen: half as fast',k.hastT>b.t&&k.hastK==.5,k.hastK)}
for(const k of Object.keys(E.EVOS).filter(k=>C[k]&&C[k].k&&!C[k].token&&E.POOL.includes(k))){const b=fresh();put(b,1,'knight',90,380);put(b,1,'babydragon',110,380);put(b,0,'giant',90,470);b.sides[0].prev=ent('knight');let e='';try{E.play(b,0,1,1,1);b.sides[0].nectar=10;b.sides[0].hand[0]=ent(k,{evo:1});if(!E.play(b,0,0,90,440)&&!E.play(b,0,0,90,300)&&!C[k].mirror&&!C[k].dark)throw Error('never played');run(b,14)}catch(x){e=x.message}ok(E.EVOS[k].n+' runs',!e&&b.ents.every(o=>isFinite(o.x+o.y+o.hp)),e)}
done();
