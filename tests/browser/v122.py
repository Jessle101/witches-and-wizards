# v122: Open Shelf. Every artifact slot is on the screen, can be tapped, sold and swapped, with 5, 8, 10 and 16 slots, on phones and PC
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,x if not c else '',flush=True)
A=['oak','whetstone','quiver','tailwind','trowel','counter','appeal','fullcourt','headstart','smart','pump','binder','favor','greedy','dice','peasant']
RUN="""([rel,galore,arts,x])=>{const r=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.at=3;r.coins=500;r.relics=[];r.shut=[];if(rel)E.takeRelic(r,'openshelf');if(galore)r.galore=1;for(const k of arts)E.gainArt(r,k);r.queue=[];r.stage='shop';E.stock(r);if(x.find)r.queue=[{t:'find',k:x.find}];if(x.relic)r.queue=[{t:'relic',opts:['openshelf','greedy','bigbinder']}];if(x.sig){r.stage='chest';r.chest={boss:1,from:E.SIG[x.sig],sig:x.sig,open:0,kind:'supernova',coins:10}}for(const k of ['buy','sell','roll'])__t.opt(k)&&(__t.ui.opt={...(__t.ui.opt||{}),[k]:0});__t.run=r;__t.go()}"""
# where each slot is, and whether a finger on its middle would reach it
LOOK="""()=>{const L=[...document.querySelectorAll('.rack .gslot')];return L.map(e=>{e.scrollIntoView({block:'center'});const q=e.getBoundingClientRect(),h=document.elementFromPoint(q.x+q.width/2,q.y+q.height/2);return{x:q.x,y:q.y+document.getElementById('scr').scrollTop,w:q.width,h:q.height,boss:e.classList.contains('top6'),full:e.tagName=='BUTTON',hit:!!h&&(h==e||e.contains(h))}})}"""
def tidy(L,w):
    for i,a in enumerate(L):
        if a['x']<0 or a['x']+a['w']>w+.5:return f'{i} is off the screen'
        if a['w']<39 or a['h']<44:return f"{i} is too small, {a['w']:.0f} x {a['h']:.0f}"
        for j,c in enumerate(L[:i]):
            if a['x']<c['x']+c['w']-.5 and c['x']<a['x']+a['w']-.5 and a['y']<c['y']+c['h']-.5 and c['y']<a['y']+a['h']-.5:return f'{j} and {i} overlap'
    return ''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);er=[]
    for name,w,h,touch in(('phone',390,844,1),('small phone',360,640,1),('smallest phone',320,568,1),('phone on its side',844,390,1),('tablet',768,1024,1),('tablet on its side',1024,768,1),('PC 1240',1240,700,0),('PC 1440',1440,900,0),('PC 1920',1920,1080,0)):
        g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(touch),is_mobile=bool(touch)).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(6000);g.add_init_script("try{sessionStorage.setItem('ww-guest','Guest_1234');sessionStorage.setItem('ww-guest-on','1');sessionStorage.setItem('ww-in','1')}catch{}")
        g.goto((R/'test.html').as_uri());g.wait_for_timeout(900);J=g.evaluate;tap=lambda q:(q.scroll_into_view_if_needed(),q.tap() if touch else q.click())
        for rel,gal,n,s in((0,0,5,1),(1,0,8,1),(0,1,10,2),(1,1,16,2)):
            for where,x in(('shop',{}),('New Artifact',{'find':'lookglass'}),('what a boss leaves',{'sig':'tongue'})):
                J(RUN,[rel,gal,A[:n]+['spade','nails'][:s],x]);g.wait_for_timeout(260);L=J(LOOK);t=f'{name}, {where}: {n} slots and {s} for bosses'
                ok(t,len([a for a in L if not a['boss']])==n and len([a for a in L if a['boss']])==s and all(a['full'] for a in L),[(a['boss'],a['full']) for a in L]);e=tidy(L,w);ok(t+', laid out',not e,e);ok(t+', all in reach',all(a['hit'] or a['boss'] and where=='New Artifact' for a in L),[i for i,a in enumerate(L) if not a['hit']])
                if n==8 and name in('phone','PC 1440'):J("document.querySelector('.rack').scrollIntoView({block:'center'})");g.screenshot(path=f"/tmp/w_{name.replace(' ','')}_{where.split()[0]}.png")
        if name not in('phone','PC 1440'):continue
        # the whole way: take the relic, buy up to 8, read, sell, swap, reload
        J(RUN,[0,0,A[:5],{'relic':1}]);g.wait_for_timeout(500);tap(g.locator('#scr :text("Open Shelf")').first);g.wait_for_timeout(250);go=g.locator('#scr .go');go.count() and tap(go.first);g.wait_for_timeout(700)
        ok(f'{name}: Open Shelf taken, 3 empty slots at once',J("()=>E.holds_(__t.run,'openshelf')&&document.querySelectorAll('.rack i.gslot:not(.top6)').length")==3,J("()=>[__t.run.relics,__t.run.stage,document.querySelectorAll('.rack .gslot').length]"))
        for i in range(5,8):
            J("k=>{const o=__t.run.shop.find(o=>o.p=='gem');o.k=k;o.sold=0;o.hold=0;__t.shop()}",A[i]);tap(g.locator('.gems .buy').first);g.wait_for_timeout(1500);k=J("i=>[__t.run.arts.length,__t.run.arts[i]?.k,document.querySelectorAll('.rack .gslot:not(.top6)')[i]?.dataset.a,document.querySelector('.ttl span').textContent]",i)
            ok(f'{name}: artifact {i+1} bought and in slot {i+1}',k==[i+1,A[i],str(i),f'{i+1} of 8'],k)
        J("()=>{const o=__t.run.shop.find(o=>o.p=='gem');o.k='peasant';o.sold=0;__t.shop()}");tap(g.locator('.gems .buy').first);g.wait_for_timeout(400);t=g.locator('#scr').inner_text();ok(f'{name}: a 9th does not fit','All 8 slots are full' in t and J('__t.run.arts.length')==8,t[:200])
        g.wait_for_timeout(2700);tap(g.locator('.rack [data-a="6"]'));g.wait_for_timeout(400);t=g.locator('#sheet').inner_text();N=J("k=>E.GEMS[k][1]",A[6]);ok(f'{name}: tapping the 7th tells you about it',N in t and 'Sell for' in t,t)
        c=J('__t.run.coins');tap(g.locator('#sheet #sell'));g.wait_for_timeout(300);g.locator('#ask [data-yes]').count() and g.locator('#ask [data-yes]').click();g.wait_for_timeout(700);ok(f'{name}: the 7th can be sold',J("k=>__t.run.arts.length==7&&!__t.run.arts.some(a=>a.k==k)",A[6]) and J('__t.run.coins')>c,J('__t.run.arts.map(a=>a.k)'))
        J(RUN,[1,0,A[:8]+['spade'],{'find':'dice'}]);g.wait_for_timeout(500);tap(g.locator('.rack [data-x="7"]'));g.wait_for_timeout(250);t=g.locator('#scr .go').inner_text();ok(f'{name}: the 8th can be picked to swap','Swap Out '+J("k=>E.GEMS[k][1]",A[7])==t,t);tap(g.locator('#scr .go'));g.wait_for_timeout(300);g.locator('#ask [data-yes]').count() and g.locator('#ask [data-yes]').click();g.wait_for_timeout(700);ok(f'{name}: and is swapped',J("k=>__t.run.arts.length==9&&__t.run.arts.some(a=>a.k=='dice')&&!__t.run.arts.some(a=>a.k==k)",A[7]),J('__t.run.arts.map(a=>a.k)'))
        J(RUN,[1,0,A[:8]+['spade'],{'sig':'tongue'}]);g.wait_for_timeout(700);tap(g.locator('.rack [data-x="5"]'));g.wait_for_timeout(250);tap(g.locator('#scr .go'));g.wait_for_timeout(300);g.locator('#ask [data-yes]').count() and g.locator('#ask [data-yes]').click();g.wait_for_timeout(700);ok(f"{name}: a boss artifact can take the 6th one's place",J("k=>__t.run.arts.length==9&&__t.run.arts.some(a=>a.k=='tongue')&&!__t.run.arts.some(a=>a.k==k)",A[5]),J('__t.run.arts.map(a=>a.k)'))
        # a guest keeps nothing, so this part is played without one: close the game in the shop, open it again and tap Continue
        g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(touch),is_mobile=bool(touch)).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(6000);g.add_init_script("sessionStorage.setItem('ww-in',1)");g.goto((R/'test.html').as_uri());g.wait_for_timeout(900)
        g.evaluate(RUN,[1,0,A[:8],{}]);g.wait_for_timeout(300);g.evaluate('__t.save()');g.reload();g.wait_for_timeout(1100);tap(g.get_by_text('Continue').first);g.wait_for_timeout(900);n=g.locator('.rack button.gslot').count();ok(f'{name}: all 8 are there after closing the game',n==8,n)
    ok('no errors',not er,er);print('failed',bad);sys.exit(bad>0)
