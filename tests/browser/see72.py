from playwright.sync_api import sync_playwright
from look import fonts,R
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(5000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(500)
    g.evaluate("()=>{__t.seen=new Set(__t.every().filter((_,i)=>i%3));__t.library()}");g.locator('[data-s=all]').tap();g.wait_for_timeout(700)
    F=g.locator('.evofold');vis=lambda:g.evaluate("[...document.querySelectorAll('[data-k^=\"v:\"],[data-k^=\"w:\"]')].filter(e=>e.checkVisibility()).length")
    print(F.count(),F.all_inner_texts(),'shown',vis());F.nth(0).scroll_into_view_if_needed();g.wait_for_timeout(200);g.screenshot(path='w0.png')
    F.nth(1).locator('summary').tap();g.wait_for_timeout(300);print('open',vis(),g.evaluate("[...document.querySelectorAll('.evofold *')].filter(e=>e.getBoundingClientRect().right>391).length"));F.nth(1).locator('.card').nth(1).tap();g.wait_for_timeout(300);print(g.locator('#sheet').inner_text()[:60]);g.screenshot(path='w1.png')
    g.select_option('#by','az');g.wait_for_timeout(500);print('after sort open',vis());F.nth(0).locator('summary').tap();g.wait_for_timeout(300);print('both',vis());F.nth(0).scroll_into_view_if_needed();g.screenshot(path='w2.png')
    F.nth(1).locator('.card').nth(1).tap();F.nth(1).locator('summary').tap();g.wait_for_timeout(200);print('closing hides sheet',not g.locator('#sheet').is_visible())
    g.locator('#lens').tap();g.keyboard.type('dragon');g.wait_for_timeout(400);print('search folds',F.count(),g.locator('#lib h3').all_inner_texts())
    g.locator('[data-s=cards]').tap();g.locator('#evos').tap();g.wait_for_timeout(200);print('cards evos',vis(),F.count());print(er);b.close()
m=Image.new('RGB',(1170,760))
for i in range(3): m.paste(Image.open(f'w{i}.png').convert('RGB'),(i*390,0))
m.save('wm.png')
