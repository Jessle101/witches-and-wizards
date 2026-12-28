# Bots in lobbies: bots.py <open|battle|std|boss|endless> [leave]. One player (open: two) and bots play a whole match, on a phone 4x slower than this machine.
# leave = the host closes the game after the first duel, and the match has to go on without them. Battles against the computer are decided by the test.
import os,sys
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'race.py')).read()
KIND=sys.argv[1];LEAVE='leave' in sys.argv;N=2 if KIND=='open' or LEAVE else 1;sys.argv=['x',str(N),'endless' if KIND=='open' else KIND];exec(_s[:_s.index('with sync_playwright')]);import re
ASKED=[]
def rest2(r,name):
    f=r.request.url.split('/')[-1]
    if f=='mx_bots' and r.request.method!='OPTIONS':
        b=json.loads(r.request.post_data);ASKED.append(b);L=[dict(name=n,pic='3',flair='winner') for n in ['Real Ann','Real Bob','Real Cy'] if n not in b['p_skip']][:b['p_n']];return r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*'},json=L)
    if f=='mx_player' and r.request.method!='OPTIONS' and not json.loads(r.request.post_data)['p_name'].startswith(('Player','Real')):return r.fulfill(status=200,headers={'Access-Control-Allow-Origin':'*'},json=None)
    return rest(r,name)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-background-timer-throttling','--disable-renderer-backgrounding']);er=[];P=[]
    for i in range(N):
        c=b.new_context(viewport={'width':390,'height':760});g=c.new_page();g.on('pageerror',lambda x,i=i:er.append(f'{i} '+(x.stack or str(x))[:420]));g.on('console',lambda m,i=i:'multiplayer' in m.text and er.append(m.text[:400]));fonts(g);g.route_web_socket(lambda u:'realtime' in u,serve);g.add_init_script(FAST);g.route('**/rest/v1/**',(lambda i:lambda r:rest2(r,f'Player {i}'))(i));g.add_init_script("localStorage.setItem('witches-and-wizards-account',JSON.stringify({user:{id:'x%d',name:'Player %d',at:'t',rt:'r',exp:9e12,rev:0,sum:''}}))"%(i,i));g.goto((R/'test.html').as_uri());P.append(g)
    P[0].wait_for_timeout(700);J=lambda g,s:g.evaluate('()=>{const R=__t.MP.R;'+s+'}')
    def until(f,s):
        t=time.time()
        while time.time()-t<s:
            if f():return True
            P[-1].wait_for_timeout(150)
        return False
    for g in P:g.locator('#multi').click();g.locator('#cas').click()
    P[0].screenshot(path='/tmp/b_menu.png')
    if KIND=='open':
        for g in P:g.locator('#opn').click()
        ok('both in one lobby',until(lambda:all(J(g,'return R?.players.length==2') for g in P),30),[J(g,'return R&&[R.code,R.players.length]') for g in P]);H=next((g for g in P if J(g,'return R&&R.host==__t.MP.ME')),P[0]);O=[g for g in P if g is not H][0]
        ok('about 5 minutes on the clock',re.match(r'[45]:\d\d',P[1].locator('#mpk').inner_text()),[g.locator('#mpk').inner_text() for g in P]);P[0].screenshot(path='/tmp/b_open.png');J(H,'R.at=Date.now()+25e3;R.v++');H.wait_for_timeout(1500);P=[H,O]
    else:
        P[0].locator('#new').click();ok('lobby',until(lambda:J(P[0],'return !!R'),10));code=J(P[0],'return R.code')
        if KIND!='battle':P[0].locator(f'[data-m="{KIND}"]').click()
        P[0].wait_for_timeout(700)
        for g in P[1:]:g.locator('#cd').fill(code);g.locator('#jn').click()
        until(lambda:J(P[0],f'return R.players.length=={N}'),15)
        for k in range(8):P[0].locator('#addbot').click();until(lambda:J(P[0],f'return R.players.length=={N+1+k}'),30)
        P[0].wait_for_timeout(400);ok('8 bots and not one more',J(P[0],f'return R.players.length=={N+8}') and P[0].locator('#addbot').is_disabled());P[0].locator('#addbot').scroll_into_view_if_needed();P[0].screenshot(path='/tmp/b_lobby.png');P[0].locator('#go').click()
    names=lambda:J(P[-1],'return R.players.map(p=>p.name)')
    ok('the match starts',until(lambda:all(J(g,"return R?.phase=='build'") for g in P),40));ok('nobody twice, real names first',len({x.lower() for x in names()})==len(names())==(10 if KIND=='open' else N+8) and 'Real Ann' in names(),names());ok('everyone sees the same bots',all(J(g,'return JSON.stringify(R.players.map(p=>[p.id,p.name,p.bot,p.pic]))')==J(P[0],'return JSON.stringify(R.players.map(p=>[p.id,p.name,p.bot,p.pic]))') for g in P))
    for g in P:
        g.context.new_cdp_session(g).send('Emulation.setCPUThrottlingRate',{'rate':4});g.evaluate("()=>{window.__slow=[];new PerformanceObserver(L=>{for(const e of L.getEntries())if(!__t.live)__slow.push(Math.round(e.duration))}).observe({entryTypes:['longtask']})}");g.evaluate(BOT)
        if KIND=='battle':g.evaluate(_l:=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lobby.py')).read().split('BOT="""')[1].split('"""')[0])
    last='';t=time.time();left=False;size=0
    while time.time()-t<1100:
        g=P[-1];S=J(g,"return R&&[R.phase,R.leg,R.round,R.players.map(p=>p.left?'x':p.lives).join(''),R.players.filter(p=>p.kit).length]");size=max(size,J(g,'return JSON.stringify(R||0).length'))
        if S and str(S)!=last:last=str(S);S[0]!='build' and print('   ',round(time.time()-t),S,flush=True)
        if S and S[0]=='build' and S[4]>3:g.screenshot(path='/tmp/b_wait.png')
        if LEAVE and not left and S and S[0]=='rest':left=True;P[0].context.close();P=P[1:];print('    host left')
        if all(J(g,"return !R||R.phase=='over'") for g in P):break
        P[-1].wait_for_timeout(300)
    F=[J(g,'return R&&[R.phase,R.win,R.order.length,R.players.map(p=>[p.bot,p.wins,p.lives,p.left])]') for g in P];ok('the match ends the same for everyone',all(f==F[0] and f and f[0]=='over' for f in F),F[:1]);P[-1].wait_for_timeout(900);P[-1].screenshot(path='/tmp/b_over.png')
    ok('bots that were not lost on the way',F[0] and not any(q[0] and q[3] for q in F[0][3]));print('    slowest moments outside battles, ms:',[sorted(g.evaluate('__slow'))[-6:] for g in P],'largest message, bytes:',size)
    print(er[:4],len(bad),'failed');sys.exit(bool(bad or er))
