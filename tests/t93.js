// v1.26: Mystic items are 1.5 times as likely (v1.47, was twice) on Novice and Apprentice, unchanged on Master and Extreme
const fs=require('fs'),s=fs.readFileSync(__dirname+'/../index.html','utf8').split('<script id="engine">')[1].split('</script>')[0],E=new Function('performance',s+';return E')(performance);
let bad=0,n=0;const ok=(t,c,x='')=>{n++;if(!c){bad++;console.log('FAIL',t,x)}};
const pack=mode=>{let hit=0,N=30000;for(let i=0;i<N;i++){const r=E.newRun('squire',mode);if(r.draft)E.pickDeck(r,0);r.mode=mode;r.luck=4;r.queue=[{t:'open',p:'grimoireE'}];E.choose(r);if((r.queue[0]?.opts||[]).some(k=>E.MYSTIC.has(k)))hit++}return hit/N};
const each=x=>-Math.log(1-x),L=Object.fromEntries(['novice','apprentice','master','extreme'].map(m=>[m,each(pack(m))])); // per grimoire: a pack rolls several
ok('novice 1.5 times master',Math.abs(L.novice/L.master-1.5)<.25,L);ok('apprentice 1.5 times extreme',Math.abs(L.apprentice/L.extreme-1.5)<.25,L);
const b=(k,m,p)=>E.mysticOdds(k,E.MODES[m],p),near=(a,b)=>Math.abs(a-b)<1e-9;
for(const k in E.MYSTERY){ok(k,near(b(k,'novice',0),1.5*E.MYSTERY[k])&&near(b(k,'apprentice',3),1.5*E.MYSTERY[k])&&near(b(k,'master',0),3*E.MYSTERY[k])&&near(b(k,'extreme',0),6*E.MYSTERY[k]))}
console.log(n+' tests, '+bad+' failed');process.exit(bad?1:0);
