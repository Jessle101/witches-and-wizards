# Whole matches of runs: race.py <players> <std|boss|endless> [ranked]. Battles against the computer are decided by the test, duels are really played.
import os,sys
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lobby.py')).read();exec(_s[:_s.index('ROOMS={}')])
MODE=sys.argv[2];RANKED='ranked' in sys.argv;ROOMS={};CALLS=[];REP={}
def rest(r,name):
    f=r.request.url.split('/')[-1];b=json.loads(r.request.post_data or '{}');H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*'};A=lambda j:r.fulfill(status=200,headers=H,json=j)
    if r.request.method=='OPTIONS':return r.fulfill(status=204,headers=H)
    if f=='mx_here':ROOMS[name]=b['p_room'];return A('ok')
    if f=='mx_player':return A(dict(name=b['p_name'],pic='',flair='winner'))
    if f.startswith('mx_rank'):CALLS.append((name,f,b))
    if f=='mx_rank_of':return A(dict(medals=250,std=[1,2],boss=[0,0],endless=[0,0]))
    if f=='mx_rank_join':return A(dict(state='ok',medals=250))
    if f=='mx_rank_report':
        REP[name]=b['p_order'];return A(dict(state='done',medals=265,change=15) if len(REP)==N else dict(state='wait'))
    return r.abort()
FAST=_s[_s.index('FAST="')+6:].split('"\n')[0]
BOT="""window.__lose=0;window.__seen={};setInterval(()=>{const M=__t.MP,scr=document.getElementById('scr'),R=M.R,B=__t.B;if(!R)return;const q=document.querySelector('#ask .go');if(q&&!/Leave/.test(q.textContent))return q.click();
 if(M.on){if(!M.watching&&!B?.over)for(let i=0;i<4;i++)if(Math.random()<.5&&M.play(B,0,Math.random()*4|0,40+Math.random()*280,[350,420,120][Math.random()*3|0]))break;return}
 if(__t.live){if(B&&!B.over&&B.t>.4){const L=window.__lose>0;if(L)window.__lose--;B.over={win:!L,how:L?'Your Main Castle fell':'You broke their Main Castle'};B.t=60}return}
 if(R.phase!='build'||/waiting|bench/.test(scr.className))return;const h=scr.querySelector('h2')?.textContent;if(h)__seen[h]=1;
 const v=s=>[...scr.querySelectorAll(s)].filter(x=>!x.disabled&&(x.offsetParent||x.offsetWidth)&&!/bk|quit/.test(x.id)),any=L=>L[Math.random()*L.length|0];
 const g=v('.go'),o=v('button:not(.go)');if(g.length&&Math.random()<.6)return any(g).click();if(o.length&&Math.random()<.8)return any(o).click();scr.click();v('canvas').slice(0,2).forEach(c=>c.click())},70)"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-background-timer-throttling','--disable-renderer-backgrounding']);er=[];P=[]
    for i in range(N):
        g=b.new_context(viewport={'width':390,'height':760}).new_page();g.on('pageerror',lambda x,i=i:er.append(f'{i} '+(x.stack or str(x))[:420]));g.on('console',lambda m,i=i:'multiplayer' in m.text and er.append(m.text[:200]));fonts(g);g.route_web_socket(lambda u:'realtime' in u,serve);g.add_init_script(FAST);g.route('**/rest/v1/**',(lambda i:lambda r:rest(r,f'Player {i}'))(i));g.add_init_script("localStorage.setItem('witches-and-wizards-account',JSON.stringify({user:{id:'x%d',name:'Player %d',at:'t',rt:'r',exp:9e12,rev:0,sum:''}}))"%(i,i));g.goto((R/'test.html').as_uri());P.append(g)
    P[0].wait_for_timeout(700)
    J=lambda g,s:g.evaluate('()=>{const R=__t.MP.R;'+s+'}')
    def until(f,s):
        t=time.time()
        while time.time()-t<s:
            if f():return True
            P[0].wait_for_timeout(150)
        return False
    kept=[g.evaluate("JSON.stringify([__t.run,[...__t.seen].length])") for g in P]
    if RANKED:
        for g in P:g.locator('#multi').click();g.locator('#com').click();g.wait_for_timeout(300)
        P[0].screenshot(path='/tmp/r_com.png')
        for g in P:g.locator({'std':'#std','boss':'#bos','endless':'#end'}[MODE]).click()
    else:
        for g in P:g.locator('#multi').click();g.locator('#cas').click()
        P[0].locator('#new').click();ok('lobby',until(lambda:J(P[0],'return !!R'),10));code=J(P[0],'return R.code');P[0].locator(f'[data-m="{MODE}"]').click();P[0].locator('#more').click();P[0].wait_for_timeout(200)
        P[0].evaluate("()=>{const t=(k,v)=>{for(let i=0;i<9&&__t.MP.R.rules[k]!=v;i++)document.querySelector(`[data-r=\"${k}\"][data-d=\"1\"]`)?.click()};t('max',%d);t('cls','%s');t('perk','%s');t('purse',25);document.querySelector('[data-r=\"time\"][data-d=\"-1\"]')?.click()}"%(N,'same' if MODE=='endless' else 'own','champ' if MODE=='endless' else 'tower'))
        for g in P[1:]:g.locator('#cd').fill(code);g.locator('#jn').click();g.wait_for_timeout(300)
        ok('all in',until(lambda:all(J(g,f'return R?.players.length=={N}') for g in P),20));P[0].wait_for_timeout(500);P[0].screenshot(path=f'/tmp/r_lobby_{MODE}.png');P[0].locator('#go').click()
    ok('the match starts',until(lambda:all(J(g,"return R?.phase=='build'&&!!R.setup") for g in P),130 if RANKED else 20),[J(g,'return R&&[R.phase,R.players.length]') for g in P]);P[0].wait_for_timeout(900);P[0].screenshot(path=f'/tmp/r_a_{MODE}.png')
    if bad:
        for g in P:print(g.evaluate("document.getElementById('scr').innerText.slice(0,300)"),er[:3]);
        print({k:len(v) for k,v in tops.items()});sys.exit(1)
    print('   setup',J(P[0],'return JSON.stringify([R.setup.mode,R.setup.cls,R.setup.perk,R.rules.fmt,R.leg])'))
    for g in P:g.evaluate(BOT)
    if MODE!='endless':P[0].evaluate('window.__lose=1')
    got={};t=time.time();lim=900;snap=0
    while time.time()-t<lim:
        S=J(P[0],"return R&&[R.phase,R.leg,R.round,R.players.map(p=>[p.lives,p.falls,p.wins,p.left])]")
        if S and str(S)!=str(got.get('last')):got['last']=S;print('   ',round(time.time()-t),S)
        if S and S[0]=='fight' and not got.get('f'+str(S[2])):got['f'+str(S[2])]=1;P[0].wait_for_timeout(2600);P[0].screenshot(path=f'/tmp/r_f_{MODE}{S[2]}.png');print('    hp',P[0].evaluate("()=>{const M=__t.MP.M;return M&&M.b.sides.map(s=>Object.values(s.hp).map(v=>+v.toFixed(2)))}"))
        if S and S[0]=='build' and S[1]==(1 if MODE=='boss' else 2) and not snap and P[0].evaluate("!__t.live&&!!document.querySelector('#scr:not([hidden]) .dock .go')"):snap=1;P[0].screenshot(path=f'/tmp/r_leg_{MODE}.png')
        if all(J(g,"return !R||R.phase=='over'") for g in P):break
        P[0].wait_for_timeout(300)
    F=[J(g,'return R&&[R.phase,R.win,R.order,R.players.map(p=>[p.wins,p.lives,p.left])]') for g in P]
    ok('the match ends the same for everyone',all(f==F[0] and f and f[0]=='over' for f in F),F[:2]);P[0].wait_for_timeout(2500);P[0].screenshot(path=f'/tmp/r_over_{MODE}.png')
    if any(not f or f[0]!='over' for f in F):
        for i,g in enumerate(P[:3]):g.screenshot(path=f'/tmp/r_stuck{i}.png');print(i,g.evaluate("()=>JSON.stringify([__t.live,__t.MP.on,document.getElementById('scr').className,document.getElementById('scr').innerText.slice(0,160),__t.run&&[__t.run.stage,__t.run.at,__t.run.prestige,__t.run.queue.length]])"))
    if MODE!='endless':ok('the lost battle was counted',F[0] and J(P[0],'return R.players.some(p=>p.falls>0)'))
    if RANKED:
        P[0].wait_for_timeout(3000);ok('everyone joined and reported the same',len([c for c in CALLS if c[1]=='mx_rank_join'])>=N and len(REP)==N and len({str(v) for v in REP.values()})==1,REP);ok('medals shown','+15 Medals' in P[-1].locator('#med').inner_text() or '+15' in P[0].locator('#med').inner_text(),[g.locator('#med').inner_text() for g in P])
    print('   screens',sorted(P[0].evaluate('Object.keys(__seen)'))[:30])
    for g in P:g.locator('#bk').click();g.wait_for_timeout(300)
    ok('your own run comes back untouched',[g.evaluate("JSON.stringify([__t.run,[...__t.seen].length])") for g in P]==kept);ok('the bar is gone',P[0].locator('#racebar').count()==0)
    print(er[:4],len(bad),'failed');sys.exit(bool(bad or er))
