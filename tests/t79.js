// v79: Mystic bonuses, free Commanders in every chest, class order (Gold Mine is in t51)
const fs=require('fs');const E=new Function(fs.readFileSync('index.html','utf8').split('<script id="engine">')[1].split('</script>')[0]+';return E')();
let n=0,f=0;const ok=(t,c,x='')=>{n++;if(!c)f++;console.log(c?'ok  ':'FAIL',t,c?'':JSON.stringify(x))};
const mk=(cls='squire')=>{const r=E.newRun(cls);E.pickDeck(r,0);r.queue=[];return r};
const B={over:{win:true,how:'x'},t:90,ents:[],sides:[{used:{}}]};
const win=(r,late)=>{E.winRound(r,late?{...B,over:{win:true,late:1}}:B);return r.chest};
ok('odds',Math.abs(E.MYSTERY.regular-.04)<1e-9&&Math.abs(E.MYSTERY.pristine-.8)<1e-9&&E.MYSTERY.supernova==4&&Math.abs(E.COMMANDER.regular-.8)<1e-9&&E.COMMANDER.pristine==4&&Math.abs(E.COMMANDER.supernova-100/6)<1e-9);
// ten times the luck, so that rare things can be counted
{const N={},M={},C={},base=mk();let bad=0,kinds={};for(let i=0;i<45000;i++){const r={...base,arts:[],cmds:[...base.cmds],luck:10,at:i%2?0:2,stats:{},hp:{l:1,r:1,k:1}},c=win(r),k=c.kind;N[k]=(N[k]||0)+1;if(c.mystic){M[k]=(M[k]||0)+1;kinds[c.mystic]=1;if(c.bonus||E.inside(c).includes('commander')||E.inside(c).at(-1)!='mystic')bad++}else if(E.inside(c).includes('commander'))C[k]=(C[k]||0)+1}
 const near=(a,b)=>Math.abs(a-b)<b*.25+.25;for(const k of ['regular','pristine','supernova']){if(N[k]>800){ok(k+' mystic rate x10',near(100*(M[k]||0)/N[k],E.MYSTERY[k]*15),[k,N[k],M[k]]);ok(k+' commander rate x10',near(100*(C[k]||0)/N[k],Math.min(100,E.COMMANDER[k]*10)*(1-E.MYSTERY[k]*.15)),[k,N[k],C[k]])}}
 ok('a Mystic item is the only bonus',!bad,bad);ok('the older four and the v126 ones can turn up',Object.keys(kinds).length>=9&&Object.keys(kinds).filter(k=>/^[ga]:/.test(k)).length==4,kinds)}
{let N=0,c=0,m=0;const base=mk();for(let i=0;i<45000;i++){const q=win({...base,arts:[],cmds:[...base.cmds],luck:4,at:0,stats:{},hp:{l:1,r:1,k:1}});if(q.kind!='regular')continue;N++;q.mystic?m++:c+=E.inside(q).includes('commander')}ok('regular commander rate x4',Math.abs(100*c/N-3.2)<.9,[N,c]);ok('regular mystic rate x4',m>0&&100*m/N<.7,[N,m])}
{let c=0;const base=mk();for(let i=0;i<3000;i++){const r={...base,arts:[],cmds:[...base.cmds],luck:1e4,at:0,stats:{},hp:{l:1,r:1,k:1}};const q=win(r,1);c+=!!q.mystic||E.inside(q).includes('commander')}ok('a Satchel holds neither',!c,c)}
const open=(x,set)=>{const r=mk();set?.(r);win(r);r.chest={kind:'regular',boss:0,open:0,coins:10,pack:null,bonus:null,more:[],mystic:x};E.openChest(r);E.emptyChest(r);r.queue=r.queue.filter(q=>q.p=='mystic');E.choose(r);return r};
for(const k of ['oneonly','galore']){const r=open('g:'+k);ok(k+' is offered',r.queue[0].t=='pick'&&r.queue[0].opts[0]==k&&E.canPick(r,r.queue[0],0),r.queue);E.choose(r,0);ok(k+' works',k=='galore'?r.galore==1&&r.coins==-100:!!(r.only||r.onlyGone),[r.only,r.coins])}
{const r=open('a:flightschool',r=>{for(const k of ['oak','vane','quiver','spade','maw'])if(E.GEMS[k])r.arts.push({k});});ok('Flight School is offered',r.queue[0].t=='find'&&r.queue[0].k=='flightschool');E.choose(r,'take');ok('taking it works like buying it',r.arts.length==1&&r.arts[0].k=='flightschool'&&r.artsGone.length>=4&&r.own.length>8,r.arts)}
{const r=open('a:flightschool',r=>r.arts.push({k:'oak'})),c=r.coins;E.choose(r,'sell');ok('or it sells for 100',r.coins==c+100&&r.arts.length==1&&!r.queue.length)}
{const r=mk();r.arts=[{k:'flightschool'}];r.galore=1;r.onlyGone=1;ok('nothing left but The Wish',E.mysteries(r).every(k=>k=='g:gr_wish'||/^[npr]:|^t:adapt$/.test(k)),E.mysteries(r))}
{const r=mk();win(r);r.chest.mystic='a:flightschool';const z=JSON.parse(JSON.stringify(r));E.openChest(z);E.emptyChest(z);ok('survives a save',z.queue.some(q=>q.p=='mystic'&&q.x=='a:flightschool'))}
{const K=Object.keys(E.CLASSES);ok('class order',K.length==20&&K.slice(0,3).join()=='squire,magistra,merchant'&&K.slice(-3).join()=='kensgrasp,cheapskate,reunion',K)}
console.log(n+' tests, '+f+' failed');
