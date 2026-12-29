# The game inside mystix.games: Play as your account, Play as Guest, new tokens, logging out, and saves that never mix
import sys,os,json,base64,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=[];GAME='https://jessle101.github.io/witches-and-wizards/';DB={};calls=[];KEY='witches-and-wizards-2'
def ok(n,c,x=''):
    print('ok' if c else 'FAILED',n,x if not c else '');c or bad.append(n)
def tok(i,n=0):
    e=lambda o:base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=');return e({'a':1})+'.'+e({'sub':i,'n':n})+'.x'
A,B='11111111-1111-4111-8111-111111111111','22222222-2222-4222-8222-222222222222';dead=set()
def rest(rt):
    q=rt.request
    if q.method=='OPTIONS':return rt.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*,authorization,apikey,content-type'})
    t=(q.headers.get('authorization') or '').replace('Bearer ','');f=q.url.split('/')[-1];b=json.loads(q.post_data or '{}');calls.append(f if 'rpc' in q.url else q.url);H={'Access-Control-Allow-Origin':'*'}
    if t in dead or not t:return rt.fulfill(status=401,headers=H,json={})
    i=json.loads(base64.urlsafe_b64decode(t.split('.')[1]+'=='))['sub'];z=DB.setdefault(i,{'data':None,'rev':0})
    if f=='ww_load':return rt.fulfill(headers=H,json={'name':{A:'Ann',B:'Ben'}[i],'rev':z['rev'],'data':None if b['p_rev']==z['rev'] else z['data']})
    if f=='ww_save':
        if b['p_rev']!=z['rev']:return rt.fulfill(headers=H,json=-1)
        z['rev']+=1;z['data']=b['p_data'];return rt.fulfill(headers=H,json=z['rev'])
    rt.fulfill(status=404,headers=H,json={})
PAGE="""<body style="margin:0"><script>window.who=null;window.log=[];addEventListener('message',e=>{if(e.origin!='https://jessle101.github.io')return;log.push(e.data.t);if(who&&(e.data.t=='mystix-ready'||e.data.t=='mystix-token'))e.source.postMessage(e.data.t=='mystix-token'?next||who:who,'https://jessle101.github.io')});window.next=null;
window.play=w=>{who=w;document.querySelector('iframe')?.remove();const f=document.createElement('iframe');f.src='%s?site=1';f.style='width:390px;height:740px;border:0';document.body.append(f)}</script>"""%GAME
html=(R/'test.html').read_text()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');c=b.new_context(viewport={'width':390,'height':760});g=c.new_page();er=[];g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g)
    c.route('https://mystix.games/**',lambda r:r.fulfill(content_type='text/html',body=PAGE));c.route(GAME+'**',lambda r:r.fulfill(content_type='text/html',body=html) if '.json' not in r.request.url else r.fulfill(status=404));c.route('https://swqddtrgnvhjjuehucfh.supabase.co/**',rest)
    g.goto('https://mystix.games/x');now=lambda s=3600:int(time.time())+s
    def play(w,ms=1500):
        g.evaluate("w=>play(w)",w);g.wait_for_timeout(ms);return [f for f in g.frames if f.url.startswith(GAME)][-1]
    log=lambda i,n=0,s=3600:{'t':'mystix-login','name':{A:'Ann',B:'Ben'}[i],'token':tok(i,n),'exp':now(s)}
    coins=lambda f:f.evaluate("__t.run?.coins??null");put=lambda f,n:f.evaluate("n=>{const r=__t.run=E.newRun('squire','apprentice');E.pickDeck(r,0);r.queue=[];r.stage='map';r.coins=n;__t.save()}",n)
    f=play({'t':'mystix-guest'});ok('guest starts at the menu',f.locator('#set').count()==1);ok('guest can register',f.locator('#reg,#lin').count()==2 and 'Guest' in f.locator('.corner').inner_text());
    for q in ['#std','#bos','#end']:
        f.evaluate("__t.MP.hub()");f.locator('#com').click();f.locator(q).click();f.wait_for_selector('#ask.need');ok('guest is stopped at '+q,f.locator('#ask.need p').inner_text()=='You need to be logged in to play Competitive Multiplayer. Guests can play Casual.' and f.evaluate("!__t.MP.R"));f.locator('#ask .sup' if q=='#std' else '#ask [data-yes]' if q=='#bos' else '#ask [data-no]').click();g.wait_for_timeout(150)
    ok('the site is asked to log in',[x for x in g.evaluate('log') if 'sign' in x]==['mystix-signup','mystix-signin'],g.evaluate('log'));put(f,11);g.wait_for_timeout(4600);ok('guest never reaches the server',not calls,calls)
    f=play(log(A));ok('account starts without the guest run',coins(f) is None,coins(f));ok('shows the name, no log out',f.locator('#lout,#lin,#reg').count()==0 and 'Ann' in f.locator('.corner').inner_text());put(f,22);g.wait_for_timeout(4800);ok('account saves online',DB[A]['data'] and json.loads(DB[A]['data'])['run']['coins']==22)
    f=play({'t':'mystix-guest'});ok('guest run is untouched',coins(f)==11,coins(f));f=play(log(B));ok('another account is separate',coins(f) is None);put(f,33);g.wait_for_timeout(4800)
    # played elsewhere meanwhile: the newer online save arrives
    d=json.loads(DB[A]['data']);d['run']['coins']=44;DB[A]['data']=json.dumps(d,separators=(',',':'));DB[A]['rev']+=1
    f=play(log(A));ok('newest online save loads by itself',coins(f)==44 and f.locator('#ask').count()==0,coins(f));ok('the other account keeps its own',json.loads(DB[B]['data'])['run']['coins']==33)
    # a token that ends, and one the server refuses
    g.evaluate("n=>{next=n}",log(A,1));dead.add(tok(A,0));put(f,55);g.wait_for_timeout(5200);ok('asks for a new token and saves',json.loads(DB[A]['data'])['run']['coins']==55 and 'mystix-token' in g.evaluate('log'))
    # messages from anyone else are ignored
    f.evaluate("()=>window.dispatchEvent(new MessageEvent('message',{data:{t:'mystix-out'},origin:'https://evil.example',source:window.parent}))");put(f,66)
    g.evaluate("document.querySelector('iframe').contentWindow.postMessage({t:'mystix-out'},'https://jessle101.github.io')");g.wait_for_timeout(900);ok('logging out saves once more',json.loads(DB[A]['data'])['run']['coins']==66);n=len([x for x in calls if x!='mx_player']);put(f,77);g.wait_for_timeout(4600);ok('then stops',len([x for x in calls if x!='mx_player'])==n,calls)
    st=f.evaluate("JSON.stringify(localStorage)");ok('no token is stored',tok(A,1) not in st and tok(A) not in st);ok('never refreshes or logs out',not any('auth' in x for x in calls),calls)
    f=play(None,6200);ok('no answer: guest',coins(f)==11,coins(f))
    # outside the site nothing changes
    g.goto(GAME+'?site=1');g.evaluate('sessionStorage.clear()');g.reload();g.wait_for_timeout(1000);ok('not in a frame: login screen',g.locator('#gp').count()==1)
    g.evaluate("__t.MP.hub()");g.locator('#com').click();g.locator('#std').click();g.wait_for_timeout(300);g.screenshot(path='/tmp/need.png');g.locator('#ask .sup').click();g.wait_for_timeout(300);ok('sign up opens',g.locator('#nm').count()==1)
    g.evaluate("__t.MP.hub()");g.locator('#com').click();g.locator('#std').click();g.locator('#ask [data-yes]').click();g.wait_for_timeout(300);ok('login opens',g.locator('#em').count()==1 and g.locator('#p2').count()==0)
    print(er,len(bad),'failed');sys.exit(bool(bad or er))
