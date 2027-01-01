// v135: what a chest can hold has a name and a picture, and an opened chest opens again. node tests/t135.js [index.html]
const fs=require('fs'),H=fs.readFileSync(process.argv[2]||'index.html','utf8');const E=new Function(H.split('<script id="engine">')[1].split('</script>')[0]+';return E')();
let n=0,bad=0;const ok=(t,c,x='')=>{n++;if(!c){bad++;console.log('FAIL',t,x)}};
// every kind of reward: what the chests roll, what the rare visitors leave, and the bonuses
const K=new Set(['commander','mystic','artifact1','rune']);for(const c of Object.values(E.CHEST)){for(const f of ['pack','bonus','card','rune','grimoire'])for(const [k] of c[f]||[])if(k)K.add(k);if(c.extra)K.add(c.extra)}
const res=()=>({t:60,ents:['l','r','k'].map(at=>({s:0,at,kind:'tower',hp:80,max:100})),had:[3,3],over:{how:''},sides:[{used:{},kills:20}]});
for(const g of Object.keys(E.GUESTS))for(let i=0;i<20;i++){const r=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.at=3;r.nope=['knight','giant','zap','archers','wizard','witch'].filter(k=>!r.own.some(e=>e.id==k));E.meetGuest(r,g);E.winRound(r,res());for(const k of E.inside(r.chest))K.add(k)}
ok("The Collector's Cards are among them",K.has('stash'));
// the lines of the chest screen that name and draw them, run as they are
const line=a=>H.split('\n').find(l=>l.startsWith(a))||'',more=line('for(const k in E.ITEM)SHORT'),[PIC,SHORT]=new Function('E',line('const PIC=')+line('const SHORT=')+more+'\nreturn[PIC,SHORT]')(E);
for(const k of [...K,...Object.keys(E.ITEM)])ok('a name: '+k,!!SHORT[k]&&!/undefined/.test(SHORT[k]));
const art=H.split('<script id="engine">')[1].split('</script>').slice(1).join('');
const drawn=k=>new RegExp(`(^|[\\s,{])${k}\\((T|t|)[^)]*\\)\\{|SP\\.${k}=|[\\s,{]${k}:(page|\\()`,'m').test(art);
for(const k of K)ok('a picture: '+k,drawn(PIC[k]||k));
ok('a missing picture does not stop a screen',/A\.icon=\(id,team,t\)=>\{if\(!SP\[id\]\)return/.test(H));
ok('an opened chest finds its place before it shows what is in it',/if\(c\.open\)\{[^}]*scene\(0\);spoils\(false\)\}/.test(H)&&/from=CS\.at\|\|\[/.test(H));
console.log(n+' tests, '+bad+' failed');process.exit(bad?1:0);
