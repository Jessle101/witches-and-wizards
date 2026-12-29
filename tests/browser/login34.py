"""v99: login screen, guests, and updates that carry a won battle on to its chest. python3 login34.py [folder for pictures]"""
import sys,json,pathlib
from playwright.sync_api import sync_playwright
from look import fonts,R
P=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else None
page=(R/'test.html').read_text(encoding='utf8');U='https://example.test/';AK='witches-and-wizards-account';K='witches-and-wizards-2'
save=json.loads((R/'reference/example-save.json').read_text());req=[100]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-web-security']);er=[]
    def dev(user=None,data=None,url=U):
        c=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True);g=c.new_page();g.on('pageerror',lambda x:er.append(str(x)))
        g.route('**/*',lambda r:r.abort());fonts(g);g.route('**/app.json*',lambda r:r.fulfill(body=json.dumps({'version':req[0],'required':req[0]}),headers={'access-control-allow-origin':'*'}));g.route(url,lambda r:r.fulfill(body=page,content_type='text/html; charset=utf-8'))
        first=[(AK,json.dumps({'user':user,'wait':None}) if user else None),(K,json.dumps(data) if data else None)]
        g.add_init_script("if(!localStorage.getItem('set')){localStorage.setItem('set',1);for(const [k,v] of %s)if(v)localStorage.setItem(k,v)}"%json.dumps(first));g.goto(url);g.wait_for_timeout(1500);return g
    txt=lambda g:g.evaluate("document.getElementById('app').innerText");menu=lambda g:g.locator('#cos').count()>0;shot=lambda g,n:P and g.screenshot(path=str(P/n))
    def tap(g,q,ms=1500):g.locator(q).click();g.wait_for_timeout(ms)
    me={'id':'1'*8+'-1111-1111-1111-'+'1'*12,'name':'Jess','at':'x','rt':'y','exp':9e9,'rev':1,'sum':''}
    # new player: log in form, or guest
    g=dev();assert g.locator('#em').count() and not menu(g) and 'CAUTION' in txt(g);shot(g,'new.png');tap(g,'#gp');assert menu(g) and 'Guest_' in txt(g),txt(g);shot(g,'guestmenu.png')
    name=g.evaluate("sessionStorage['ww-guest']");tap(g,'#multi',500);tap(g,'#com',500);tap(g,'#std',900);assert 'Guests can play Casual' in txt(g),txt(g);g.locator('#ask [data-no]').click();tap(g,'#bk',400);tap(g,'#cas',400);assert name in txt(g),txt(g);tap(g,'#new',1200);assert 'logged in' not in txt(g) and not g.locator('#ask').count(),txt(g);shot(g,'casual.png')
    # update on the main menu, guest
    def outdate(g):g.evaluate("sessionStorage.removeItem('ww-tried')");req[0]=101
    g=dev();tap(g,'#gp');outdate(g);g.clock.install() if 0 else None;g.evaluate("__t.ACC.look(-1)");g.wait_for_timeout(4200);assert 'Installing' in txt(g) and '100%' in txt(g);shot(g,'bar.png');g.wait_for_timeout(7000);t=txt(g);assert not menu(g) and 'Play as "Guest_' in t and 'register on the main menu' in t and not g.locator('#gp').count(),t;shot(g,'guestgate.png');tap(g,'#asme');assert menu(g);req[0]=100
    # logged in, website and app: both buttons, no new login; guest progress never touches the account's save
    for url in (U,'https://appassets.androidplatform.net/index.html'):
        g=dev(me,save,url);assert 'Play as "Jess"' in txt(g) and 'CAUTION' in txt(g),txt(g);shot(g,'gate.png');tap(g,'#asme');assert menu(g) and g.locator('#cont').count()
        outdate(g);g.evaluate("__t.ACC.look(-1)");g.wait_for_timeout(4200);assert 'Installing' in txt(g) and '100%' in txt(g);shot(g,'bar.png');g.wait_for_timeout(7000);assert 'Play as "Jess"' in txt(g);req[0]=100
        was=g.evaluate(f"localStorage['{K}']");tap(g,'#gp',4500);assert menu(g) and 'Guest_' in txt(g) and not g.locator('#cont').count(),txt(g);g.evaluate("__t.save?.()")
        strip=lambda x:json.loads(x)['run'];assert strip(g.evaluate(f"localStorage['{K}']"))==strip(was) and 'Jess' in g.evaluate(f"localStorage['{AK}']");tap(g,'#lin',2000);assert 'Play as "Jess"' in txt(g);tap(g,'#asme');assert g.locator('#cont').count()
    # a won battle: same chest after the update, for guest and account
    for u in (None,me):
        d=json.loads(json.dumps(save));d['run'].update(stage='map',queue=[],at=0);g=dev(u,d);tap(g,'#asme' if u else '#gp');tap(g,'#cont',1200)
        assert g.locator('#fight').count(),txt(g);tap(g,'#fight',2500);outdate(g);g.evaluate("__t.ACC.look(-1)");g.wait_for_timeout(1500);assert g.evaluate("__t.live"),'no update during the battle'
        g.evaluate("()=>{window.old=1;__t.B.over={win:true,how:'Their Main Castle fell'}}")
        for _ in range(60):
            g.wait_for_timeout(300)
            if not g.evaluate("window.old"):break
        g.wait_for_timeout(2500);assert not g.evaluate("window.old"),'updated';assert g.locator('#hit').count() and g.evaluate("sessionStorage['ww-run']")is None,txt(g);k=(K+'-tab',) if not u else (K,)
        c=json.loads(g.evaluate(f"({'localStorage' if u else 'sessionStorage'})['{k[0]}']"))['run'];assert c['stage']=='chest' and not c['chest'].get('open'),c['stage'];shot(g,'chest.png');req[0]=100
    assert not er,er;print('login34 OK');b.close()
