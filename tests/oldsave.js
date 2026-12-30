// Runs saved by an older build must load and play on. node tests/oldsave.js index.html old.html
const fs=require('fs'),A=require('assert');const L=p=>new Function(fs.readFileSync(p,'utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')(),N=L(process.argv[2]||'index.html'),O=L(process.argv[3]),rite=require('./rite.js');
const ans=(E,r,q)=>{const R=E.rnd;return q.t=='find'?(E.packed(r)?'sell':'take'):q.t=='dub'||q.t=='strip'?R(q.fx):q.t=='cleanse'?q.from.slice(0,1):q.t=='aim'||q.t=='crown'?R(q.from):q.t=='throne'?R(r.lords):q.t=='fates'?q.from.slice(0,2):q.t=='replace'?null:q.t=='trim'?R(E.canDrop(r)).id:q.t=='pick'?q.opts.findIndex((_,i)=>E.canPick(r,q,i)):q.t=='pack'?q.opts.findIndex(o=>!o.got&&!o.soon):0};
const drain=(E,r,max=400)=>{let g=0;while(r.queue.length&&g++<max){const q=r.queue[0],m=JSON.stringify([r.queue,r.own.length]);E.choose(r,(E==N?rite(E,r,q):undefined)??ans(E,r,q));if(r.queue.length&&JSON.stringify([r.queue,r.own.length])==m)r.queue.shift()}};
const win=(E,r)=>E.winRound(r,{t:60,ents:['l','r','k'].map(at=>({s:0,at,kind:'tower',hp:80,max:100})),had:[3,3],over:{how:''},sides:[{used:{},kills:20}]});
const step=(E,r)=>{win(E,r);E.openChest(r);r.chest.sig=null;E.emptyChest(r);drain(E,r);for(let k=0;k<5;k++){E.buy(r,Math.random()*r.shop.length|0);drain(E,r)}};
let n=0;const at={},K=Object.keys(O.CLASSES);for(let i=0;i<400;i++){let r=O.newRun(K[i%K.length],O.rnd(['novice','apprentice','master','extreme']));O.pickDeck(r,0);r.queue=[];const m=1+Math.random()*13|0;for(let k=0;k<m;k++)step(O,r);
 const where=i%4;if(where==1){win(O,r)}if(where==2){win(O,r);O.openChest(r);r.chest.sig=null;O.emptyChest(r);drain(O,r,Math.random()*4|0)}if(where==3)r.stage='map';
 r=JSON.parse(JSON.stringify(r));const ids=r.own.map(e=>e.id).sort().join();N.sync(r);if(!r.draft)N.tidy(r);A.equal(r.own.map(e=>e.id).sort().join(),ids);
 if(r.stage=='chest'){N.openChest(r);r.chest.sig=null;N.emptyChest(r)}drain(N,r);for(const a of r.arts)A.ok(N.gemNow(r,a)!==undefined);if(r.stage=='shop'){N.reroll(r);for(let k=0;k<4;k++){N.buy(r,Math.random()*r.shop.length|0);drain(N,r)}}
 r.stage='map';N.levy(r);drain(N,r);const b=N.start(r,true);for(let j=0;j<60;j++)N.step(b,1/30);A.ok(b.ents.every(e=>isFinite(e.hp+e.x+e.y)));for(let k=0;k<6;k++)step(N,r);n++;at[where]=(at[where]||0)+1}
console.log(n+' old runs played on',at,'0 failed');
