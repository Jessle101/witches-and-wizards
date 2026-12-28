"""Register, code, log in, log out, forgot password, two devices. Needs a Postgres: python3 accounts.py "host=/tmp port=5544 user=postgres" [folder for pictures]"""
import sys,json,time,threading,http.server,pathlib
from playwright.sync_api import sync_playwright
from look import fonts,R
sys.path.insert(0,str(R/'tests/accounts'));from fake import Fake
F=Fake(sys.argv[1]);P=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else None
page=(R/'test.html').read_text(encoding='utf8');assert page.count("const NET={url:'")==1
import re;page=re.sub(r"const NET=\{url:'[^']*',key:'[^']*'\}",f"const NET={{url:'{F.url}',key:'k'}}",page).encode()
class Q(http.server.BaseHTTPRequestHandler):
    def log_message(*a):0
    def do_GET(s):s.send_response(200);s.send_header('Content-Type','text/html; charset=utf-8');s.end_headers();s.wfile.write(page)
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/'
KEY,AK='witches-and-wizards-2','witches-and-wizards-account'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);er=[]
    def dev(w=390,h=760,touch=True):
        g=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch).new_page();g.on('pageerror',lambda x:er.append(str(x)));fonts(g);g.goto(U);g.wait_for_timeout(700);return g
    def ck(g,s):g.locator(s).click();g.wait_for_timeout(450)
    def fill(g,**k):
        for i,v in k.items():g.fill('#'+i,v)
    def ok(g):g.locator('#ok').click();g.wait_for_timeout(900)
    txt=lambda g:g.evaluate("document.getElementById('app').innerText");shot=lambda g,n:P and (g.wait_for_timeout(500),g.screenshot(path=str(P/n)))
    err=lambda g,i:g.inner_text(f'#{i}_e')
    get=lambda g,k=KEY:json.loads(g.evaluate("k=>localStorage.getItem(k)",k) or 'null')
    code=lambda k:[m for m in F.mails if m[1]==k][-1][2]
    points=lambda g,n:(g.evaluate("n=>{const k='witches-and-wizards-2',d={run:null,...JSON.parse(localStorage.getItem(k)),points:n};__t.load(d);__t.save();__t.title()}",n),g.wait_for_timeout(200))
    a=dev();shot(a,'menu-guest-phone.png');points(a,7);ck(a,'#reg')
    ok(a);assert all(err(a,i) for i in('nm','em','p1'));fill(a,nm='bad_name',em='nope',p1='short',p2='x');ok(a);assert 'Only letters' in err(a,'nm') and 'full email' in err(a,'em') and '8 char' in err(a,'p1');shot(a,'register-errors-phone.png')
    for n,e in {'ab':'at least 3',' abc':'start or end','abc ':'start or end','a b c':'one space','123':'one letter','Admin':'reserved'}.items():a.fill('#nm',n);a.locator('#ok').click();a.wait_for_timeout(60);assert e in err(a,'nm'),n
    fill(a,nm='Merlin',em='J@X.com',p1='longenough',p2='longenough');a.locator('#ok').click();a.wait_for_timeout(100);assert err(a,'p1')=='Add a capital letter, a number and a symbol such as ! or ?.',err(a,'p1')
    fill(a,nm='Merlin',em='J@X.com',p1='Password123!',p2='Password123!');a.locator('#ok').click();a.wait_for_timeout(100);assert 'easy to guess' in err(a,'p1')
    fill(a,nm='Merlin',em='J@X.com',p1='Longenough1!',p2='Longenough2!');ok(a);assert 'not the same' in err(a,'p2')
    fill(a,p2='Longenough1!');ok(a);assert 'Check Your Email' in txt(a) and a.locator('#rs').is_disabled();shot(a,'code-phone.png')
    fill(a,cd='12ab');ok(a);assert '6 numbers' in err(a,'cd');w='000000' if code('signup')!='000000' else '111111';fill(a,cd=w);ok(a);assert 'wrong or too old' in txt(a)
    a.reload();a.wait_for_timeout(700);assert 'Check Your Email' in txt(a)                               # still waiting after a restart
    ck(a,'#ab');ck(a,'[data-yes]');assert a.locator('#reg').count() and get(a)['points']==7 and not F.user('j@x.com')   # abandoned: guest again, name free
    F.gap=0;ck(a,'#reg');fill(a,nm='Merlin',em='j@x.com',p1='Longenough1!',p2='Longenough1!');ok(a)
    a.evaluate("k=>{const x=JSON.parse(localStorage.getItem(k));x.wait.sent-=70;localStorage.setItem(k,JSON.stringify(x))}",AK);a.reload();a.wait_for_timeout(900);old=code('signup');n=len(F.mails);ck(a,'#rs');assert len(F.mails)==n+1 and a.locator('#rs').is_disabled()
    fill(a,cd=code('signup'));ok(a);assert a.inner_text('.who')=='Merlin' and a.locator('#lout').count() and not a.locator('#reg').count(),txt(a)
    a.wait_for_timeout(600);sv=lambda:json.loads(F.sql("select data from public.saves s join public.players p using(id) where p.name='Merlin'")[0][0]);assert sv()['points']==7
    a.reload();a.wait_for_timeout(700);assert a.inner_text('.who')=='Merlin';ck(a,'#cos');assert 'Name Colors' in txt(a)
    a.locator('.look[data-k=gold][data-c=name]').click();a.wait_for_timeout(300);ck(a,'#get');a.locator('.look[data-c=name]').first.scroll_into_view_if_needed();shot(a,'name-colors-phone.png');ck(a,'#bk');assert a.locator('.nc-gold').count() and get(a)['points']==2;shot(a,'menu-phone.png')
    # a second device: errors, then the same save. A guest there with progress is asked first
    c=dev(1280,800,False);shot(c,'menu-guest-pc.png');ck(c,'#lin');ok(c);assert err(c,'em') and err(c,'p1');fill(c,em='j@x.com',p1='wrongwrong');ok(c);assert 'Wrong email or password' in txt(c);shot(c,'login-error-pc.png')
    a.wait_for_timeout(4200);assert sv()['points']==2 and sv()['look']['name']=='gold'
    ck(c,'#bk');points(c,1);ck(c,'#lin');fill(c,em='j@x.com',p1='Longenough1!');ok(c);assert 'Replace This Progress' in txt(c);ck(c,'[data-yes]');c.wait_for_timeout(900);assert c.inner_text('.who')=='Merlin' and get(c)['points']==2 and c.locator('.nc-gold').count();shot(c,'menu-pc.png')
    # taken name and email
    d=dev();ck(d,'#reg');fill(d,nm='MERLIN',em='new@x.com',p1='Longenough1!',p2='Longenough1!');ok(d);assert 'already has that username' in err(d,'nm');fill(d,nm='魔法使い',em='j@x.com');ok(d);assert 'already has an account' in err(d,'em')
    # both devices play: the later one is asked, nothing is overwritten on its own
    points(c,20);c.wait_for_timeout(4600);assert sv()['points']==20;points(a,30);a.wait_for_timeout(4900);assert sv()['points']==20 and 'Which Progress' in txt(a);shot(a,'two-devices-phone.png');ck(a,'[data-no]');a.wait_for_timeout(700);assert sv()['points']==30
    c.reload();c.wait_for_timeout(1500);assert get(c)['points']==30
    # an expired login renews itself; offline play keeps going and is sent later
    a.evaluate("k=>{const x=JSON.parse(localStorage.getItem(k));x.user.exp=0;localStorage.setItem(k,JSON.stringify(x))}",AK);a.reload();a.wait_for_timeout(700);points(a,31);a.wait_for_timeout(4600);assert sv()['points']==31
    F.down=True;points(a,32);a.wait_for_timeout(4600);assert sv()['points']==31;ck(a,'#lout');ck(a,'[data-yes]');a.wait_for_timeout(600);assert 'Not Saved Online' in txt(a);ck(a,'[data-no]');assert get(a)['points']==32 and a.locator('#lout').count()
    F.down=False;a.reload();a.wait_for_timeout(1200);assert sv()['points']==32
    # forgot password: the other device has to log in again and keeps its progress
    ck(d,'#li');ck(d,'#fp');fill(d,em='j@x.com');ok(d);fill(d,cd=code('recovery'));ok(d);assert 'New Password' in txt(d);fill(d,p1='Brandnew99!',p2='Brandnew99!');ok(d);d.wait_for_timeout(900);assert d.inner_text('.who')=='Merlin' and get(d)['points']==32,txt(d)
    # log out: the device is back at the very beginning, the account is not
    ck(a,'#lout');ck(a,'[data-yes]');a.wait_for_timeout(1500);z=get(a);assert a.locator('#reg').count() and not(z and(z['points'] or z['run'] or z['bought'])) and get(a,AK) is None and sv()['points']==32
    ck(a,'#lin');fill(a,em='j@x.com',p1='Longenough1!');ok(a);assert 'Wrong email' in txt(a);fill(a,p1='Brandnew99!');ok(a);a.wait_for_timeout(900);assert get(a)['points']==32
    # someone else began a sign-up with your email: after the code, the name and password are yours
    F.do('/auth/v1/signup',{'email':'v@x.com','password':'attacker1','data':{'username':'Villain','ticket':'q'*40}},None);points(a,33);a.wait_for_timeout(4600);points(d,34);ck(d,'#lout');ck(d,'[data-yes]');d.wait_for_timeout(900);assert 'Which Progress' in txt(d);ck(d,'[data-no]');d.wait_for_timeout(500);ck(d,'#lout');ck(d,'[data-yes]');d.wait_for_timeout(1500);assert sv()['points']==34
    ck(d,'#reg');fill(d,nm='魔法使い',em='v@x.com',p1='Mypassword1!',p2='Mypassword1!');ok(d);fill(d,cd=code('signup'));ok(d);assert d.inner_text('.who')=='魔法使い' and F.user('v@x.com')[1]=='Mypassword1!',txt(d)
    print('accounts OK, errors',er);assert not er;b.close()
