# Multiplayer without a connection: a red error with one gray Dismiss
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');bad=0
    for off in (True,False):
        c=b.new_context(viewport={'width':390,'height':760});g=c.new_page();g.add_init_script("localStorage.setItem('witches-and-wizards-account',JSON.stringify({user:{id:'x',name:'Ann',at:'t',rt:'r',exp:9e12,rev:0,sum:''}}))");g.route('**/rest/v1/**',lambda r:r.abort());g.route_web_socket(lambda u:'realtime' in u,lambda ws:ws.close());fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(800);c.set_offline(off)
        for q in ['#rnd','#new']:
            g.evaluate("__t.MP.hub()");g.locator('#cas').click();g.locator(q).click();g.wait_for_selector('#ask.cut',timeout=16000);ok=g.locator('#ask button').all_inner_texts()==['Dismiss'] and 'internet' in g.locator('#ask p').inner_text();g.wait_for_timeout(200);g.screenshot(path='/tmp/cut.png');g.locator('#ask button').click();g.wait_for_timeout(200);ok=ok and g.locator('#ask').count()==0 and g.locator('#cas,#rnd').count()==1;bad+=not ok;print('ok' if ok else 'FAILED',off,q)
    g=b.new_context(viewport={'width':390,'height':760}).new_page();fonts(g);g.route('**/app.json*',lambda r:r.fulfill(json={'version':999,'required':999,'app':1},headers={'Access-Control-Allow-Origin':'*'}));g.goto((R/'test.html').as_uri());g.wait_for_timeout(800)
    for q in ['#rnd','#new','#jn']:
        g.evaluate("__t.MP.hub()");g.locator('#cas').click();g.locator(q).click();g.wait_for_selector('#ask.cut',timeout=6000);ok='outdated' in g.locator('#ask p').inner_text();g.locator('#ask button').click();bad+=not ok;print('ok' if ok else 'FAILED','outdated',q)
    sys.exit(bad)
