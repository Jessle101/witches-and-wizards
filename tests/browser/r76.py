from look import R
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)[:200]));g.goto((R/'test.html').as_uri());g.wait_for_timeout(500)
    g.evaluate("()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];const b=E.start(r);b.over={win:true,how:'x'};b.t=170;E.winRound(r,b);E.openChest(r);E.emptyChest(r);r.queue=[];r.free=0;r.coins=60;__t.go()}");g.wait_for_timeout(700);o=[]
    for i in range(6): o.append((g.locator('#roll small').inner_text(),g.evaluate("__t.run.coins")));g.locator('#roll').tap();g.wait_for_timeout(900)
    print(o,g.evaluate("__t.run.coins"));g.evaluate("__t.library()");g.locator('[data-s=loot]').tap();g.locator('[data-t=more]').tap();x=g.evaluate("document.querySelector('#lib').textContent");i=x.find('Rerolling costs');print(x[i:i+150],er);b.close()
