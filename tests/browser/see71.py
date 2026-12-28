from playwright.sync_api import sync_playwright
from look import fonts,R
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];n=0
    for W in (390,360):
        g=b.new_context(viewport={'width':W,'height':760},device_scale_factor=1.5,has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(5000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(500)
        g.evaluate("()=>{const L=__t.every();__t.seen=new Set(L.filter((_,i)=>i%2));__t.library()}");g.wait_for_timeout(400)
        for s in ('cards','crew','boosts','bosses','loot','multi','all'):
            g.locator(f'[data-s={s}]').tap();g.wait_for_timeout(250)
            print(W,s,'over',g.evaluate(f"[...document.querySelectorAll('#scr>div *')].filter(e=>e.getBoundingClientRect().right>{W}+1).length"),'cut',g.evaluate("[...document.querySelectorAll('.secs button,#chips button')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent)"),'list at',round(g.evaluate("document.querySelector('#lib').getBoundingClientRect().top+scr.scrollTop")))
            if W==390 and s in('cards','boosts','loot','bosses'): g.screenshot(path=f'v{n}.png');n+=1
        if W==390:
            g.evaluate("()=>{const s=__t.seen;['ken','witchcmd','royalchef'].forEach(k=>s.add('w:'+k));s.delete('w:cannoneer');__t.library()}");g.locator('[data-s=crew]').tap();g.wait_for_timeout(150);print('before',g.locator('#lib h3').all_inner_texts());g.locator('#evos').tap();g.wait_for_timeout(150);print('after',g.locator('#lib h3').all_inner_texts(),g.locator('[data-k^="w:"]').count(),g.locator('[data-k^="c:"]').count());g.locator('[data-k="w:witchcmd"]').tap();g.wait_for_timeout(200);print(g.locator('#sheet').inner_text());g.screenshot(path='v4.png');g.locator('[data-s=cards]').tap();print('cards kept',g.locator('#evos').get_attribute('aria-pressed'));g.locator('#lens').tap();g.wait_for_timeout(300);g.keyboard.type('knight');g.wait_for_timeout(400);g.screenshot(path='v5.png')
            g.evaluate("__t.classes()");g.wait_for_timeout(300);g.locator('.cls[data-k=underdog]').tap();g.wait_for_timeout(100);print(g.locator('#ok').inner_text(),g.locator('.cls.shut').count(),g.locator('.fee').count());g.screenshot(path='v6.png');g.locator('#ok').tap();g.wait_for_timeout(500);print('playing',g.evaluate("__t.run.cls"))
            g.evaluate("__t.wardrobe()");g.wait_for_timeout(600);g.locator('.kin[data-k=underdog]').tap();g.wait_for_timeout(200);print(g.locator('#sheet').inner_text()[-120:]);g.screenshot(path='v7.png')
        else: g.locator('[data-s=cards]').tap();g.wait_for_timeout(200);g.screenshot(path='v8.png')
    print('unlock',g.evaluate("()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.cmds.push('ken');r.evoCmds=['ken'];__t.save();return [...__t.seen].filter(k=>k[0]=='w')}"))
    q=b.new_page(viewport={'width':1280,'height':760});fonts(q);q.goto((R/'test.html').as_uri());q.wait_for_timeout(500);q.evaluate("()=>{__t.seen=new Set(__t.every());__t.library()}");q.wait_for_timeout(400);q.screenshot(path='v9.png')
    print(er);b.close()
m=Image.new('RGB',(1950,1520))
for i in range(9): im=Image.open(f'v{i}.png').convert('RGB');m.paste(im.resize((int(im.width*760/im.height),760)),(i%5*390,i//5*760))
m.paste(Image.open('v9.png').convert('RGB').resize((390,232)),(4*390,760));m.save('vm.png')
