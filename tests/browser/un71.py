from look import R
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    for touch in (True,False):
        g=b.new_context(viewport={'width':390 if touch else 1280,'height':760},has_touch=touch,is_mobile=touch).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));g.set_default_timeout(4000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(500);g.evaluate("()=>{__t.seen=new Set(__t.every());__t.library()}")
        T=lambda q:(g.locator(q).first.tap() if touch else g.locator(q).first.click(),g.wait_for_timeout(120))
        st=lambda:(g.locator('#lib .card.sel').count(),g.locator('#sheet').is_visible())
        for s in ('cards','crew','boosts','bosses','all'):
            T(f'[data-s={s}]');a=st();T('#lib .card');c=st();f=g.locator('#file').inner_text()[:14] if g.locator('#file').count() else '';T('#lib .card');d=st();print(touch,s,'start',a,'tap',c,f,'again',d,g.locator('#file').inner_text() if g.locator('#file').count() else '')
        T('[data-s=cards]');T('[data-t=epic]');n=g.locator('#lib .card').count();T('[data-t=epic]');print('epic',n,'again',g.locator('#lib .card').count(),g.locator('[data-t=all]').get_attribute('aria-pressed'))
        T('#evos')
        if not touch: g.locator('#lib .card').nth(2).hover();g.wait_for_timeout(120);print('hover',st())
        g.mouse.move(5,5);g.wait_for_timeout(100);T('#lib .card');a=st();T('#lib .card');
        g.mouse.move(5,5);g.wait_for_timeout(100);print('evo',a,st());T('#evos')
    print(er);b.close()
