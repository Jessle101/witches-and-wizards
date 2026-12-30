// Opponents: 36 people, and a deck that changes every time. node tests/enemies.js
const fs=require('fs'),path=require('path'),vm=require('vm');const s=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const ctx={console,performance,Math,setTimeout(){},localStorage:{getItem:()=>null,setItem(){}}};ctx.window=ctx;vm.createContext(ctx);vm.runInContext(s.match(/<script id="engine">([\s\S]*?)<\/script>/)[1]+';globalThis.EE=E',ctx);
const E=ctx.EE,C=E.C,N=E.NPCS,K=Object.keys(N);let bad=0;const ok=(n,v,x='')=>{if(!v)bad++;console.log(v?'ok  ':'FAIL',n,x)};
const tally=d=>['common','rare','epic','legendary','champion'].map(r=>d.filter(k=>C[k].rarity==r).length).join('');
ok('36 people, 12 in each group',K.length==36&&['early','mid','late'].every(w=>K.filter(k=>N[k].when==w).length==12));
ok('no id is also a card',!K.some(k=>C[k]),K.filter(k=>C[k]));
ok('every line of text is there',K.every(k=>['n','t','plan','tip','hi','bye','gloat'].every(q=>N[k][q])));
ok('a portrait and a color for each',K.every(k=>new RegExp('\\n '+k+'\\(T,t\\)\\{').test(s)&&new RegExp('HUE=\\{[^}]*\\b'+k+':').test(s)),K.filter(k=>!new RegExp('\\n '+k+'\\(T,t\\)\\{').test(s)));
let shape=1,air=1,own=1,dup=1;for(const k of K)for(let i=0;i<81;i++){const d=[...N[k].core,...N[k].pick.map((p,j)=>p[Math.floor(i/3**j)%3])];if(tally(d)!='52100')shape=0;if(new Set(d).size<8)dup=0;if(!d.every(c=>E.POOL.includes(c)))own=0;if(d.filter(c=>C[c].k!='spell'&&(C[c].air||C[c].squad)).length<2)air=0}
ok('every deck: 5 commons, 2 rares, 1 epic',shape);ok('no card twice',dup);ok('only real cards',own);ok('at least 2 answers to flyers',air);
for(const p of [0,1,2,3,5,8,12]){let good=1,kept=0,n=0,leg=0;for(let i=0;i<300;i++)for(const f of E.rollFoes(p))if(f.npc){n++;if(new Set(f.d).size!=8||f.d.some(c=>!C[c])||f.evo?.some(c=>!f.d.includes(c)))good=0;kept+=N[f.npc].core.every(c=>f.d.includes(c));leg+=f.d.filter(c=>['legendary','champion'].includes(C[c].rarity)).length}ok('prestige '+p+': sound decks',good,`own 4 cards kept ${(100*kept/n).toFixed(0)}%, strong cards ${(leg/n).toFixed(1)}`);ok('  own 4 cards always there',kept==n)}
{let faced=[];E.RECALL.of=()=>faced;let rep=0;for(let i=0;i<6;i++)for(const f of E.rollFoes(0))if(f.npc){if(faced.includes(f.npc))rep++;faced=[...faced.filter(k=>k!=f.npc),f.npc]}ok('6 sets without a repeat',!rep&&faced.length==36);
 let soon=0;for(let i=0;i<300;i++){const last=faced.slice(-18);for(const f of E.rollFoes(0))if(f.npc){if(last.includes(f.npc))soon++;}for(const f of E.rollFoes(0))if(f.npc)faced=[...faced.filter(k=>k!=f.npc),f.npc]}ok('after that, never anyone from the last 3 sets',!soon,soon);
 E.RECALL.of=()=>['gone','pip'];ok('unknown names in a save are harmless',E.rollFoes(0).length==9);E.RECALL.of=()=>[]}
{const seen=new Set;for(let i=0;i<4000;i++)for(const f of E.rollFoes(0))if(f.npc=='bile')seen.add([...f.d].sort().join());ok('Doctor Bile brings all 81 decks',seen.size==81,seen.size)}
{let over=0;for(const k of K){const r=E.newRun('squire');r.at={early:0,mid:3,late:6}[N[k].when];const d=E.npcDeck(N[k]);r.foes[r.at]={npc:k,n:N[k].n,i:k,c:'towerprincess',d,h:N[k].tip};const b=E.start(r,true);let n=0;while(!b.over&&n++<12000)E.step(b,1/30);if(b.over)over++}ok('a whole battle against all 36 ends',over==36,over)}
console.log(bad?bad+' FAILED':'all good');process.exit(bad?1:0);
