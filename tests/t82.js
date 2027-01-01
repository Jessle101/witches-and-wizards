// v86: six fixed starter decks
const fs=require('fs');const E=new Function(fs.readFileSync('index.html','utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')();
let n=0,f=0;const ok=(t,c,x='')=>{n++;if(!c)f++;console.log(c?'ok  ':'FAIL',t,c?'':JSON.stringify(x))};
const S=Object.values(E.STARTERS),MUST=[['giant','balloon'],['xbow','tesla'],['miner','wallbreakers','poison'],['goblinbarrel','princess'],['hogrider','earthquake'],['battleram','valkyrie']],NO=['megaknight','bandit','electrogiant'];
ok('six decks of 8 different cards',S.length==6&&S.every(s=>s.d.length==8&&new Set(s.d).size==8&&s.d.every(k=>E.C[k])));
ok('the cards that were asked for',S.every((s,i)=>MUST[i].every(k=>s.d.includes(k))));
ok('no champions and none of the strongest cards',S.every(s=>s.d.every(k=>E.C[k].rarity!='champion'&&!NO.includes(k))));
for(const c of Object.keys(E.CLASSES)){const K=E.CLASSES[c],own=K.deck||K.trio||K.wild||K.picks||K.dead||K.kin,Z=K.size||8;let bad=0,seen=new Set;for(let i=0;i<150;i++){const r=E.newRun(c),N=r.draft.map(E.starterName);if(own){if(N.some(Boolean)&&!K.wild)bad++;continue}
 if(K.made){N.forEach(x=>seen.add(x));if(N.length!=6||new Set(N).size!=6||N.some(x=>!x))bad++;E.pickDeck(r,1);if(r.deck.length!=8||r.own.some(e=>!e.stuck||!e.locked||!e.inv||e.streak))bad++;continue}
 if(r.draft.length!=(K.drafts||6))bad++;for(const d of r.draft){seen.add(d.join());const w=d.filter(k=>E.WINS.has(k)).length,sp=d.filter(k=>E.C[k].k=='spell'&&!E.WINS.has(k)).length;if(d.length!=Z||new Set(d).size!=Z||w!=1||sp!=1||d.filter(k=>E.C[k].rarity=='champion').length>1)bad++}E.pickDeck(r,1);if(r.deck.length!=Z||r.own.some(e=>e.stuck||e.locked))bad++}
 ok(c+(own?' keeps its own deck':K.made?' has the six made decks, all with Consistency':' picks from random decks with 1 win condition and 1 spell'),!bad&&(own||(K.made?seen.size==6:seen.size>800)),[bad,seen.size])}
console.log(n+' tests, '+f+' failed');if(f)process.exit(1);
