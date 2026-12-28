# ui.finals counts wins over the round 9 boss by prestige, and never those of Watch a Bot.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0;c=None
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,'' if c else x)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    def page(new=1):
        global c
        if new:c=b.new_context(viewport={'width':390,'height':760})
        g=c.new_page();g.on('pageerror',lambda x:er.append(str(x)[:200]));fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900);return g
    def win(g,pr,at,over='{win:true,how:"x"}',c='squire',m='apprentice'):
        g.evaluate("([p,a,c,m])=>{const r=E.newRun(c,m);E.pickDeck(r,0);r.queue=[];r.prestige=p;r.at=a;r.stage='map';__t.run=r;__t.B=null;__t.map();__t.fight()}",[pr,at,c,m])
        for i in range(60):
            g.wait_for_timeout(200)
            if g.evaluate("!!__t.B"):break
            g.mouse.click(195,380)
        g.wait_for_timeout(300);g.evaluate(f"__t.B.over={over}")
        for i in range(60):
            g.wait_for_timeout(200)
            if g.evaluate("__t.run.stage")=='chest':break
        return g.evaluate("(__t.save(),JSON.stringify(JSON.parse(localStorage.getItem('witches-and-wizards-2')).ui.finals||{}))")
    g=page();ok('a usual round does not count',win(g,0,0)=='{}');g=page(0);z=win(g,0,8);ok('first final boss',z=='{"0":1}',z)
    g=page(0);ok('an earlier boss does not count',win(g,1,2)=='{"0":1}');g=page(0);win(g,1,8);g=page(0);z=win(g,1,8);ok('adds up under its own prestige after closing the game',z=='{"0":1,"1":2}',z)
    g=page(0);g.get_by_text('Watch a Bot').first.click();g.wait_for_timeout(800);win(g,1,8);z=g.evaluate("JSON.stringify(__t.ui.finals)");ok('Watch a Bot never counts',z=='{"0":1,"1":2}',z)
    dogs=lambda g:g.evaluate('__t.ui.dogs??null')
    g=page();win(g,0,8);ok('only the Underdog counts for VIP',dogs(g) is None,dogs(g));g=page(0);win(g,0,8,c='underdog',m='novice');ok('not on Novice',dogs(g) is None,dogs(g));g=page(0);win(g,0,8,c='underdog');g=page(0);win(g,0,8,c='underdog',m='master');ok('Underdog wins add up',dogs(g)==2,dogs(g))
    g=page(0);g.evaluate("()=>{delete __t.ui.dogs;__t.save()}");win(g,0,8,c='underdog');ok('an older win counts as the first',dogs(g)==2,dogs(g))
    ok('no errors',not er,er);b.close()
print('failed',bad);sys.exit(bad>0)
