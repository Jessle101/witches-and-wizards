const fs=require('fs');const E=new Function(fs.readFileSync('index.html','utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')();
let n=0,f=0;const ok=(t,c,x='')=>{n++;if(!c)f++;console.log(c?'ok  ':'FAIL',t,c?'':JSON.stringify(x))};
const mk=(deck=0)=>{const r=E.newRun('squire');E.pickDeck(r,deck);r.queue=[];r.coins=900;return r};
const give=(r,id,o={})=>{const e={...E.entry(id),...o};r.own.push(e);return e};
// dragons
{let ups=0,tot=0,first=1e9,most=0;for(let i=0;i<300;i++){const r=mk(),b=E.start(r);b.ents.filter(e=>e.kind!='tower').forEach(e=>e.hp=0);
 const c=E.stat({...E.entry('skeledragons'),evo:1});E.step(b,1/30);b.fx.length=0;c.ondie(b,{s:0,x:150,y:300,q:1});const fx=b.fx.find(x=>x.t=='bones');tot++;if(fx.up){ups++;const h=b.ents.length;let t=0,seen=0;while(t<3.4&&!seen){E.step(b,1/30);t+=1/30;seen=b.ents.some(e=>e.type=='skeledragons'&&e.s==0&&e.evo)}if(seen){first=Math.min(first,t);most=Math.max(most,t)}else ok('came back',0,t)}}
 ok('half come back',Math.abs(ups/tot-.5)<.09,ups/tot);ok('3 s after death',first>2.9&&most<3.2,[first,most]);console.log('    rate',(ups/tot).toFixed(2),'times',first.toFixed(2),most.toFixed(2))}
// duchess
{const h=e=>{const r=mk();r.cmd='daggerduchess';r.evoCmds=e?['daggerduchess']:[];const b=E.start(r);return b.ents.filter(x=>x.kind=='tower'&&x.s==0&&!x.keep).map(x=>[x.dmg,x.recharge])};console.log('    duchess',JSON.stringify(h(0)),JSON.stringify(h(1)));const a=h(0),b=h(1);ok('duchess +30%',a.length&&Math.abs(b[0][0]/a[0][0]-1.3)<.01,[a,b])}
// wings
{const r=mk();E.gainArt(r,'wings');const a=r.arts.find(x=>x.k=='wings');ok('picked',!!E.wingOf(r));let same=0,bad=0,S={};for(let i=0;i<60;i++){const q=E.wingOf(r);S[q]=1;if(!E.wingable(r).includes(q))bad++;const b=E.start(r);b.over={win:true,how:'x'};b.t=99;r.at=1;E.winRound(r,b);r.queue=[];if(E.wingOf(r)==q&&E.wingable(r).length>1)same++}ok('always different, always owned',!same&&!bad,[same,bad]);console.log('    seen',Object.keys(S).join());
 const own=E.outfit(r).find(e=>E.C[e.id].k=='unit'&&!E.C[e.id].fly);a.q=E.C[own.id].rarity;const O=E.outfit(r),L=(O.deck||O).filter?(O.deck||O):[];const w=[].concat(L).map(e=>E.stat(e)).filter(c=>c.wing);ok('only rare troops',w.length&&w.every(c=>c.k=='unit'&&c.rarity==a.q&&c.fly),w.map(c=>c.id));
 const b=E.start(r),id=w[0].id;ok('text',E.fateText(r).some(x=>x[0]=='wings'),E.fateText(r));console.log('    ',E.fateText(r)[0][1]);
 r.own.forEach(e=>e);ok('source cards untouched',r.own.every(e=>!e.fledge&&!e.wings))
 r.lord='pekka';}
{const r=mk();r.own=r.own.filter(e=>E.C[e.id].k!='unit');E.gainArt(r,'wings');ok('no troops: nothing',!E.wingOf(r))}
// boss
{const L=Object.keys(E.C).filter(k=>E.C[k].boss||E.C[k].rarity=='boss');console.log('    boss cards',L.slice(0,4));const r=mk();r.lord=L[0];E.gainArt(r,'wings');const a=r.arts.find(x=>x.k=='wings');ok('boss possible',E.wingable(r).includes('boss'));a.q='boss';console.log('    ',E.fateText(r)[0][1]);const b=E.start(r);let hit;for(let i=0;i<30*130&&!hit;i++){for(const e of b.ents)if(e.kind=='tower')e.hp=e.max;E.step(b,1/30);hit=b.ents.find(e=>e.s==0&&e.type==L[0])}ok('boss card flies',hit&&hit.fly&&(hit.wing||E.C[L[0]].fly),hit&&[hit.fly,hit.wing])}
// fly high
{const r=mk();ok('needs 2 duals',!E.shows||!E.shows(r,'grimoire','flyhigh'));const g=E.POOL.filter(k=>E.C[k].k=='unit'&&!E.C[k].fly).slice(0,2);r.own.slice(0,2);let d=r.own.filter(e=>E.C[e.id].k=='unit'&&!E.C[e.id].fly).slice(0,2);d.forEach(e=>e.wild=1);console.log('    duals',E.duals(r).map(e=>e.id));if(E.duals(r).length>1){r.queue=[{t:'pick',k:'grimoire',o:['flyhigh'],n:1}];}
 const keep=JSON.stringify(E.duals(r).length);ok('two duals',keep=='2',keep)}
// one and only
{let got=0,norm=0,packs=0,two=0;const P=30000;const r=mk();r.queue=[];for(let i=0;i<P;i++){const q=E.rollPick(r,'grimoireE').opts;const c=q.filter(x=>x=='oneonly').length;got+=c;if(c>1)two++}for(const p of ['grimoire','grimoireS'])for(let i=0;i<5000;i++)norm+=E.rollPick(r,p).opts.includes('oneonly');ok('1% each on Apprentice',Math.abs(got/P/7-.01)<.0012,got/P/7);ok('never elsewhere',!norm&&!two,[norm,two]);console.log('    rate',(got/P/7*100).toFixed(2)+'%')
 r.only=1;r.at=1;const i=r.shop?.findIndex(o=>o.p=='single');if(i>=0)ok('hold blocked',!E.hold(r,i));const b=E.start(r);b.over={win:true,how:'x'};b.t=99;E.winRound(r,b);E.openChest(r);E.emptyChest(r);r.queue=[];const o=r.shop.find(o=>o.only);ok('one card has the lot',o&&o.p=='single'&&o.fx.length>4&&!r.only,o);console.log('    ',o?.id,o?.fx.join());ok('hold works again',E.hold(r,r.shop.findIndex(o=>o.p=='single')));
 r.coins=9999;const j=r.shop.indexOf(o);E.buy(r,j);ok('exiled once bought',r.onlyGone,r);let z=0;for(let i=0;i<3000;i++)z+=E.rollPick(r,'grimoireE').opts.includes('oneonly');ok('gone from packs',!z,z);console.log('    note',JSON.stringify(r.queue.at(-1)||'').slice(0,200));const e=r.own.find(e=>e.id==o.id);console.log('    card',JSON.stringify(e));if(e){const c=E.stat(e);ok('stats fine',Number.isFinite(c.cost)&&(!c.hp||c.hp>0),c)}}
console.log(n+' tests, '+f+' failed');
