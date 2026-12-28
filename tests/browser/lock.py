"""NOTE: its goals (24 h, 200 discoveries, 4 stars) are those before v94. For the ones since v94 use goals.py, until this one is moved to the website's vip.sql.
The lock of the phone and desktop apps. Needs a Postgres and the website's reviews.sql: python3 lock.py "host=/tmp port=5544 user=postgres" ../mystix-site/reviews.sql [folder for pictures]"""
import sys,json,re,pathlib
from playwright.sync_api import sync_playwright
from look import fonts,R
sys.path.insert(0,str(R/'tests/accounts'));from fake import Fake
F=Fake(sys.argv[1]);P=pathlib.Path(sys.argv[3]) if len(sys.argv)>3 else None
for _ in 1,2:F.c.cursor().execute(pathlib.Path(sys.argv[2]).read_text())
page=re.sub(r"const NET=\{url:'[^']*',key:'[^']*'\}",f"const NET={{url:'{F.url}',key:'k'}}",(R/'test.html').read_text(encoding='utf8'))
HOME='https://appassets.androidplatform.net/index.html';AK='witches-and-wizards-account'
def account(mail,name,data,confirmed=True,stars=None):
    F.gap=0;F.do('/auth/v1/signup',{'email':mail,'password':'Longenough1!','data':{'username':name,'ticket':'q'*40}},None)
    if confirmed:F.do('/auth/v1/verify',{'type':'email','email':mail,'token':F.codes[mail][0]},None)
    id=F.user(mail)[0]
    if data is not None:F.sql('insert into public.saves(id,data) values(%s,%s)',(id,json.dumps(data)))
    if stars:F.sql("insert into public.reviews values('witches-and-wizards',%s,%s,'x')",(id,stars))
    return id
base=json.loads((R/'reference/example-save.json').read_text());sv=lambda sec,n:{**base,'seen':[f'x{i}' for i in range(n)],'stats':{**base.get('stats',{}),'n':{**base.get('stats',{}).get('n',{}),'open':sec}}}
dl=lambda id:F.sql("select public.mx_downloads('witches-and-wizards')",(),'authenticated',id)[0][0]
me=lambda id:F.sql("select public.mx_me('witches-and-wizards')",(),'authenticated',id)[0][0]
low=account('low@x.com','Low',sv(12000,57),stars=3);full=account('full@x.com','Full',sv(90000,210),stars=4)
team=account('Boss@Mystix.Games'.lower(),'Boss',None);fresh=account('new@mystix.games','Newbie',None,False)
like=[account(m,n,None) for m,n in [('a@evil-mystix.games','Liar'),('a@mystix.games.evil.com','Liarb'),('a@sub.mystix.games','Liarc'),('amystix.games@x.com','Liard')]]
assert dl(team)['open'] and dl(team)['team'] and me(team)['need']==0 and dl(full)['open'] and not dl(low)['open'] and not dl(fresh)['open'] and me(low)['need']==7200
assert not any(dl(i)['open'] or dl(i)['team'] for i in like)
rv=lambda id:F.sql("select public.mx_review('witches-and-wizards',5,'Hi')",(),'authenticated',id)[0][0]
assert rv(team)=='ok' and rv(like[0])=='early' and rv(fresh)=='early';print('database rules OK')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-web-security']);er=[]
    def dev(url=HOME):
        g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)));fonts(g);g.route(url,lambda r:r.fulfill(body=page,content_type='text/html; charset=utf-8'));g.goto(url);g.wait_for_timeout(900);return g
    txt=lambda g:g.evaluate("document.getElementById('app').innerText");shot=lambda g,n:P and g.screenshot(path=str(P/n))
    def log(g,m):g.fill('#em',m);g.fill('#p1','Longenough1!');g.locator('#ok').click();g.wait_for_timeout(2600)
    menu=lambda g:g.locator('#cos').count()>0
    w=dev('https://example.test/');assert menu(w),'the website stays free'
    a=dev();assert not menu(a) and a.locator('#em').count() and not a.locator('#bk').count(),txt(a);shot(a,'app-login.png')
    a.keyboard.press('Escape');a.wait_for_timeout(200);assert not menu(a)
    log(a,'low@x.com');t=txt(a);assert not menu(a) and '3 h 20 min' in t and 'You have 57' in t and 'Yours has 3' in t and a.locator('.oops a').get_attribute('href')=='https://www.mystix.games',t;shot(a,'app-locked.png')
    a.reload();a.wait_for_timeout(2000);assert not menu(a) and "can't play" in txt(a),txt(a)
    a.locator('#rg').click();a.wait_for_timeout(300);assert not menu(a);a.locator('#bk').click();a.wait_for_timeout(300);assert not menu(a) and a.locator('#em').count()
    F.sql("update public.reviews set stars=5 where player=%s",(low,));F.sql("update public.saves set data=%s,rev=rev+1 where id=%s",(json.dumps(sv(90000,210)),low));a.reload();a.wait_for_timeout(3000);assert menu(a),txt(a);shot(a,'app-open.png')
    F.down=True;a.reload();a.wait_for_timeout(1500);assert menu(a),'offline after being let in';F.down=False
    F.sql("update public.reviews set stars=2 where player=%s",(low,));a.reload();a.wait_for_timeout(2500);assert not menu(a) and 'Yours has 2' in txt(a),txt(a)
    F.down=True;a.reload();a.wait_for_timeout(1500);assert not menu(a) and 'No connection' in txt(a),txt(a);F.down=False
    c=dev();log(c,'boss@mystix.games');assert menu(c),txt(c);c.locator('#lout').click();c.wait_for_timeout(400);c.locator('[data-yes]').click();c.wait_for_timeout(2000);assert not menu(c) and c.locator('#em').count()
    log(c,'a@evil-mystix.games');assert not menu(c) and '0 h 0 min' in txt(c),txt(c)
    d=dev();log(d,'full@x.com');assert menu(d),txt(d)
    # an update logs the app out and keeps the progress. A version the server refuses is logged out too
    sv0=d.evaluate("localStorage.getItem('witches-and-wizards-2')");d.evaluate("k=>localStorage.setItem(k+'-build','87')",AK);d.reload();d.wait_for_timeout(1500);assert not menu(d) and 'was updated' in txt(d),txt(d);assert json.loads(d.evaluate("localStorage.getItem('witches-and-wizards-2')"))['seen']==json.loads(sv0)['seen'];d.reload();d.wait_for_timeout(1200);assert not menu(d);log(d,'full@x.com');assert menu(d),txt(d)
    d.route('**/rpc/ww_*',lambda r:r.fulfill(status=426,headers={'Access-Control-Allow-Origin':'*'},json={'code':'PT426','message':'update required'}));d.reload();d.wait_for_timeout(2500);assert not menu(d) and d.locator('#em').count(),txt(d);log(d,'full@x.com');assert not menu(d) and 'Update Required' in txt(d),txt(d)
    e=dev(HOME+'?site=1');assert not menu(e) and e.locator('#em').count(),'the site buttons do not open an app'
    print('lock OK, errors',er);assert not er;b.close()
