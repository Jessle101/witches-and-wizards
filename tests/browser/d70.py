from look import R
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_page(viewport={'width':390,'height':760});g.on('pageerror',lambda x:er.append(str(x)[:300]));g.goto((R/'test.html').as_uri());g.wait_for_timeout(500)
    g.evaluate("()=>{__t.ui.fallen={kengreat:1};__t.seen=new Set(__t.every());__t.library()}");g.locator('[data-s=bosses]').click();g.wait_for_timeout(200);g.locator('#lib .card').filter(has_text='Ken the Great').click();g.wait_for_timeout(200);t=g.locator('#file').inner_text();i=t.find('Drill');print(t[i-60:i+120].replace('\n',' | '),'No boss artifacts' in t)
    g.locator('[data-t=guide]').click();g.wait_for_timeout(200);print('has none' in g.evaluate("document.querySelector('#lib').textContent"));g.locator('[data-s=loot]').click();g.wait_for_timeout(200);print('has none' in g.evaluate("document.querySelector('#lib').textContent"));print(er);b.close()
