// Card strength in points: 1 point is 5%, everything is a whole point, and no text speaks of levels or percent stronger
const fs=require('fs');const E=new Function(fs.readFileSync(process.argv[2]||'index.html','utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')();
let n=0,bad=0;const ok=(t,c,x='')=>{n++;if(!c){bad++;console.log('FAIL',t,x)}};
const mk=()=>{const r=E.newRun('merchant');E.pickDeck(r,0);r.queue=[];r.arts=[];return r},use=(r,k)=>{r.queue=[{t:'pick',k:'rune',opts:[k],left:1}];E.choose(r,0);while(r.queue.length&&r.queue[0].t!='aim')r.queue.shift()};
ok('signed',E.signed(10)=='+2'&&E.signed(-5)=='-1'&&E.signed(0)=='0'&&E.signed(50)=='+10'&&E.amt(-10)=='2');
let r=mk();use(r,'overpowered');const v=r.own.map(e=>E.signed(E.pct(e))).sort();ok('Overpowered',v.filter(x=>x=='+10').length==1&&v.filter(x=>x=='-1').length==r.own.length-1,v.join());
r=mk();for(const e of r.own)e.buff=8;ok('an odd strength in an old save counts as shown',r.own.every(e=>E.pct(e)==10&&E.stat(e).hp===undefined||E.pct(e)==10));
r=mk();r.own[0].feasted=1;r.own[0].fed=8;ok('old meals count in whole points',E.pct(r.own[0])==5);
for(const k of Object.keys(E.GEMS)){r=mk();r.stats={...r.stats,kills:730,towers:9};r.slain=2;try{E.gainArt(r,k)}catch{continue}const a=r.arts.find(a=>a.k==k);if(a&&a.n===0)a.n=3;for(const e of E.outfit(r))for(const [q,g] of e.gains||[])ok('whole points '+q,g%5==0,g);const t=a&&E.gemNow(r,a);ok('note '+k,!/NaN|undefined|level/i.test(t||''),t)}
const walk=(o,p)=>{for(const k in o){const v=o[k];if(typeof v=='string'&&v.length>12&&!/^M|^#/.test(v)){ok('text '+p+k,!/\|\||\{\d|\{=|% (stronger|weaker|to (its|their) stats)|half their stats|\d½? levels?\b(?! higher|.*boss)|undefined/.test(v),v)}else if(v&&typeof v=='object')walk(v,p+k+'.')}};
for(const k of ['RUNES','GRIMS','GEMS','EXTRA','CLASSES','ITEM','CMD','EVOS'])if(E[k])walk(E[k],k+'.');
const b=E.start((()=>{const r=mk();r.stage='map';return r})());ok('battle starts',!!b);
console.log(n+' tests, '+bad+' failed');process.exit(bad?1:0);
