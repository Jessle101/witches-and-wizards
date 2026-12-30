# Whole multiplayer matches: lobby.py <players> [deck: build|random|same] [quick]. The realtime service is played by a small stand-in here
# (Supabase's realtime protocol), because this machine cannot open websockets. The clock runs 3x as fast.
import sys,os,json,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
N=int(sys.argv[1]);DECK=sys.argv[2] if len(sys.argv)>2 else 'random';QUICK='quick' in sys.argv;bad=[];tops={};seq=[0]
def ok(n,c,x=''):
    print('ok' if c else 'FAILED',n,x);c or bad.append(n)
def serve(ws):
    mine={}
    def out(w,t,e,p,ref=None):
        try:w.send(json.dumps(dict(topic=t,event=e,payload=p,ref=ref)))
        except Exception:pass
    def leave(t):
        k=mine.pop(t,None);z=tops.get(t,{}).pop(ws,None)
        if z and z[1]:[out(w,t,'presence_diff',{'joins':{},'leaves':{z[0]:{'metas':[z[1]]}}}) for w in tops[t]]
    def hear(m):
        m=json.loads(m);t,e,p=m['topic'],m['event'],m['payload'];r=m.get('ref')
        if e=='phx_join':
            tops.setdefault(t,{})[ws]=[p['config']['presence']['key'],None];mine[t]=1;out(ws,t,'phx_reply',{'status':'ok','response':{}},r);out(ws,t,'presence_state',{z[0]:{'metas':[z[1]]} for z in tops[t].values() if z[1]})
        elif e=='presence':
            seq[0]+=1;z=tops[t][ws];z[1]={**p['payload'],'phx_ref':str(seq[0])};[out(w,t,'presence_diff',{'joins':{z[0]:{'metas':[z[1]]}},'leaves':{}}) for w in tops[t]]
        elif e=='broadcast':[out(w,t,'broadcast',p) for w in list(tops.get(t,{})) if w is not ws]
        elif e=='phx_leave':leave(t)
        elif t=='phoenix':out(ws,t,'phx_reply',{'status':'ok','response':{}},r)
    ws.on_message(hear);ws.on_close(lambda *a:[leave(t) for t in list(mine)])
ROOMS={};LOOK={'Player 0':('5','dev winner'),'Player 1':('data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==','p2'),'Player 2':('','collector')}
def rest(r,name):
    f=r.request.url.split('/')[-1];b=json.loads(r.request.post_data or '{}');H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*'}
    if r.request.method=='OPTIONS':return r.fulfill(status=204,headers=H)
    if f=='mx_here':ROOMS[name]=b['p_room'];return r.fulfill(status=200,headers=H,json='ok')
    if f=='mx_player':
        n=b['p_name'];room=b.get('p_room');z=LOOK.get(n,('',''));return r.fulfill(status=200,headers=H,json=None if room and ROOMS.get(n)!=room else dict(name=n,pic=z[0],flair=z[1]))
    return r.abort()
FAST="(()=>{const d=Date.now.bind(Date),z=d();Date.now=()=>z+(d()-z)*3})()"
BOT="""setInterval(()=>{const M=__t.MP,scr=document.getElementById('scr');if(M.on&&!M.watching){const B=__t.B;if(!B?.over)for(let i=0;i<4;i++)if(Math.random()<.5&&M.play(B,0,Math.random()*4|0,40+Math.random()*280,[350,420,120][Math.random()*3|0]))break;return}
 const R=M.R,r=__t.run;if(R?.phase=='build'){const v=q=>[...scr.querySelectorAll(q)].filter(x=>!x.disabled&&x.offsetParent);if(document.getElementById('rnd')&&document.getElementById('go')?.disabled)return document.getElementById('rnd').click();if(scr.classList.contains('waiting'))return;const g=v('.go');const o=v('.pick,.opt,.card[data-k]:not(.sel),[data-l],[data-x]');if(!window.t_&&o.length){window.t_=1;return o[Math.random()*o.length|0].click()}window.t_=0;(g[0]||v('.alt:not(#bk)')[0])?.click()}},120)"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-background-timer-throttling','--disable-renderer-backgrounding']);er=[];P=[]
    for i in range(N):
        g=b.new_context(viewport={'width':390,'height':760}).new_page();g.on('pageerror',lambda x,i=i:er.append(f'{i} '+str(x)[:200]));g.on('console',lambda m,i=i:'multiplayer' in m.text and er.append(m.text[:200]));fonts(g);g.route_web_socket(lambda u:'realtime' in u,serve);g.add_init_script(FAST);g.add_init_script("sessionStorage.setItem('ww-in','1')");g.route('**/rest/v1/**',(lambda i:lambda r:rest(r,f'Player {i}'))(i));g.add_init_script("localStorage.setItem('witches-and-wizards-account',JSON.stringify({user:{id:'x%d',name:'Player %d',at:'t',rt:'r',exp:9e12,rev:0,sum:''}}))"%(i,i));g.goto((R/'test.html').as_uri());P.append(g)
    P[0].wait_for_timeout(800);P[0].screenshot(path='/tmp/t0.png');h=P[0].locator('.corner').inner_html();ok('own picture and both flairs in the menu','pfp' in h and '[Mystix Developer]' in h and '[Winner]' in h,h[:300])
    LOOK['Player 0']=('3','dev winner');P[0].locator('#multi').click();P[0].wait_for_timeout(300)
    for g in P:g.evaluate("__t.MP.hub()");g.locator('#cas').click()
    def until(f,s):
        t=time.time()
        while time.time()-t<s:
            if f():return True
            P[0].wait_for_timeout(150)
        return False
    J=lambda g,s:g.evaluate('()=>{const R=__t.MP.R;'+s+'}')
    if QUICK:
        for g in P:g.locator('#rnd').click()
    else:
        P[0].locator('#new').click();P[0].locator('#pri').click();ok('lobby opens',until(lambda:J(P[0],'return !!R'),10));code=J(P[0],'return R.code')
        # rules, by the host's own buttons
        P[0].locator('#more').click();P[0].wait_for_timeout(400)
        P[0].evaluate(f"""()=>{{const t=(k,v)=>{{for(let i=0;i<9&&__t.MP.R.rules[k]!=v;i++)document.querySelector(`[data-r="${{k}}"][data-d="1"]`).click()}};t('max',{N});if('{DECK}'!='build')t('deck','{DECK}')}}""")
        for k in ['time']:P[0].evaluate("()=>{const b=document.querySelector('[data-r=\"time\"][data-d=\"-1\"]');b&&!b.disabled&&b.click()}")
        for g in P[1:]:
            g.locator('#cd').fill(code);g.locator('#jn').click();g.wait_for_timeout(300)
        ok(f'all {N} in the lobby',until(lambda:all(J(g,f'return R?.players.length=={N}') for g in P),20),[J(g,'return R?.players.length') for g in P]);P[0].wait_for_timeout(1500);P[0].screenshot(path=f'/tmp/l{N}.png')
        for g in P:g.evaluate(BOT)
        P[0].locator('#go').click()
    if QUICK:
        for g in P:g.evaluate(BOT)
    ok('match starts',until(lambda:all(J(g,"return R?.phase=='fight'") for g in P),60),[J(g,"return [R?.phase,document.getElementById('scr').className,R?.players.map(p=>!!p.kit)]") for g in P][:2])
    if bad:
        for i,g in enumerate(P[:3]):g.screenshot(path=f'/tmp/stuck{i}.png')
        print([g.evaluate('JSON.stringify((__t.run&&__t.run.queue||[])[0]||0).slice(0,300)') for g in P[:3]]);sys.exit(1)
    P[0].wait_for_timeout(6000);P[0].screenshot(path=f'/tmp/f{N}.png');P[1].screenshot(path=f'/tmp/g{N}.png')
    P[1].wait_for_timeout(2500);h=P[1].locator('#foe').inner_html();ok('the opponent wears what the server says',any(x in h for x in ('[Mystix Developer]','[Collector]','[Prestige 2]')),h[:400]);P[0].screenshot(path=f'/tmp/f{N}.png');P[1].screenshot(path=f'/tmp/g{N}.png');ok('everyone told the server their room',len(set(ROOMS.values()))==1 and len(ROOMS)==N,ROOMS);same=[]
    def sample():
        # the same battle on both sides at the last shared snapshot
        S=[J(g,"const M=__t.MP.M;return M?[M.key,M.snaps.map(s=>[s.n,JSON.stringify([s.b.ents.map(e=>[e.type,e.x,e.y,e.hp]),s.b.sides.map(q=>[q.hp,q.nectar])])])]:null") for g in P];K={}
        for s in S:
            if s:K.setdefault(s[0],[]).append(dict((a,z) for a,z in s[1]))
        for k,L in K.items():
            for q in L[1:]:
                c=[n for n in L[0] if n in q];c=c[:max(1,len(c)-4)]
                if c:same.append(all(L[0][n]==q[n] for n in c))
    t=time.time()
    while time.time()-t<(45+110*max(1,N.bit_length()-(1 if N in(2,4,8) else 0))):
        if all(J(g,"return R?.phase=='over'") for g in P):break
        sample();P[0].wait_for_timeout(2500)
    F=[J(g,'return R&&[R.phase,R.win,R.round,R.players.map(p=>[p.wins,p.lives,p.left])]') for g in P]
    ok('match ends the same for everyone',all(f==F[0] and f and f[0]=='over' for f in F),F[0]);ok('battles identical on every device',len(same)>2 and all(same),f'{sum(same)}/{len(same)}');ok('nobody dropped',F[0] and not any(p[2] for p in F[0][3]))
    P[-1].locator('#bk').click();P[-1].wait_for_timeout(600);ok('leaving works',P[-1].evaluate("__t.mp===null||!__t.MP.R"))
    print(er[:4],len(bad),'failed');sys.exit(bool(bad or er))
