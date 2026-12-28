from playwright.sync_api import sync_playwright
from look import fonts,R
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    g=b.new_context(viewport={'width':390,'height':760},device_scale_factor=1.25,has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)[:500]));fonts(g);g.set_default_timeout(5000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(700)
    g.evaluate("()=>{__t.seen=new Set(['a:dice','r:buff','r:overpowered']);__t.library()}")
    def full(name):
        h=g.evaluate("scr.firstElementChild.scrollHeight+60");g.set_viewport_size({'width':390,'height':h});g.wait_for_timeout(700);g.screenshot(path=name);g.set_viewport_size({'width':390,'height':760});g.wait_for_timeout(150)
    g.locator('[data-s=loot]').tap();g.wait_for_timeout(300);g.screenshot(path='q0.png')
    for t in ('chests','packs','more'):
        g.locator(f'[data-t={t}]').tap();g.wait_for_timeout(200);g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        if t=='chests': g.locator('[data-spd="1"]').tap();print('open kept',g.evaluate("document.querySelectorAll('details[open]').length"))
        x=g.locator('#lib').inner_text();assert 'undefined' not in x and 'NaN' not in x,x;print(t,'overflow',g.evaluate("[...document.querySelectorAll('#lib *')].filter(e=>e.getBoundingClientRect().right>391).length"));full(f'l_{t}.png')
    g.evaluate("()=>{__t.seen=new Set(__t.every());__t.library()}");g.locator('[data-s=all]').tap();g.wait_for_timeout(900);print(g.locator('#lib h3').all_inner_texts()[-26:]);g.locator('#spd [data-spd="-0.15"]').tap();print(g.locator('#spd .fold').count())
    print(er);b.close()
for t in ('chests','packs','more'):
    im=Image.open(f'l_{t}.png').convert('RGB');k=480/im.width;im=im.resize((480,int(im.height*k)));H=im.height;c=(H+3)//4;m=Image.new('RGB',(1920,c))
    for i in range(4): m.paste(im.crop((0,i*c,480,min(H,(i+1)*c))),(i*480,0))
    m.save(f'm_{t}.png');print(t,H)
