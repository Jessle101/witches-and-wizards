// v81: castles, opponents' boosts, better cards and Mystic odds grow with prestige
const fs=require('fs');const E=new Function(fs.readFileSync('index.html','utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')();
let n=0,f=0;const ok=(t,c,x='')=>{n++;if(!c)f++;console.log(c?'ok  ':'FAIL',t,c?'':JSON.stringify(x))};
const M=['novice','apprentice','master','extreme'],near=(a,b)=>Math.abs(a-b)<.01;
const at=(m,p,r,c='squire')=>{const q=E.newRun(c,m);E.pickDeck(q,0);q.queue=[];q.prestige=p;q.foes=E.rollFoes(p,null,[],E.MODES[m].ahead||0);q.at=r;q.fd=null;return q};
for(const p of [0,1,5,10]){const q=at('apprentice',p,8);q.foes[8].boss=q.foes[8].i='hydra';q.foes[8].with='weaver';const b=E.start(q),T=s=>b.ents.filter(e=>e.kind=='tower'&&e.s==s),z=E.start(at('apprentice',0,8)).ents.filter(e=>e.kind=='tower'&&!e.s);
 ok('your towers at prestige '+p,T(0).every((e,i)=>near(e.max/z[i].max,1+.2*p)&&near(e.dmg/z[i].dmg,1+.1*p)),T(0).map(e=>[e.max,e.dmg]))}
for(const m of M){let last=0,small=0;for(let p=0;p<12;p++){const a=E.foeHp(p,true,E.MODES[m]),b=E.foeHp(p,false,E.MODES[m]);if(a<=last||b<=small)ok(m+' castles keep growing',0,[p,a,b]);last=a;small=b}}
ok('castles: bosses full, opponents 30% in round 1 and 47.5% in round 8, then 20% more each prestige',near(E.foeHp(0,true),1)&&near(E.foeHp(0,false),.3)&&near(E.foeHp(0,false,{},7),.475)&&near(E.foeHp(1,false)/E.toughAt(1,{}),.5)&&near(E.foeHp(2,false,{},7)/E.toughAt(2,{}),.875));
const avg=(m,p,r)=>{let s=0,k=0;for(let i=0;i<60;i++)for(const e of E.foeDeck(at(m,p,r))){s+=E.pct(e);k++}return s/k};
for(const p of [2,5,10]){const B=M.map(m=>avg(m,p,8)),N=M.map(m=>avg(m,p,7));ok('harder modes hit harder at prestige '+p,B.every((x,i)=>!i||x>B[i-1]*.97)&&B[0]<B[3],B);ok('opponents get about three quarters at prestige '+p,N.every((x,i)=>x/B[i]>.55&&x/B[i]<.85),[N,B])}
{const c=p=>{let ev=0,le=0,ch=0;for(let i=0;i<40;i++)for(const o of E.rollFoes(p).filter(o=>o.npc)){if(new Set(o.d).size!=8)ok('8 different cards',0,o.d);ev+=(o.evo||[]).length;for(const k of o.d){le+=E.C[k].rarity=='legendary';ch+=E.C[k].rarity=='champion'}}return[ev,le,ch].map(x=>x/240)},a=c(0),b=c(2),d=c(6);console.log(a,b,d);ok('better cards with prestige',a[0]<b[0]&&b[0]<d[0]&&a[1]<b[1]&&b[1]<d[1]&&d[2]>=.95&&a[2]<d[2],[a,b,d])}
{const o=(k,m,p)=>E.mysticOdds(k,E.MODES[m],p);ok('Mystic odds',near(o('pristine','apprentice',9),1.2)&&near(o('regular','novice',0),1.5*E.MYSTERY.regular)&&near(o('pristine','master',0),2.4)&&near(o('pristine','extreme',0),4.8)&&near(o('pristine','extreme',4),9.6)&&o('supernova','extreme',40)==50&&near(E.mysticOdds('pristine',false,3),.8))}
console.log(n+' tests, '+f+' failed');if(f)process.exit(1);
