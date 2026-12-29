// v1.31: Coil leaves the arena when its time runs out underground, Lucky Seven is 7 troops, and the Unbound grimoire
const fs=require('fs');const E=new Function(fs.readFileSync(process.argv[2]||'index.html','utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')();
let n=0,bad=0;const ok=(t,c,x='')=>{n++;if(!c){bad++;console.log('FAIL',t,x)}};
const free={};
const mk=(id,evo=0)=>{const r=E.newRun('merchant','apprentice');E.pickDeck(r,0);r.queue=[];r.arts=[];const b=E.start(r);b.sides.forEach(S=>{S.ai=false;S.smart=false;S.flow=0});b.bossAt=1e9;for(const k of ['cannon','tesla','goblinhut'])free[k]=E.canPlace(b,0,E.stat(E.entry(k)),90,460);const S=b.sides[0];S.hand[0]={...E.entry(id),evo};S.nectar=10;ok('played '+id,E.play(b,0,0,90,460));return b};
const run=(b,s,f)=>{for(let i=0;i<60*s;i++){E.step(b,1/60);f?.();b.fx.length=0;b.ents.forEach(e=>{if(e.kind=='tower'||e.type!='tesla'){e.hp=e.max;if(e.kind=='unit')e.safe=1e9}})}};
for(const evo of [0,1]){const b=mk('tesla',evo),at=()=>b.ents.filter(e=>e.type=='tesla').length;run(b,3);ok('Coil is out',at()==1);ok('and hides',b.ents.find(e=>e.type=='tesla').sunk);ok('its space is taken',!E.canPlace(b,0,E.stat(E.entry('knight')),90,460));
 run(b,27);ok('Coil is gone after its time underground '+evo,at()==0);ok('troops fit there again',E.canPlace(b,0,E.stat(E.entry('knight')),90,460));for(const k of ['cannon','tesla','goblinhut'])ok('buildings too, as before it stood there: '+k,E.canPlace(b,0,E.stat(E.entry(k)),90,460)==free[k])}
for(const evo of [0,1]){const b=mk('goblingang',evo);const c=k=>b.ents.filter(e=>e.s==0&&e.type==k).length;run(b,1.5);ok('3 in front and 4 throwers',c('goblins')==3&&c('speargoblins')==4,c('goblins')+' '+c('speargoblins'));run(b,5.5);ok(evo?'Lucky Nine is 9':'still 7',c('goblins')+c('speargoblins')==(evo?9:7),c('goblins')+c('speargoblins'))}
ok('Unbound',E.GRIMS.evolve[0]=='Unbound');
ok('Coil itself fits there',free.tesla,JSON.stringify(free));
console.log(n+' tests, '+bad+' failed');process.exit(bad?1:0);