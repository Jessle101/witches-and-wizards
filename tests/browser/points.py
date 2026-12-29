# Plus and minus on cards, their colours, and Color Blind Mode
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,'' if c else x)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[];g=b.new_context(viewport={'width':390,'height':760}).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900)
    g.evaluate("()=>{__t.ui.lv=1;const r=E.newRun('merchant');E.pickDeck(r,0);r.queue=[];r.stage='shop';r.coins=99;E.stock&&0;r.own[0].buff=20;r.own[1].buff=-10;r.own[2].buff=50;r.own[3].stuck=1;r.own[3].streak=2;__t.run=r;__t.collection()}");g.wait_for_timeout(500)
    m=g.evaluate("[...document.querySelectorAll('#scr .st.num_')].map(e=>[e.textContent,getComputedStyle(e).color])");ok('signs and nothing at 0',sorted(x[0] for x in m)==['+10','+2','+4','-2'],m);ok('nothing in the top corner',g.locator('#scr .fx .pc').count()==0);ok('lime and red',dict(m).get('+4')=='rgb(168, 255, 46)' and dict(m).get('-2')=='rgb(255, 74, 92)',m)
    ok('no levels anywhere',g.evaluate("!/Level \\d/.test(document.getElementById('app').innerText)"));g.screenshot(path='/tmp/p1.png')
    g.evaluate("__t.settings()");g.wait_for_timeout(300);t=g.inner_text('#scr');ok('the old choice is gone','Percent' not in t and 'Levels' not in t,t[:200]);g.locator('[data-pg="screen"]').click();g.wait_for_timeout(300);g.locator('[data-o="cb"]').scroll_into_view_if_needed();g.screenshot(path='/tmp/p2.png');g.locator('[data-o="cb"]').click();g.wait_for_timeout(300)
    m=g.evaluate("[...document.querySelectorAll('#eg .pcb')].map(e=>[e.textContent,getComputedStyle(e).color])");ok('blue and orange',m==[['+4','rgb(86, 197, 255)'],['-1','rgb(255, 166, 43)']],m);g.screenshot(path='/tmp/p3.png')
    g.reload();g.wait_for_timeout(900);ok('it stays on',g.evaluate("document.documentElement.classList.contains('cb')"))
    g.evaluate("__t.seen=new Set(['r:buff','r:overpowered','r:commonground','r:better','r:enhance']);__t.library()");g.wait_for_timeout(500);ok('no errors',not er,er);b.close()
print('failed',bad);sys.exit(bad>0)
