from playwright.sync_api import sync_playwright
from look import fonts,R
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    g=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)[:400]));fonts(g);g.set_default_timeout(5000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(500);ev=g.evaluate
    ev("()=>{__t.seen=new Set(__t.every());__t.library()}");g.locator('#lens').tap();g.wait_for_timeout(300)
    for i,q in enumerate(('drill whistle','family portrait')):
        g.locator('#hunt').fill(q);g.wait_for_timeout(300);g.locator('#lib .card').first.tap();g.wait_for_timeout(200);g.screenshot(path=f'k{i}.png')
    g.locator('#hunt').fill('ken the great');g.wait_for_timeout(300);print(g.locator('#lib .card').all_inner_texts());g.locator('#lib .card').filter(has_text='Ken the Great').first.tap();g.wait_for_timeout(300);t=g.locator('#scr').inner_text();print('Drill Whistle' in t,'Family Portrait' in t,'No boss artifacts' in t)
    # boss chest screen, then a fight carrying both
    ev("()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.at=8;r.foes[8].boss='kengreat';const b=E.start(r);b.over={win:true,how:'x'};b.t=200;do{r.at=8;r.prestige=0;r.foes[8].boss='kengreat';E.winRound(r,b)}while(r.chest.sig!='portrait');__t.go()}");g.wait_for_timeout(3500);g.screenshot(path='k2.png')
    ev("()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];E.gainArt(r,'portrait');r.stage='map';__t.go()}");g.wait_for_timeout(300);g.locator('#scr .go').last.tap();g.wait_for_timeout(1200);ev("()=>{while(__t.B.t<31.6)E.step(__t.B,1/30)}");g.wait_for_timeout(900);g.screenshot(path='k3.png');print(er);b.close()
from PIL import Image
m=Image.new('RGB',(1840,900))
for i in range(4): m.paste(Image.open(f'k{i}.png').convert('RGB').resize((460,896)),(i*460,0))
m.save('km.png')
