# v123: the run economy on the screens. Every price, time and percentage a player reads is the one the game uses, on phones and PC
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,x if not c else '',flush=True)
RUN="""x=>{const r=E.newRun(x.cls||'squire',x.mode||'apprentice');E.pickDeck(r,0);r.queue=[];r.prestige=x.p||0;r.foes=E.rollFoes(r.prestige,null,[],E.modeOf(r).ahead||0);r.at=x.at??3;r.coins=x.coins??500;r.fd=null;r.stage=x.stage||'shop';if(r.stage=='shop'){r.own.push(...E.POOL.filter(k=>!r.own.some(e=>e.id==k)).slice(0,5).map(E.entry));E.stock(r)}for(const k of ['buy','sell','roll'])__t.opt(k)&&(__t.ui.opt={...(__t.ui.opt||{}),[k]:0});__t.run=r;__t.go()}"""
WIDE="()=>document.documentElement.scrollWidth-innerWidth"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);er=[]
    for name,w,h,touch in(('phone',390,844,1),('small phone',320,568,1),('phone on its side',844,390,1),('PC',1440,900,0)):
        g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(touch),is_mobile=bool(touch)).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(7000);g.add_init_script("try{sessionStorage.setItem('ww-guest','Guest_1234');sessionStorage.setItem('ww-guest-on','1');sessionStorage.setItem('ww-in','1')}catch{}")
        g.goto((R/'test.html').as_uri());g.wait_for_timeout(900);J=g.evaluate;tap=lambda q:(q.scroll_into_view_if_needed(),q.tap() if touch else q.click());text=lambda q='#scr':g.locator(q).first.inner_text()
        # Training: the price on the button is the price you pay, and it climbs as the help says
        for pr,L in((0,[8,12,16]),(1,[10,15,20]),(3,[14,21,28])):
            J(RUN,dict(p=pr,at=1));g.wait_for_timeout(350);t=g.locator('#train').inner_text();ok(f'{name}, prestige {pr}: Training starts at {L[0]}',t.split()==['Train',str(L[0])],t)
            for i,c in enumerate(L):
                q=g.locator('#train')
                if q.count() and q.is_visible():tap(q);g.wait_for_timeout(300)
                was=J('__t.run.coins');s=g.locator('#scr button:has-text("Spin"),#sheet button:has-text("Spin")').last;t=s.inner_text();ok(f'{name}, prestige {pr}: spin {i+1} says {c}',str(c) in t.split(),t);tap(s);g.wait_for_timeout(200);ok(f'{name}, prestige {pr}: spin {i+1} takes {c}',was-J('__t.run.coins')==c,was-J('__t.run.coins'))
                J("()=>{const r=__t.run;E.train(r,E.drillLeft(r)[0].id);__t.save();__t.go()}");g.wait_for_timeout(350)
        # every price tag in the shop
        J(RUN,dict(p=0,at=6));g.wait_for_timeout(350)
        for o,want in(('{p:"special",sold:0}',10),('{p:"enhanced",sold:0}',16),('{p:"runeS",sold:0}',16),('{p:"runeE",sold:0}',22),('{p:"grimoire",sold:0}',14),('{p:"grimoireS",sold:0}',26),('{p:"grimoireE",sold:0}',44),('{p:"hire",sold:0}',55)):
            i=J("o=>{const r=__t.run,q=eval('('+o+')'),i=r.shop.findIndex(o=>E.kindOf(o)=='pack'||o.p=='hire');r.shop[i]=q;__t.shop();return i}",o);g.wait_for_timeout(120);T=J("()=>[...document.querySelectorAll('#scr .buy')].map(e=>e.innerText.trim())");ok(f'{name}: {o[4:o.index(",")-1]} costs {want}',str(want) in T,T)
        ok(f'{name}: the shop is not wider than the screen',J(WIDE)<=0,J(WIDE))
        # the way to an opponent: how strong their towers are
        for at,pr,mode,share in((0,0,'apprentice',30),(7,0,'apprentice',48),(0,1,'apprentice',50),(7,2,'apprentice',88),(0,0,'master',33),(0,0,'extreme',38)):
            J(RUN,dict(p=pr,at=at,stage='map',mode=mode));g.wait_for_timeout(300);tap(g.locator('#theirs [data-crew]').first);g.wait_for_timeout(250);t=g.locator('#info').inner_text();ok(f'{name}: round {at+1}, prestige {pr}, {mode}: castle at {share}%',f'{share}% of a full' in t,t[:300])
        # what a run pays: when a new one takes its place, and in the words of every difficulty
        for mode,L in(('novice',[1,1,1]),('apprentice',[2,6,12]),('master',[8,24,48]),('extreme',[20,60,120])):
            for pr,n in enumerate(L,1):
                J(RUN,dict(p=pr,at=0,stage='map',mode=mode));J("()=>{__t.classes()}");g.wait_for_timeout(200);t=' '.join(text().split());ok(f'{name}: {mode}, prestige {pr} pays {n}',f'pays its {n} Prestige Point'+'s'*(n>1)+'.' in t,t[:900])
        g.wait_for_timeout(700);J("()=>{__t.run=null;__t.classes()}");g.wait_for_timeout(300) # the map still speaks for half a second
        for mode,want in(('Novice','it pays 1 Prestige Point, as long as it reached prestige 1'),('Apprentice','it pays 2 Prestige Points for prestige 1, 4 more for prestige 2, 6 more for prestige 3 and so on'),('Master','it pays 8 Prestige Points for prestige 1, 16 more for prestige 2, 24 more for prestige 3 and so on'),('Extreme','it pays 20 Prestige Points for prestige 1, 40 more for prestige 2, 60 more for prestige 3 and so on')):
            tap(g.locator(f'button:text-is("{mode}")').first);g.wait_for_timeout(200);t=' '.join(text().split());ok(f'{name}: {mode} says what it pays',want in t,t[:700])
        ok(f'{name}: the class screen is not wider than the screen',J(WIDE)<=0,J(WIDE));t=' '.join(text().split());ok(f'{name}: Merchant',"Start with 60 coins. Cost Regular Chests hold 3 fewer coins." in t,t[:200])
        # the Library
        J("()=>{__t.run=null;__t.seen=new Set(__t.every());__t.library()}");g.wait_for_timeout(300)
        def page(s,sub):
            tap(g.locator(f'[data-s="{s}"]').first);g.wait_for_timeout(200);tap(g.locator('#scr button',has_text=sub).first);g.wait_for_timeout(200);J("()=>document.querySelectorAll('details').forEach(d=>d.open=true)");g.wait_for_timeout(150);return ' '.join(text('#lib').split())
        t=page('bosses','How Bosses Work');n=J("()=>[E.mightAt('mid',5,E.MODES.novice),E.mightAt('mid',5,E.MODES.extreme),E.mightAt('mid',10)].map(x=>'+'+Math.round(x/5))")
        for s in ['the runes stop at 3 per card','In rounds 7 and 8 of the first run, their cards have +1','First run 100% 100% 30–48%','Prestige 1 120% 120% 50–68%','until Prestige 8',*n]:ok(f'{name}: the boss guide says {s}',s in t,t[-2600:])
        ok(f'{name}: no bar in the guide is longer than its frame',J("()=>[...document.querySelectorAll('.bar')].every(e=>parseFloat(e.style.getPropertyValue('--w'))<=100.01)"),J("()=>[...document.querySelectorAll('.bar')].map(e=>e.style.getPropertyValue('--w')).filter(x=>parseFloat(x)>100)"))
        t=page('loot','Chests')
        for s in ['Par is 1:00 in a regular round and 2:30 against a boss','Regular round 1:00 0:20','Boss round 2:30 0:50']:ok(f'{name}: the chest page says {s}',s in t,t[-900:])
        t=page('loot','Other')
        for s in ['It costs 55 coins','Rare 50 coins, Epic 70, Legendary 90, Champion 500','a quarter of the way toward the odds after a boss, and reach them at Prestige 4','The first spin costs 8 coins. Each one after that in the same shop costs 4 more. With every prestige, the first spin costs 2 more and each step 1 more.','Epic 20% 8 to 14 coins','Legendary 15% 14 to 26 coins','Champion 5% 28 to 45 coins','Rerolling costs 2 coins','Novice 1 1 1 Apprentice 2 6 12 Master 8 24 48 Extreme 20 60 120']:ok(f'{name}: the shop page says {s[:60]}',s in t,t[-900:])
        t=page('loot','Packs')
        for s in ['10 coins in the shop','16 coins in the shop','Choose 1 of 5 16 coins','Choose 2 of 7 22 coins','1 at random 14 coins','Choose 1 of 3 26 coins','Choose 2 of 7 44 coins']:ok(f'{name}: the pack page says {s}',s in t,t[:900])
        ok(f'{name}: the Library is not wider than the screen',J(WIDE)<=0,J(WIDE))
        if name in('phone','PC'):g.screenshot(path=f'/tmp/v123_{name}.png')
    ok('no errors',not er,er);print('failed',bad);sys.exit(bad>0)
