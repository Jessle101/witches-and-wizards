# v115: rare visitors on screen, their prizes, the stats list and the 11 achievements. A guest session gets past the login
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,x if not c else '',flush=True)
LIST=json.loads((R/'reference/achievements.json').read_text())
MEET="([k,at])=>{const r=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.at=at;r.stage='map';r.nope=['knight','giant','zap','archers','wizard','witch'].filter(k=>!r.own.some(e=>e.id==k));E.meetGuest(r,k);__t.run=r;__t.map()}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);er=[]
    for name,w,h in(('phone',390,844),('small',360,640),('pc',1366,768)):
        g=b.new_context(viewport={'width':w,'height':h}).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.add_init_script("try{sessionStorage.setItem('ww-guest','Guest_1234');sessionStorage.setItem('ww-guest-on','1');sessionStorage.setItem('ww-in','1')}catch{}")
        g.goto((R/'test.html').as_uri());g.wait_for_timeout(1300);J=g.evaluate
        for k in J('Object.keys(E.GUESTS)'):
            J(MEET,[k,3]);g.wait_for_timeout(350);t=g.locator('#scr').inner_text();T=J('k=>E.GUESTS[k]',k)
            ok(f'{name} {k}',all(q in t for q in('Rare Visitor','Their rule','If you win',T['n'],T['plan'],T['prize'],T['hi'])) and J("()=>{const s=document.getElementById('scr');return s.scrollWidth<=s.clientWidth+1}"),t[:300]);g.screenshot(path=f'/tmp/v_{name}_{k}.png')
        if name!='phone':continue
        def fight(k,at,t,lost=0,late=0):
            J(MEET,[k,at]) if k.startswith('v_') else J("([k,at])=>{const r=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.at=at;r.stage='map';const N=E.NPCS[k];r.foes[at]={npc:k,n:N.n,i:k,c:'towerprincess',d:E.npcDeck(N),h:N.tip};__t.run=r;__t.map()}",[k,at])
            J("()=>__t.fight()");J("([t,lost,late])=>{const B=__t.B;B.t=t;if(lost)B.ents.find(e=>e.kind=='tower'&&e.s==0&&e.at=='l').hp=0;B.over={win:true,late,how:'x'};__t.scoreBattle(B.over);__t.award()}",[t,lost,late])
        A=lambda:set(J("()=>Object.keys(__t.ui.ach||{})"));J("()=>{__t.ui.ach={}}")
        fight('v_shadow',3,60,late=1);ok('running out of time does not count',not A()&{'ownworstenemy','unexpectedguest'},A())
        fight('v_shadow',3,60);ok('My Own Worst Enemy, Unexpected Guest',{'ownworstenemy','unexpectedguest'}<=A(),A())
        fight('v_nick',3,120);ok('too slow for Speed Limit','speedlimit' not in A());fight('v_nick',3,70);ok('Speed Limit','speedlimit' in A())
        fight('v_duke',3,60,1);ok('lost a tower: no Four of a Kind','fourofakind' not in A());fight('v_duke',3,60);ok('Four of a Kind','fourofakind' in A())
        fight('v_keeper',3,60);fight('v_gambler',3,60);ok('two more',{'sleepingdragons','calledbluff'}<=A() and 'guestlist' not in A());fight('v_collector',3,60);ok('all six',{'secondthoughts','guestlist'}<=A())
        for i in range(3):ok(f'Doctor Bile {i}','cleanbill' not in A());fight('bile',3,60)
        ok('Clean Bill of Health','cleanbill' in A());N=J('Object.keys(E.NPCS)')
        for i,k in enumerate([k for k in N if k!='bile']):
            fight(k,3,60)
            if i==7:ok('9 are not enough','newfaces' not in A())
            if i==8:ok('New Faces','newfaces' in A())
            if i==33:ok("35 are not enough",'whoswho' not in A())
        ok("Who's Who",'whoswho' in A())
        # the prize of a real win, through the screens
        J(MEET,['v_collector',3]);J("()=>__t.fight()");g.wait_for_timeout(1200);J("()=>{__t.B.t=60;__t.B.over={win:true,how:'You broke their Main Castle'}}");g.wait_for_timeout(4500);t=g.locator('#scr').inner_text();ok('says goodbye','Take it back, then.' in t,t[:200])
        q=J("""()=>{const r=__t.run;E.openChest(r);E.emptyChest(r);r.queue=r.queue.filter(q=>q.p=='stash');E.choose(r);__t.go();return r.queue[0]}""");g.wait_for_timeout(600);t=g.locator('#scr').inner_text();ok("The Collector's Cards to choose from","The Collector's Cards" in t and 'Keep 1 of' in t,t[:200]);g.screenshot(path='/tmp/v_stash.png')
        J("()=>{__t.run=null;__t.title()}");g.wait_for_timeout(400);g.evaluate("()=>document.getElementById('achs').click()");g.wait_for_timeout(600);t=g.locator('#scr').inner_text();L=g.locator('.ach>div>b').all_inner_texts();ok('66 on the screen, as listed for the website',L==[a['name'] for a in LIST] and len(L)==66 and all(a['how'] in t for a in LIST),len(L))
        ok('every icon is drawn',J("()=>[...document.querySelectorAll('.ach canvas')].every(c=>{const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return d.some((v,i)=>i%4==3&&v>99)})"));J("()=>[...document.querySelectorAll('.ach>div>b')].find(x=>x.textContent=='My Own Worst Enemy').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path='/tmp/v_ach.png')
        J("()=>{__t.title();document.getElementById('stats').click()}");g.wait_for_timeout(300);J("()=>[...document.querySelectorAll('button')].find(b=>b.textContent.trim()=='Opponents')?.click()");g.wait_for_timeout(500);t=g.locator('#scr').inner_text();ok('Rare Visitors in the stats','Rare Visitors' in t and 'The Duke of Four' in t,t[:200]);J("()=>[...document.querySelectorAll('h2,h3,h4')].find(x=>x.textContent=='Rare Visitors')?.scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path='/tmp/v_stats.png')
    ok('no errors',not er,er[:3]);print('failed',bad);sys.exit(bad>0)
