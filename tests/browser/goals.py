# What the lock page of the installed apps asks for, with the answers of mx_downloads played by the test.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
HOME='https://appassets.androidplatform.net/index.html';bad=0;D={}
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,'' if c else x)
H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*'};full=dict(open=False,played=72000,need=72000,ach=25,need_ach=25,win=True,review=True,found=0,stars=0)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-web-security']);er=[];html=(R/'test.html').read_text(encoding='utf8')
    import re
    build=re.search(r"BUILD='?(\d+)",html).group(1)
    def see(d):
        g=b.new_context(viewport={'width':390,'height':760}).new_page();g.on('pageerror',lambda x:er.append(str(x)[:200]));fonts(g);g.route(HOME,lambda r:r.fulfill(body=html,content_type='text/html; charset=utf-8'));g.route('**/rest/v1/rpc/**',lambda r:r.fulfill(status=200,headers=H,json=d if 'mx_downloads' in r.request.url else None))
        g.add_init_script("localStorage.setItem('witches-and-wizards-account-build','%s');localStorage.setItem('witches-and-wizards-account',JSON.stringify({user:{id:'x',name:'Me',at:'t',rt:'r',exp:9e12,rev:0,sum:''}}))"%build);g.goto(HOME);g.wait_for_timeout(2500);return g,g.evaluate("document.getElementById('app').innerText")
    g,t=see({**full,'played':7260,'ach':12,'win':False,'review':False});g.screenshot(path='/tmp/goals.png');ok('all four goals',all(x in t for x in ['20 hours of play time. You have 2 h 1 min','25 achievements. You have 12','Final Boss as the Underdog','any number of stars']) and 'discover' not in t,t)
    g,t=see({**full,'win':False});ok('only what is missing','Underdog' in t and 'hours' not in t and 'review' not in t,t)
    g,t=see({**full,'open':True,'win':False});ok('whoever is let in can play',g.locator('#cos').count()>0,t)
    ok('no errors',not er,er);b.close()
print('failed',bad);sys.exit(bad>0)
