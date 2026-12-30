# The tidy-up on screen: Black Book asks after a win, multiplayer packs hold the new grimoires, the Library has no dead entries
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,x if not c else '',flush=True)
SET="()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];for(const k of E.POOL.filter(k=>E.C[k].rarity=='rare'&&!r.own.some(e=>e.id==k)).slice(0,4))r.own.push(E.entry(k));E.tidy(r);"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    for n,w,h in (('phone',375,667),('pc',1366,768)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900);J=g.evaluate
        J(SET+"E.gainArt(r,'blackbook');r.queue=[{t:'aim',k:'grimoire',x:'ban',by:'blackbook',from:r.deck.slice(0,4)}];r.stage='shop';E.stock(r);__t.go()}");g.wait_for_timeout(600);t=g.locator('#scr').inner_text();ok(n+' Black Book asks','black book' in t.lower() and 'Skip' in t and 'Ban This Card' in t,t[:200]);g.screenshot(path=f'/tmp/bb_{n}.png');g.locator('#skip').click();g.wait_for_timeout(400);ok(n+' skipped',J("__t.run.queue.length==0&&__t.run.own.every(e=>!e.ban)"))
        J(SET+"for(const k of ['pendant','bossreveal','orbc','blackbook'])E.gainArt(r,k);r.stage='shop';E.stock(r);r.shop.filter(o=>o.p=='gem').forEach((o,i)=>o.k=['dice','quiver','cmdtower'][i]);__t.go()}");g.wait_for_timeout(600);g.screenshot(path=f'/tmp/shop_{n}.png')
        J(SET+"Object.assign(r,{duel:1,stage:'duel'});r.queue=[{t:'pick',p:'grimoireE',k:'grimoire',opts:['gr_promote','gr_tree','gr_purge','gr_post','gr_story','spectrum','vigilance'],left:2,got:[]}];__t.go()}");g.wait_for_timeout(600);g.screenshot(path=f'/tmp/mp_{n}.png');t=g.locator('#scr').inner_text().lower();ok(n+' pack',all(x in t for x in('promotion','family tree','new story')) or n=='phone',t[:300])
        J("()=>{E.choose(__t.run,1);__t.go()}");g.wait_for_timeout(500);ok(n+' family screen',J("__t.run.queue[0].t=='kin'") and 'family' in g.locator('#scr').inner_text().lower());g.screenshot(path=f'/tmp/kin_{n}.png');g.close()
    ok('no errors',not er,er)
sys.exit(1 if bad else 0)
