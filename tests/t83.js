// v86: bonuses are the last thing you open
const fs=require('fs');const E=new Function(fs.readFileSync('index.html','utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')();
let n=0,f=0;const ok=(t,c,x='')=>{n++;if(!c)f++;console.log(c?'ok  ':'FAIL',t,c?'':JSON.stringify(x))};
const C={coins:5,open:1,kind:'supernova',boss:0,pack:'enhanced',extra:'special',bonus:'runeS',more:['rune','commander','artifact1','artifact1']};
ok('bonuses come last',E.inside(C).join()=='enhanced,special,rune,artifact1,artifact1,runeS,commander',E.inside(C));
ok('they are named as bonuses',E.extras(C).join()=='runeS,commander',E.extras(C));
const M={...C,bonus:null,more:['rune'],mystic:'x'};ok('a Mystic is the very last',E.inside(M).pop()=='mystic'&&E.extras(M).join()=='mystic');
ok('no bonus, nothing face down',E.extras({pack:'basic'}).length==0&&E.inside({pack:'basic'}).join()=='basic');
const r=E.newRun('squire');E.pickDeck(r,0);r.stage='chest';r.chest={...C};E.emptyChest(r);const q=r.queue.filter(x=>x.t=='open').map(x=>x.p);ok('nothing is lost and the order holds',q.join()==E.inside(C).join(),q);
console.log(n+' tests, '+f+' failed');if(f)process.exit(1);
