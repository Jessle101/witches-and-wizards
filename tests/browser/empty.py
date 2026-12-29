# An empty deck cannot start a round: Go Back, and Forfeit Run asks twice
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,'' if c else str(x)[:300])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[];g=b.new_context(viewport={'width':390,'height':760}).new_page();g.on('pageerror',lambda e:er.append(str(e)[:200]));fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(800)
    g.evaluate("()=>{const r=__t.run=E.newRun('merchant');E.pickDeck(r,0);r.queue=[];r.own=[];r.deck=[];r.stage='map';__t.go()}");g.wait_for_timeout(400);g.locator('#fight').click();g.wait_for_timeout(300)
    t=g.inner_text('#ask');ok('message',"continue without any cards in your deck!" in t and 'Go Back' in t and 'Forfeit Run' in t,t);g.screenshot(path='/tmp/em.png')
    g.locator('#ask [data-no]').click();g.wait_for_timeout(400);ok('back, run kept',g.evaluate("!!__t.run&&!__t.live"))
    g.locator('#fight').click();g.wait_for_timeout(300);g.locator('#ask [data-yes]').click();g.wait_for_timeout(500);ok('asks again','Are You Sure?' in g.inner_text('#ask') and g.evaluate("!!__t.run"))
    g.locator('#ask [data-yes]').click();g.wait_for_timeout(700);ok('run over, main menu',g.evaluate("!__t.run") and 'Start a Run' in g.inner_text('#app'))
    g.evaluate("()=>{const r=__t.run=E.newRun('merchant');E.pickDeck(r,0);r.queue=[];r.own=r.own.slice(0,1);r.deck=r.own.map(e=>e.id);r.stage='map';__t.go()}");g.wait_for_timeout(400);g.locator('#fight').click();g.wait_for_timeout(2500);ok('1 card can fight',g.evaluate("!!__t.live"));ok('no errors',not er,er);b.close()
print('failed',bad);sys.exit(bad>0)
