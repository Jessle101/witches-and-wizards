const fs=require('fs');const E=new Function(fs.readFileSync('index.html','utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')();
const r=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.coins=500;const b=E.start(r);b.over={win:true,how:'x'};b.t=30;E.winRound(r,b);E.openChest(r);E.emptyChest(r);r.queue=[];r.coins=300;const f=[];
for(let i=0;i<9;i++){const n=E.rerollCost(r),h=r.coins,ok=E.reroll(r);f.push([n,h-r.coins,ok,Number.isInteger(r.coins)].join('/'))}console.log('fast win, first one free:',f.join('  '));
r.coins=E.rerollCost(r)-1;const h=r.coins;console.log('1 coin short refused',E.reroll(r)===false&&r.coins===h);
r.at=1;const b2=E.start(r);b2.over={win:true,how:'x'};b2.t=170;E.winRound(r,b2);E.openChest(r);E.emptyChest(r);console.log('next shop starts at',E.rerollCost(r));
