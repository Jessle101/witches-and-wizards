from look import R
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_page(viewport={'width':390,'height':900});g.on('pageerror',lambda x:er.append(str(x)[:300]));g.goto((R/'test.html').as_uri());g.wait_for_timeout(500);g.evaluate("()=>{__t.seen=new Set(__t.every());__t.library()}");g.locator('[data-s=crew]').click()
    for k in ('c:cannoneer','c:royalchef'): g.locator(f'[data-k="{k}"]').click();g.wait_for_timeout(100);print(g.locator('#sheet').inner_text().replace('\n',' | '))
    g.locator('#evos').click();g.locator('[data-k="w:royalchef"]').click();g.wait_for_timeout(100);print(g.locator('#sheet').inner_text());print(er);b.close()
