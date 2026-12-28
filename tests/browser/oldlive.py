# A save made in an older build (argv 1: its index.html), opened in this one: the run, the cards and the Library must survive
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
import functools,http.server,threading,tempfile,shutil
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,'' if c else str(x)[:300])
d=tempfile.mkdtemp();old=open(sys.argv[1],encoding='utf8').read();T=open(R/'test.html',encoding='utf8').read()
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory=d);H.log_message=lambda *a:0;s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=s.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{s.server_port}/index.html'
E="const E=new Function(document.getElementById('engine').textContent+';return E')();"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');x=b.new_context(viewport={'width':390,'height':760},service_workers='block');er=[]
    for cls in ('magistra','merchant','necromancer','barry'):
        open(d+'/index.html','w',encoding='utf8').write(old);g=x.new_page();fonts(g);g.goto(U);g.wait_for_timeout(700)
        k=g.evaluate("c=>{"+E+"const r=E.newRun(c);E.pickDeck(r,0);r.queue=[];r.coins=77;r.own[0].buff=20;r.own[1].evo=1;r.at=2;for(const a of Object.keys(E.GEMS).slice(0,6))try{E.gainArt(r,a)}catch{}const K='witches-and-wizards-2',S=JSON.parse(localStorage.getItem(K)||'{}');S.run=r;localStorage.setItem(K,JSON.stringify(S));return [Object.keys(S).join(),r.own.map(e=>e.id).join(),r.arts.length]}",cls);g.close()
        open(d+'/index.html','w',encoding='utf8').write(T);g=x.new_page();g.on('pageerror',lambda e:er.append(str(e)[:200]));fonts(g);g.goto(U);g.wait_for_timeout(900)
        n=g.evaluate("()=>{const r=__t.run;return r&&[r.own.map(e=>e.id).join(),r.arts.length,r.coins,E.pct(r.own[0])>=20]}");ok(cls+' run survives',n and n[0]==k[1] and n[1]==k[2] and n[2]==77 and n[3],[k,n])
        g.evaluate("__t.go()");g.wait_for_timeout(300);g.evaluate("__t.collection()");g.wait_for_timeout(300);ok(cls+' opens','Average Mana Cost' in g.inner_text('#app'),g.evaluate("[__t.run.stage,document.getElementById('app').innerText.slice(0,200)]"));g.close()
    ok('no errors',not er,er);b.close()
print('failed',bad);sys.exit(bad>0)
