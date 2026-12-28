from playwright.sync_api import sync_playwright
from look import fonts,R
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[]
    g=b.new_context(viewport={'width':1280,'height':760}).new_page();g.on('pageerror',lambda x:er.append(str(x)[:400]+(x.stack or '')[:300]));fonts(g);g.set_default_timeout(5000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(700)
    ev=g.evaluate
    ev("()=>{__t.run=E.newRun('squire');E.pickDeck(__t.run,0);__t.run.queue=[];__t.run.stage='map';__t.save();__t.fight?__t.fight():0}")
    g.wait_for_timeout(600);print('live B',ev("[__t.paused,!scr.hidden]"))
    if ev("!scr.hidden"): g.locator('#scr .go').first.click();g.wait_for_timeout(900)
    g.wait_for_timeout(2500);g.screenshot(path='p0.png')
    st=lambda:ev("[__t.sel,!!(__t.ghost&&__t.ghost.x!=null),__t.B.sides[0].played,__t.paused]")
    r=g.locator('#cv').bounding_box();cx=r['x']+r['width']/2;cy=r['y']+r['height']*.75
    g.mouse.move(cx+40,cy);g.keyboard.press('2');print('2',st());g.keyboard.press('e');print('next',st());g.keyboard.press('q');g.keyboard.press('q');print('prev',st())
    ev("__t.B.sides[0].nectar=10");g.keyboard.press(' ');print('space',st());g.keyboard.press('3');g.keyboard.press('x');print('back',st())
    g.keyboard.press('3');g.mouse.click(cx,cy,button='right');print('rclick',st());ev("()=>{__t.ui.o={cast:1};__t.B.sides[0].nectar=10}");g.keyboard.press('4');print('quick',st());ev("__t.ui.o={wheel:1}");g.mouse.wheel(0,100);g.wait_for_timeout(50);print('wheel',st());g.keyboard.press('Escape');print('esc',st());g.keyboard.press('Escape');g.wait_for_timeout(400);print('pause',st());g.screenshot(path='p1.png')
    g.locator('#set').click();g.wait_for_timeout(300);print(g.locator('#bk').inner_text());g.locator('[data-pg=screen]').click();g.locator('[data-e=lay][data-val="2"]').click();g.wait_for_timeout(200);g.locator('[data-pg=keys]').click();g.wait_for_timeout(150);g.locator('[data-key=c1]').click();g.keyboard.press('e');print('swap',ev("[__t.keyOf('c1'),__t.keyOf('next')]"));g.screenshot(path='p2.png')
    g.locator('[data-pg=stats]').click();g.wait_for_timeout(200);g.screenshot(path='p3.png')
    g.locator('#bk').click();g.wait_for_timeout(250);g.keyboard.press('p');g.wait_for_timeout(700);print('resumed',st());ev("__t.ui.o.nums=2;__t.ui.o.fps=1;1");ev("dispatchEvent(new Event('resize'))");g.wait_for_timeout(2500);g.screenshot(path='p4.png');g.keyboard.press('e');print('newkey',st());g.keyboard.press('x')
    # countdown
    ev("__t.ui.o.count=1;1");g.keyboard.press('p');g.wait_for_timeout(200);g.keyboard.press('p');g.wait_for_timeout(1000);print('counting',st());g.screenshot(path='p5.png');g.wait_for_timeout(1700);print('after',st())
    g.keyboard.press('p');g.wait_for_timeout(150);g.locator('#set').click();g.wait_for_timeout(200);g.locator('[data-pg=screen]').click();g.locator('[data-e=lay][data-val="1"]').click();g.locator('#bk').click();g.wait_for_timeout(200);ev("__t.ui.o.count=0;1");g.keyboard.press('Escape');g.wait_for_timeout(900);print('after',st());g.screenshot(path='p6.png')
    # end the fight, shop with questions
    ev("()=>{__t.ui.o={buy:1,sell:1,toss:1,use:1,roll:1};__t.B.over={win:true,how:'x'}}");g.wait_for_timeout(3600);print('stage',ev("[__t.run.stage,__t.T.n.battles,Math.round(__t.T.n.dealt),JSON.stringify(__t.T.cards)]"))
    ev("()=>{const r=__t.run;if(r.stage=='chest'){E.openChest(r);E.emptyChest(r)}r.queue=[];r.coins=200;__t.go()}");g.wait_for_timeout(500)
    c0=ev("__t.run.coins");g.locator('.buy[data-n]').first.click();g.wait_for_timeout(250);print(g.locator('#ask').inner_text().replace('\n',' | '),ev("__t.run.coins")==c0);g.screenshot(path='p7.png');g.keyboard.press('Escape');g.wait_for_timeout(100);print('closed',g.locator('#ask').count(),ev("__t.run.coins")==c0)
    g.locator('.buy[data-n]').first.click();g.wait_for_timeout(200);g.keyboard.press('Enter');g.wait_for_timeout(1500);print('bought',ev("__t.run.coins"),c0,ev("__t.run.queue.length"))
    ev("()=>{__t.run.queue=[];__t.go()}");g.wait_for_timeout(300);g.keyboard.press('r');g.wait_for_timeout(200);print(g.locator('#ask h3').inner_text());g.locator('[data-never]').click();g.keyboard.press('Escape');g.wait_for_timeout(100);print('roll off',ev("__t.opt('roll')"));g.keyboard.press('c');g.wait_for_timeout(300);print('coll',g.locator('#ord').count())
    ev("()=>{const r=__t.run;r.own.push(E.entry(E.POOL.find(k=>!r.own.some(e=>e.id==k))));__t.collection()}");g.wait_for_timeout(200);g.locator('[data-z=rest]').first.click();g.wait_for_timeout(200)
    if g.locator('#sellc').count(): g.locator('#sellc').click();g.wait_for_timeout(300);print(g.locator('#ask').inner_text().replace('\n',' | '));n=ev("__t.run.own.length");g.locator('[data-yes]').click();g.wait_for_timeout(300);print('sold',n,ev("__t.run.own.length"),ev("__t.T.n.soldcards"))
    g.keyboard.press('c');g.wait_for_timeout(300);print('shop',g.locator('#roll').count());
    ev("()=>{const r=__t.run;r.queue=[{t:'aim',k:'rune',x:'buff',from:r.deck.slice(0,3)}];__t.go()}");g.wait_for_timeout(300);g.locator('#scr .card').first.click();g.locator('#scr .go').click();g.wait_for_timeout(300);print(g.locator('#ask').inner_text().replace('\n',' | '));g.locator('[data-yes]').click();g.wait_for_timeout(300);print(ev("__t.run.queue[0]?.t"),ev("__t.run.own.some(e=>e.buff==10)"))
    ev("()=>{const r=__t.run;r.queue=[{t:'open',p:'rune'}];__t.go()}");g.wait_for_timeout(1800)
    if g.locator('#toss').count(): g.locator('#toss').click();g.wait_for_timeout(300);print(g.locator('#ask').inner_text().replace('\n',' | '));g.locator('[data-yes]').click();g.wait_for_timeout(700);print('q',ev("__t.run.queue.length"))
    print(er);b.close()
