# Reveal Everything: at the bottom of All and in search, asks once, lasts until you leave, and never changes what is unlocked.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,'' if c else x)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,h in ((390,760),(1366,768)):
        er=[];g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda x:er.append(str(x)[:200]));fonts(g);g.set_default_timeout(5000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900)
        J=g.evaluate;saved=lambda:J("[...__t.seen].sort().join()+(__t.save(),JSON.stringify(JSON.parse(localStorage.getItem('witches-and-wizards-2')).seen.sort()))")
        J("__t.settings()");g.wait_for_timeout(200);t=g.locator('#scr').inner_text();ok('Settings has no Library buttons','Reset Library' not in t and 'Reveal' not in t)
        J("__t.library()");g.wait_for_timeout(200);was=saved();n=lambda:g.locator('#lib .unseen').count()
        for s in ('cards','crew','boosts','bosses','loot','multi'):g.locator(f'[data-s={s}]').click();g.wait_for_timeout(150);ok('at the bottom of '+s,J("lib.lastElementChild.id")=='bare')
        g.locator('[data-s=all]').click();g.wait_for_timeout(300);ok('last thing under All',J("lib.lastElementChild.id")=='bare' and g.locator('#lib #bare').is_visible());shut=n();ok('locked ones are gray',shut>300,shut)
        g.locator('#bare').scroll_into_view_if_needed();g.screenshot(path=f'/tmp/rv{w}_0.png');g.locator('#bare').click();g.wait_for_timeout(200);g.screenshot(path=f'/tmp/rv{w}_1.png');g.locator('#no').click();g.wait_for_timeout(300);ok('No changes nothing',n()==shut)
        g.locator('#lens').click();g.locator('#hunt').fill('reveal');g.wait_for_timeout(400);ok('found by search',g.locator('#bare').count()==1);g.locator('#bare').click();g.locator('#yes').click();g.wait_for_timeout(400)
        g.locator('[data-s=all]').click();g.wait_for_timeout(300);ok('one question, then everything shows',n()==0 and g.locator('#bare').count()==0,n());g.screenshot(path=f'/tmp/rv{w}_2.png')
        g.locator('[data-k="megaknight"]').click();g.wait_for_timeout(150);ok('details show','Mega Knight' in g.locator('#sheet').inner_text())
        g.locator('#lens').click();g.locator('#hunt').fill('mega knight');g.wait_for_timeout(400);ok('search finds locked cards',g.locator('[data-k="megaknight"]').count()==1);ok('nothing was unlocked',saved()==was)
        # closing the game while everything shows, and what the account and the apps count
        J("dispatchEvent(new Event('pagehide'))");g.reload();g.wait_for_timeout(900);ok('closing the game while revealed keeps only the real ones',saved()==was);J("__t.library()");g.locator('[data-s=all]').click();g.wait_for_timeout(300);ok('gray after closing the game',n()==shut)
        g.locator('#bare').click();g.locator('#yes').click();g.wait_for_timeout(300);g.locator('#ptt').click();g.wait_for_timeout(300);J("__t.library()");g.wait_for_timeout(300);g.locator('[data-s=all]').click();g.wait_for_timeout(300);ok('gray again after leaving',n()==shut,n());ok('progress is the same',saved()==was);ok('no errors',not er,er)
print('failed',bad);sys.exit(bad>0)
