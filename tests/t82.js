// v86: six fixed starter decks
const fs=require('fs');const E=new Function(fs.readFileSync('index.html','utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')();
let n=0,f=0;const ok=(t,c,x='')=>{n++;if(!c)f++;console.log(c?'ok  ':'FAIL',t,c?'':JSON.stringify(x))};
const S=Object.values(E.STARTERS),MUST=[['giant','balloon'],['xbow','tesla'],['miner','wallbreakers','poison'],['goblinbarrel','princess'],['hogrider','earthquake'],['battleram','valkyrie']],NO=['megaknight','bandit','electrogiant'];
ok('six decks of 8 different cards',S.length==6&&S.every(s=>s.d.length==8&&new Set(s.d).size==8&&s.d.every(k=>E.C[k])));
ok('the cards that were asked for',S.every((s,i)=>MUST[i].every(k=>s.d.includes(k))));
ok('no champions and none of the strongest cards',S.every(s=>s.d.every(k=>E.C[k].rarity!='champion'&&!NO.includes(k))));
for(const c of Object.keys(E.CLASSES)){const K=E.CLASSES[c],own=K.deck||K.trio||K.wild||K.picks;let bad=0,seen=new Set;for(let i=0;i<150;i++){const r=E.newRun(c),N=r.draft.map(E.starterName);if(own){if(N.some(Boolean)&&!K.wild)bad++;continue}N.forEach(x=>seen.add(x));if(r.draft.length!=(K.drafts||6)||N.some(x=>!x)||new Set(N).size!=N.length||r.draft.some(d=>d.length!=(K.size||8)))bad++;E.pickDeck(r,1);if(r.deck.length!=(K.size||8))bad++}ok(c+(own?' keeps its own deck':' picks from different starter decks'),!bad&&(own||seen.size==6),[bad,seen.size])}
console.log(n+' tests, '+f+' failed');if(f)process.exit(1);
