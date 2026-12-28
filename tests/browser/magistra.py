# The Magistra and the random decks: from the class screen into a run, plus an old save and an old Squire run
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,'' if c else str(x)[:300])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[];g=b.new_context(viewport={'width':390,'height':760}).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900)
    g.evaluate("__t.classes()");g.wait_for_timeout(500);t=g.inner_text('#app');ok('listed after Squire',-1<t.find('Squire')<t.find('Magistra'),t);ok('her words','tightly bond deck-mates!' in g.content() )
    g.get_by_text('Magistra',exact=True).first.scroll_into_view_if_needed();g.wait_for_timeout(200);g.screenshot(path='/tmp/m1.png')
    for c in ('magistra','merchant'):
        g.evaluate("c=>{__t.run=E.newRun(c);__t.go()}",c);g.wait_for_timeout(500);g.screenshot(path=f'/tmp/m_{c}.png')
        d=g.evaluate("[__t.run.draft.length,__t.run.draft.filter(d=>Object.values(E.STARTERS).some(S=>S.d.join()==d.join())).length]");ok(c+' decks',d==([6,6] if c=='magistra' else [6,0]),d)
        g.evaluate("()=>{E.pickDeck(__t.run,0);__t.go()}");g.wait_for_timeout(400);n=g.evaluate("__t.run.own.filter(e=>e.stuck&&e.locked&&e.inv).length");ok(c+' Consistency',n==(8 if c=='magistra' else 0),n)
        g.evaluate("()=>{const r=__t.run;r.stage='shop';r.queue=[];r.coins=99;r.relic={p:'relic',sold:0,x:E.RELICS[0]};E.stock(r);__t.go()}");g.wait_for_timeout(400);g.evaluate("__t.collection()");g.wait_for_timeout(400);g.screenshot(path=f'/tmp/c_{c}.png')
    ok('no errors',not er,er);b.close()
print('failed',bad);sys.exit(bad>0)
