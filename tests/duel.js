// Multiplayer battles: the same seed and plays must give the same battle, also when plays arrive late and the battle is wound back.
const fs=require('fs'),path=require('path'),f=process.argv[2]||path.join(__dirname,'..','index.html'),N=+process.argv[3]||24;
const src=fs.readFileSync(f,'utf8').split('<script id="engine">')[1].split('</script>')[0],E=new Function(src+';return E')(),J=x=>JSON.parse(JSON.stringify(x));
let bad=0;const ok=(v,t)=>{if(!v){bad++;console.log('FAIL',t)}};
// a run made ready for a duel: 8 cards, 2 grimoires and 2 runes packs, an artifact
function kit(art){const r=E.newRun('squire');r.duel=1;const D=E.POOL.filter(k=>k!='goldmine').sort(()=>Math.random()-.5),L=[];for(const k of D)if(L.length<8&&(E.C[k].rarity!='champion'||!L.some(q=>E.C[q].rarity=='champion')))L.push(k);
 r.own=L.map(E.entry);r.deck=[...L];r.stage='duel';r.cmd=E.rnd(Object.keys(E.CMD));r.cmds=[r.cmd];if(Math.random()<.4)r.lord=E.rnd(Object.keys(E.BOSS).filter(k=>E.C[k]));r.queue=['grimoireE','grimoireE','runeE','runeE'].map(p=>({t:'open',p}));
 for(let i=0;i<200&&r.queue.length;i++){const q=r.queue[0],R=n=>Math.random()*n|0;if(q.t=='pick'){const L=q.opts.map((_,i)=>i).filter(i=>E.canPick(r,q,i));for(const o of q.opts)if(/ban|rich|coin|wild|blessed|galore|oneonly/.test(o))ok(0,'solo item offered: '+o);if(!L.length){r.queue.shift();continue}E.choose(r,E.rnd(L))}else E.choose(r,q.t=='aim'?E.rnd(q.from):q.t=='dub'||q.t=='strip'?E.rnd(q.fx):q.t=='cleanse'?[q.from[0]]:undefined)}
 ok(!r.queue.length,'packs finish: '+JSON.stringify(r.queue[0]));ok(r.deck.length==8&&r.own.every(e=>!e.ban),'still 8 usable cards');E.gainArt(r,art||E.rnd(E.DUEL_ARTS));E.sync(r);const raw=J(E.duelKit(r)),k=E.fair(raw);ok(k&&k.deck.length==8,'fair kit');ok(JSON.stringify(J(E.fair(J(k))))==JSON.stringify(J(k)),'fair twice');return k}
const run=(b,cmds,n,to)=>{for(;n<to;n++){for(const c of cmds)if(c.k==n)E.duelPlay(b,c.s,c.i,c.x,c.y);E.duelStep(b);b.fx.length=0}return n};
for(let i=0;i<1500;i++)kit();
const wins={};for(let g=0;g<N;g++){const A=kit(E.DUEL_ARTS[g%E.DUEL_ARTS.length]),B=kit(),seed=Math.random()*2**31|0,cmds=[];
 // straight: decide plays as we go
 const b=E.duel(seed,J(A),J(B),180);let n=0,marks=[];while(!b.over&&n<6000){for(const s of [0,1])if(Math.random()<.02){const S=b.sides[s],i=Math.random()*4|0,x=Math.random()*360,y=s?Math.random()*300:340+Math.random()*300;cmds.push({k:n,s,i,x,y})}n=run(b,cmds,n,n+1);if(n%60==0)marks.push([n,E.tellOf(b)])}
 wins[b.over?.by]=(wins[b.over?.by]||0)+1;ok(b.over,'ends');
 // the other device: other random numbers around it, half of the plays 1 to 60 ticks late, and a winding back each time
 let c=E.duel(seed,J(A),J(B),180),m=0,known=[],snaps=[];const late=cmds.map(q=>({q,at:q.k+(Math.random()<.5?0:1+Math.random()*60|0)}));let back=0;
 for(let t=0;t<n+80;t++){for(const l of late)if(l.at==t){known.push(l.q);known.sort((p,q)=>p.k-q.k||p.s-q.s);if(l.q.k<m){back++;while(snaps.at(-1).n>l.q.k)snaps.pop();const z=snaps.at(-1);c=E.keepsake(z.b);m=z.n}}
  while(m<=t&&m<n){if(m%15==0&&snaps.at(-1)?.n!=m)snaps.push({n:m,b:E.keepsake(c)});m=run(c,known,m,m+1);E.demo=Math.random();if(m%200==0)E.step(E.battle({me:{deck:E.POOL.slice(0,8).map(E.entry)},foe:{deck:E.POOL.slice(8,16).map(E.entry)}}),1/30)}}
 ok(E.tellOf(c)==E.tellOf(b)&&JSON.stringify(c.over)==JSON.stringify(b.over),`game ${g}: same end after ${back} rewinds`)}
console.log('endings',JSON.stringify(wins));console.log(bad?bad+' failed':'duel ok');process.exit(bad?1:0);
