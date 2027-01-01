# The new art. Every troop, summon and boss: three views that draw, and a real fight without errors. Ken stays as he was.
# python3 tools/make_test.py first. "python3 tests/browser/newart.py sheet" also saves newart.png: everybody from the side, the front and the back
import sys,os,base64;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,x if not c else '',flush=True)
SHEET="""()=>{const L=Object.keys(E.C).filter(k=>E.C[k].k=='unit'&&SP[k]&&!E.C[k].squad),S=100,W=S*3+6,H=S*1.12+18,cols=7,c=document.createElement('canvas');c.width=W*cols;c.height=H*Math.ceil(L.length/cols);const x=c.getContext('2d'),keep=g,was=NL;
 L.forEach((k,i)=>{const X=i%cols*W,Y=Math.floor(i/cols)*H;x.setTransform(1,0,0,1,0,0);x.fillStyle=(i+Math.floor(i/cols))%2?'#8f95bd':'#a4a9cc';x.fillRect(X,Y,W,H);for(const v of [0,1,2]){x.save();x.setTransform(S/70,0,0,S/70,X+S*(v+.5)+3,Y+S*.72);g=x;NL=1;try{NA.still(k,v==1?1:0,v,.4)}finally{NL=was;g=keep}x.restore()}x.setTransform(1,0,0,1,0,0);x.fillStyle='#1d0f2a';x.font='bold 13px sans-serif';x.textAlign='center';x.fillText(E.C[k].name,X+W/2,Y+H-5)});return c.toDataURL()}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'] if os.geteuid()==0 else []);er=[]
    g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900)
    r=g.evaluate("""()=>{const L=Object.keys(E.C).filter(k=>E.C[k].k=='unit'&&SP[k]),bad=[];for(const k of L)for(const v of [0,1,2])try{const q=NA.parts(k,0,v,0);if(!q.L.length||!q.L.some(z=>z[1].length))bad.push(k+v+' empty');if(!isFinite(q.P.sh[0]+q.P.hy))bad.push(k+v+' joints')}catch(e){bad.push(k+v+' '+e.message)}return[L.length,bad]}""")
    ok(f'{r[0]} bodies draw from three sides',not r[1],r[1][:8])
    r=g.evaluate("""()=>['ken','kengreat','kenmad'].filter(k=>{const f=q=>{const c=document.createElement('canvas');c.width=c.height=160;const keep=g;g=c.getContext('2d');g.translate(80,100);try{q()}finally{g=keep}return c.toDataURL()};return f(()=>SP[k](TEAM[0],.3))!=f(()=>NA.icon(k,0,.3))})""")
    ok('Ken is drawn the old way',not r,r)
    if 'sheet' in sys.argv:open('newart.png','wb').write(base64.b64decode(g.evaluate(SHEET).split(',')[1]))
    g.evaluate("()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.stage='map';__t.go()}");g.wait_for_timeout(300);g.evaluate("()=>__t.fight()");g.wait_for_timeout(5000)
    L=g.evaluate("()=>Object.keys(E.C).filter(k=>E.C[k].k!='spell'&&SP[k])")
    g.evaluate("""()=>{const B=__t.B;B.sides.forEach(S=>{S.ai=false;S.nectar=0});B.ents=B.ents.filter(e=>e.kind=='tower');for(const e of B.ents)e.hp=e.max=1e7;B.limit=1e5;window.put_=(s,id,x,y,evo)=>{const k=E.stat({...E.entry(id),...(evo?{evo:1}:{})}),L=(s?E.layoutFoe:E.layout)(k,x,y);for(const u of L){u.wait=u.deploy=.4;u.hp=u.max=Math.max(60,Math.round(u.max*.25))}B.ents.push(...L)}}""")
    for i in range(0,len(L),8):
        g.evaluate("L=>{L.forEach((k,i)=>put_(i%2,k,i<4?70:290,i%2?255-(i>>2)*20:395+(i>>2)*20,i%3==0));put_(0,'knight',70,430);put_(1,'wizard',290,210)}",L[i:i+8]);g.wait_for_timeout(2600);g.evaluate("()=>{__t.B.over=null;__t.B.ents=__t.B.ents.filter(e=>e.kind=='tower'||Math.random()<.3)}")
    ok(f'{len(L)} troops and buildings fight without errors',not er,er[:4])
    s=g.evaluate("()=>NA.stats()");ok('the pictures fit in memory',s['mb']<200,s)
print('ALL PASS' if not bad else f'{bad} FAILED');sys.exit(bad)
