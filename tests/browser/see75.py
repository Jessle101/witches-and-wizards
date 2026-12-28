from playwright.sync_api import sync_playwright
from look import fonts,R
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(5000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900);g.screenshot(path='x0.png')
    r=g.evaluate("(()=>{const e=document.querySelector('.beta'),q=document.createRange();q.selectNodeContents(e);const r=q.getBoundingClientRect();return [(r.left+r.right)/2,innerWidth/2,scr.scrollHeight>scr.clientHeight]})()");print(r)
    g.evaluate("()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];E.gainArt(r,'portrait');r.stage='map';__t.go()}");g.wait_for_timeout(300);g.locator('#scr .go').last.tap();g.wait_for_timeout(1200)
    for i,t in ((1,30.6),(2,90.6)):
        g.evaluate("t=>{while(__t.B.t<t){for(const e of __t.B.ents)if(e.kind=='tower')e.hp=e.max;E.step(__t.B,1/30)}}",t);g.wait_for_timeout(500);g.screenshot(path=f'x{i}.png')
    q=b.new_page(viewport={'width':1280,'height':760});fonts(q);q.goto((R/'test.html').as_uri());q.wait_for_timeout(900);q.screenshot(path='x3.png');print(er);b.close()
m=Image.new('RGB',(1170+1280,760))
for i in range(4): m.paste(Image.open(f'x{i}.png').convert('RGB'),(i*390,0))
m.save('xm.png')
