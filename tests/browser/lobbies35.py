"""v1.35: public and private lobbies, their list, modes, player counts, the extra player, Cancel, and mail. python3 lobbies35.py [folder for pictures]"""
import sys,os,json,pathlib;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
P=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else None;tops={};seq=[0];C={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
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
            seq[0]+=1;z=tops[t][ws];old=z[1];z[1]={**p['payload'],'phx_ref':str(seq[0])};[out(w,t,'presence_diff',{'joins':{z[0]:{'metas':[z[1]]}},'leaves':{z[0]:{'metas':[old]}} if old else {}}) for w in tops[t]]
        elif e=='broadcast':[out(w,t,'broadcast',p) for w in list(tops.get(t,{})) if w is not ws]
        elif e=='phx_leave':leave(t)
        elif t=='phoenix':out(ws,t,'phx_reply',{'status':'ok','response':{}},r)
    ws.on_message(hear);ws.on_close(lambda *a:[leave(t) for t in list(mine)])
def rpc(r):
    f=r.request.url.split('/')[-1];b=json.loads(r.request.post_data or '{}')
    if r.request.method=='OPTIONS':return r.fulfill(status=204,headers=C)
    d={'mx_bots':[{'name':'Moss Fox','pic':'3','flair':'winner'}],'mx_player':{'name':b.get('p_name'),'pic':'','flair':'new'},'mx_here':'ok','ww_save':2}.get(f)
    r.fulfill(status=200 if d else 404,body=json.dumps(d),headers=C,content_type='application/json')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-web-security','--disable-background-timer-throttling','--disable-renderer-backgrounding']);er=[]
    def dev(i,size=(390,760)):
        c=b.new_context(viewport={'width':size[0],'height':size[1]});g=c.new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));g.on('console',lambda m:'multiplayer' in m.text and er.append(m.text[:300]))
        fonts(g);g.lines=[];g.route_web_socket(lambda u:'realtime' in u,lambda w:(g.lines.append(w),serve(w)));g.route('**/rest/v1/**',rpc);g.route('**/app.json*',lambda r:r.fulfill(body='{"required":1}',headers=C));u={'id':str(i)*8+'-1111-1111-1111-'+'1'*12,'name':f'Player {i}','at':'x','rt':'y','exp':9e9,'rev':1,'sum':''}
        g.add_init_script("if(!localStorage.getItem('set')){localStorage.setItem('set',1);localStorage.setItem('witches-and-wizards-account',%s)}"%json.dumps(json.dumps({'user':u,'wait':None})));g.goto((R/'test.html').as_uri());g.wait_for_timeout(900);g.locator('#asme').click();g.wait_for_timeout(3000);g.evaluate("__t.MP.ph.free=9e15");return g
    # a closed page does not always tell the stand-in, so its lines are taken off here
    def close(g):
        for t,L in tops.items():
            for w in g.lines:
                z=L.pop(w,None)
                if z and z[1]:[o.send(json.dumps(dict(topic=t,event='presence_diff',payload={'joins':{},'leaves':{z[0]:{'metas':[z[1]]}}},ref=None))) for o in L]
        g.lines=[];g.context.close()
    txt=lambda g:g.evaluate("document.getElementById('scr').innerText");shot=lambda g,n:P and g.screenshot(path=str(P/n));has=lambda g,q:g.locator(q).count()>0
    def tap(g,q,ms=600):g.locator(q).first.click();g.wait_for_timeout(ms)
    def until(g,f,ms=12000):
        import inspect;at=inspect.currentframe().f_back.f_lineno
        for _ in range(ms//250):
            if f():return
            g.wait_for_timeout(250)
        raise SystemExit(f'line {at} timed out: '+txt(g))
    # mail: a mark until everything is read
    a=dev(1);assert has(a,'#mail .alert');shot(a,'m-menu.png');tap(a,'#mail');shot(a,'m-mail.png');tap(a,'#post [data-m="1.35"] summary');assert a.evaluate("__t.ui.mail")==['1.35'] and has(a,'#mail .alert');shot(a,'m-open.png');tap(a,'#pall');assert not has(a,'#mail .alert') and a.locator('#pall').is_disabled();tap(a,'#pshut');assert not has(a,'#post')
    tops.clear();a.reload();a.wait_for_timeout(1500);has(a,'#asme') and tap(a,'#asme',1500);assert not has(a,'#mail .alert');a.wait_for_timeout(2500);a.evaluate("__t.MP.ph.free=9e15")
    # counts
    tap(a,'#multi');until(a,lambda:'1 Player Online' in txt(a));assert not has(a,'#won.many') and 'Lobbies: 0 Players' in txt(a);shot(a,'m-hub1.png');z=dev(2,(1280,800));tap(z,'#multi');until(a,lambda:'2 Players Online' in txt(a));assert has(a,'#won.many');shot(z,'p-hub.png')
    # a public lobby is in the list, a private one is not
    tap(a,'#cas');tap(a,'#new',900);shot(a,'m-kind.png');tap(a,'#pub');until(a,lambda:'Casual Lobby' in txt(a));code=a.evaluate("__t.MP.R.code");tap(z,'#cas',300);until(z,lambda:has(z,'.lob'));assert code in txt(z) and 'Quick Battle, 1/2' in txt(z);shot(z,'p-casual.png')
    c=dev(3);tap(c,'#multi');tap(c,'#cas');tap(c,'#new',900);tap(c,'#pri');until(c,lambda:'Private: friends' in txt(c));cc=c.evaluate("__t.MP.R.code");z.wait_for_timeout(1600);assert cc not in txt(z)
    # modes
    shot(a,'m-lobby.png');tap(a,'[data-kind=endless]');r=a.evaluate("__t.MP.R");assert r['kind']=='endless' and r['rules']['fmt']=='endless' and r['rules']['max']==10 and r['rules']['cls']=='same' and not has(a,'[data-m]') and not has(a,'button[data-r]');shot(a,'m-endless.png');until(z,lambda:'Endless, 1/10' in txt(z))
    # one tap joins, the guest sees the same, back to Custom, the lobby fills up
    tap(z,'.lob');until(z,lambda:'Casual Lobby' in txt(z));until(a,lambda:'Players 2/10' in txt(a));assert z.evaluate("__t.MP.R.kind")=='endless';shot(z,'p-lobby.png');tap(a,'[data-kind=custom]');r=a.evaluate("__t.MP.R.rules");assert r['fmt']=='battle' and r['max']==2
    tap(c,'#bk');c.locator('#ask [data-yes]').click();c.wait_for_timeout(700);tap(c,'#cas');until(c,lambda:has(c,'.lob:disabled'));assert 'Full' in txt(c);shot(c,'m-casual.png');tap(c,'#bk',1300);assert 'Lobbies: 2 Players' in txt(c),txt(c)
    # joining by code still works, and a started match leaves the list
    tap(a,'#go');until(z,lambda:'Your Deck' in txt(z));tap(c,'#cas',1500);assert not has(c,'.lob')
    for g in (z,c):close(g)
    # the extra player: only one person in multiplayer. It joins as a player, and leaves again
    a.evaluate("__t.MP.leave()");a.wait_for_timeout(500);tap(a,'#cas');tap(a,'#new',900);tap(a,'#pub');until(a,lambda:'Casual Lobby' in txt(a));until(a,lambda:a.evaluate("__t.MP.tally().on")==1);a.evaluate("()=>{const r=Math.random;Math.random=()=>.001;__t.MP.ph.free=0;setTimeout(()=>Math.random=r,1500)}");until(a,lambda:a.evaluate("__t.MP.ph.on")==1);assert a.evaluate("__t.MP.tally().extra")in(0,1)
    a.evaluate("__t.MP.ph.join=0");until(a,lambda:'Moss Fox' in txt(a));assert 'Bot Remove' not in txt(a) and 'Players 2/2' in txt(a) and '0 of 8 bots' in txt(a),txt(a);until(a,lambda:a.evaluate("__t.MP.tally().extra")==1);shot(a,'m-extra.png')
    tap(a,'#go');until(a,lambda:'Your Deck' in txt(a));a.evaluate("()=>{window.r_=Math.random;Math.random=()=>.001;__t.MP.ph.roll=0}");a.wait_for_timeout(1600);assert a.evaluate("__t.MP.ph.on")==1,'never in the middle of a match';a.evaluate("Math.random=r_");a.evaluate("__t.MP.leave()");a.wait_for_timeout(1300);assert a.evaluate("__t.MP.ph.on")==0
    tap(a,'#cas');tap(a,'#new',900);tap(a,'#pub');until(a,lambda:'Casual Lobby' in txt(a));a.evaluate("Object.assign(__t.MP.ph,{on:1,join:0,roll:9e15,id:''})");until(a,lambda:'Moss Fox' in txt(a));a.evaluate("()=>{Math.random=()=>.1;__t.MP.ph.roll=0}");until(a,lambda:'Moss Fox' not in txt(a));f=a.evaluate("__t.MP.ph.free-Date.now()");assert 2e4<f<=3e4,f;a.evaluate("Math.random=r_");a.evaluate("__t.MP.ph.free=9e15")
    # Cancel: Competitive goes back to Competitive, Casual to Casual
    a.evaluate("__t.MP.hub()") if False else a.evaluate("__t.MP.leave()");a.wait_for_timeout(500);tap(a,'#com');tap(a,'#std',900);assert 'Finding an Opponent' in txt(a);tap(a,'#bk');assert has(a,'#mymed'),txt(a);tap(a,'#bk');tap(a,'#cas');tap(a,'#rnd',900);tap(a,'#bk');assert has(a,'#cd'),txt(a)
    close(a);z=dev(4,(1280,800));shot(z,'p-menu.png');m=z.evaluate("['lout','mail'].map(i=>document.getElementById(i).getBoundingClientRect().x)");assert m[0]>900,m;tap(z,'#mail');shot(z,'p-mail.png')
    assert not er,er;print('lobbies35 OK');b.close()
