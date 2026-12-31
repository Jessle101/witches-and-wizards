# v124 on the screens: how many cards Ken takes, 3 families in the Family Tree, what Soul Trade hands over, on phones and PC
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,x if not c else '',flush=True)
RUN="""x=>{const r=E.newRun('paladin',x.mode||'apprentice');E.pickDeck(r,0);r.queue=[];r.prestige=x.p||0;r.at=x.at??3;r.coins=90;r.stage=x.stage||'shop';if(x.ken){r.foes[8]={...r.foes[8],...E.kenDeck(),boss:'kengreat',n:'kengreat',c:'ken'};r.fd=null}if(r.stage=='shop')E.stock(r);if(x.read){for(const e of r.own.slice(0,3)){e.buff=10;for(const k of ['swift','lucky','wings'].filter(k=>E.suits(e.id,k)).slice(0,2))e[k]=1}r.queue=[{t:'pick',k:'grimoire',p:'grimoire',opts:['gr_'+x.read],left:1}];E.choose(r,0)}__t.run=r;__t.go()}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);er=[]
    for name,w,h,touch in(('phone',390,844,1),('small phone',320,568,1),('PC',1440,900,0)):
        g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(touch),is_mobile=bool(touch)).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(7000);g.add_init_script("try{sessionStorage.setItem('ww-guest','Guest_1234');sessionStorage.setItem('ww-guest-on','1');sessionStorage.setItem('ww-in','1')}catch{}")
        g.goto((R/'test.html').as_uri());g.wait_for_timeout(900);J=g.evaluate;tap=lambda q:(q.scroll_into_view_if_needed(),q.tap() if touch else q.click());text=lambda:' '.join(g.locator('#scr').inner_text().split());wide=lambda:J("()=>document.documentElement.scrollWidth-innerWidth")
        for mode,pr,n in(('apprentice',0,2),('apprentice',2,3),('apprentice',3,4),('novice',1,2),('novice',4,4),('extreme',1,3),('extreme',2,4)):
            J(RUN,dict(p=pr,at=8,stage='map',mode=mode,ken=1));g.wait_for_timeout(500);t=text();m=J("()=>__t.run.own.filter(e=>e.gob).length");ok(f'{name}: on {mode}, prestige {pr}, he drafts {n}',m==n and 'Drafted by Ken the Great' in t,(m,t[:200]));tap(g.locator('#scr .go').first);g.wait_for_timeout(500);J("()=>document.querySelectorAll('#scr details').forEach(d=>d.open=true)");g.wait_for_timeout(100);t=text();ok(f'{name}: on {mode}, prestige {pr}, Ken takes {n}',f'{n} of your cards turn into plain Leprechauns' in t,t[:700])
        J(RUN,dict(read='tree'));g.wait_for_timeout(500);t=text();n=g.locator('#scr .pick[data-f]').count();ok(f'{name}: the Family Tree shows 3 families',n==3 and 'Choose 1 of 3 families' in t and 'Never Elder Dragons' in t,(n,t[:300]));ok(f'{name}: and fits',wide()<=0,wide())
        if name!='small phone':g.screenshot(path=f'/tmp/v124_{name}_tree.png')
        J("()=>{if(__t.opt('use'))__t.ui.opt={...(__t.ui.opt||{}),use:0}}");tap(g.locator('#scr .pick[data-f]').first);g.wait_for_timeout(500);t=text();ok(f'{name}: then 3 cards of it',g.locator('#scr .card, #scr .pick, #scr .opt').count()>=3 and 'Family Tree' in t,t[:200])
        J(RUN,dict(read='soul'));g.wait_for_timeout(400);tap(g.locator('#scr button[data-k], #scr .pick, #scr button.card').first);g.wait_for_timeout(200);tap(g.locator('#scr .go').first);g.wait_for_timeout(500);y=g.locator('#ask [data-yes]:visible');y.count() and tap(y.first);g.wait_for_timeout(300);tap(g.locator('#scr button.card').first);g.wait_for_timeout(200);t=text();ok(f'{name}: Soul Trade says what a card gains','It gains' in t and 'undefined' not in t,t[:400]);ok(f'{name}: Soul Trade fits',wide()<=0,wide())
        if name=='phone':g.screenshot(path='/tmp/v124_soul.png')
        J("()=>{__t.run=null;__t.seen=new Set(__t.every());__t.library()}");g.wait_for_timeout(700)
        t=J("()=>[E.BOSS.kengreat.rule(E.numbers(3)),E.GRIMS.gr_tree[1],E.C.nccount.d,E.C.dehound.d,E.EVOS.stormdragon.join?E.EVOS.stormdragon.join():JSON.stringify(E.EVOS.stormdragon)]");ok(f'{name}: the words',t[0].startswith('Before the fight, 2 of your cards') and 'He takes 4 from Prestige 4 on Novice, 3 on Apprentice, and 2 on Master and Extreme.' in t[0],t)
    ok('no errors',not er,er);print('failed',bad);sys.exit(bad>0)
