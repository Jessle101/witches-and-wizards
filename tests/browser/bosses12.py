# The twelve bosses on the screens: twelve bosses, the Dealer's contract, webbed hand cards, the strip above the arena, and the boss pages of the Library, on phones and PC
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,x if not c else '',flush=True)
NEW=['weaver','glutton','minotaur','clockmaker','dealer']
# stands in front of a boss: k = which, at = round, p = prestige
RUN="""x=>{const r=E.newRun('squire',x.mode||'apprentice');E.pickDeck(r,0);r.queue=[];r.prestige=x.p||0;r.at=x.at;r.coins=90;r.arts=[];r.stage='map';let c=0;do r.foes=E.rollFoes(r.prestige,null);while(r.foes[x.at].boss!=x.k&&++c<9000);r.fd=null;r.used={[r.deck[0]]:9};if(x.art)E.gainArt(r,x.art);__t.ui.opt={...(__t.ui.opt||{}),scene:0};__t.run=r;__t.go()}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking','--disable-component-update','--disable-sync']);er=[]
    for name,w,h,touch in(('phone',390,844,1),('small phone',320,568,1),('PC',1440,900,0)):
        g=b.new_context(viewport={'width':w,'height':h},has_touch=bool(touch),is_mobile=bool(touch)).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]))
        g.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:','blob:')) else r.abort());fonts(g);g.set_default_timeout(7000);g.add_init_script('window.WebSocket=class{constructor(){this.readyState=3}send(){}close(){}}');g.add_init_script("try{sessionStorage.setItem('ww-guest','Guest_1234');sessionStorage.setItem('ww-guest-on','1');sessionStorage.setItem('ww-in','1')}catch{}")
        g.goto((R/'test.html').as_uri());g.wait_for_timeout(900);J=g.evaluate;tap=lambda q:(q.scroll_into_view_if_needed(),q.tap() if touch else q.click());text=lambda:' '.join(g.locator('#scr').inner_text().split());wide=lambda:J("()=>document.documentElement.scrollWidth-innerWidth")
        # the contract
        J(RUN,dict(k='dealer',at=8));g.wait_for_timeout(900);t=text();P=g.locator('#scr .pact');ok(f'{name}: the Dealer wants a signature first',P.count()==3 and 'Sign a Contract' in t and 'Choose 1 of 3' in t,t[:300]);ok(f'{name}: and it fits',wide()<=0,wide());ok(f'{name}: one pays nothing, one 20 and one 40',[x in t for x in('Pays nothing','Pays 20 coins if you win','Pays 40 coins if you win')]==[True]*3,t[:700])
        ok(f'{name}: nothing to sign by accident',g.locator('#scr .go').is_disabled());tap(P.nth(1));g.wait_for_timeout(250);ok(f'{name}: the button says what',g.locator('#scr .go').inner_text().startswith('Sign for '));want=J("()=>__t.run.queue[0].opts[1]")
        g.screenshot(path=f'/tmp/bosses12_{name.replace(" ","_")}_pact.png')
        tap(g.locator('#scr .go'));g.wait_for_timeout(900);ok(f'{name}: it is signed',J("()=>__t.run.pact.o")==want);t=text();ok(f'{name}: and the fight screen remembers it','You Signed' in t,t[:500]);ok(f'{name}: asked once',J("()=>!__t.run.queue.length"))
        J("()=>{__t.save();__t.load&&__t.load();__t.go()}");g.wait_for_timeout(500);ok(f'{name}: still signed after loading',J("()=>JSON.stringify(__t.run.pact?.o)")==J("o=>JSON.stringify(o)",want))
        J(RUN,dict(k='dealer',at=8,art='bossreveal'));g.wait_for_timeout(900);ok(f'{name}: with Boss Reveal you may walk away',g.locator('#away').count()==1);tap(g.locator('#away'));g.wait_for_timeout(600);ok(f'{name}: and nothing is signed',J("()=>__t.run.pact.o")is None and 'He has nothing on you' in text(),text()[:400])
        # winning with a signed contract: the coins are on the page with the rewards, with a name
        J(RUN,dict(k='dealer',at=8));g.wait_for_timeout(300);J("()=>{const r=__t.run;E.choose(r,2);r.queue=[];E.winRound(r,{t:100,ents:['l','r','k'].map(at=>({s:0,at,kind:'tower',hp:80,max:100})),had:[3,3],over:{win:true,how:'x',late:0},once:{},sides:[{used:{},kills:0,gold:0},{used:{}}]});r.chest.sig=null;E.openChest(r);E.emptyChest(r);let n=0;while(r.queue.length&&n++<60)r.queue.shift();__t.go()}");g.wait_for_timeout(700);t=text();ok(f'{name}: 40 coins from his contract on the rewards page','+40 from His Contract' in t,t[:500])
        # before every new boss
        for k in NEW:
            for at,pr in([(2,0),(5,4)] if k in('weaver','glutton','minotaur') else [(8,0),(8,3)]):
                J(RUN,dict(k=k,at=at,p=pr));g.wait_for_timeout(300)
                while g.locator('#scr .pact').count():J("()=>{E.choose(__t.run,0);__t.go()}");g.wait_for_timeout(300)
                J("()=>document.querySelectorAll('#scr details').forEach(d=>d.open=true)");t=text();N=J("k=>[E.BOSS[k].n,E.BOSS[k].hand,E.BOSS[k].field]",k);ok(f'{name}: {k} at prestige {pr}',N[0] in t and N[1] in t and (at==2 and pr==0 or N[2] in t) and 'undefined' not in t and 'NaN' not in t and wide()<=0,(wide(),t[:400]));ok(f'{name}: {k} {"has" if pr>2 else "has no"} Boss Fury',('Boss Fury' in t)==(J("()=>E.levelOf(__t.run)")>=6))
        # in the arena
        for k,at in(('weaver',5),('glutton',5),('minotaur',5),('clockmaker',8),('dealer',8)):
            J(RUN,dict(k=k,at=at));g.wait_for_timeout(200);J("()=>{const r=__t.run;if(r.queue[0]?.t=='pact')E.choose(r,0);r.queue=[];__t.ui.hush=1;__t.fight()}");g.wait_for_timeout(900)
            for _ in range(50): # the entrance comes first, and the clock only starts after it
                if J("()=>__t.live&&__t.B.t>.1"):break
                g.wait_for_timeout(300)
            r=J("""k=>{const B=__t.B;B.sides[1].ai=B.sides[1].smart=false;B.waves=[];B.rule={...B.rule,on:1,at:B.t};if(k=='weaver'){for(const i of [0,1]){B.sides[0].hand[i]=E.entry('knight');B.sides[0].nectar=10;B.sides[0].wait[i]=0;E.play(B,0,i,90+i*60,470)}}if(k=='glutton')B.rule.feed=4;if(k=='minotaur')B.rule.horn=.1;if(k=='clockmaker')B.rule.hour=B.num.hours-1;if(k=='dealer')B.rule.stake=.1;return B.rules}""",k);g.wait_for_timeout(700)
            s=J("()=>[...document.querySelectorAll('#rule>div')].map(d=>d.textContent)");h=J("()=>[...document.querySelectorAll('#hand .card')].map(c=>c.className+'|'+(c.querySelector('.hx')?.textContent||''))")
            if k=='weaver':ok(f'{name}: two webbed places, with the seconds left',sum('webbed' in c and c.split('|')[1].isdigit() for c in h)==2,h);ok(f'{name}: the strip counts them','2 of 3 places webbed' in s[0] or '2 places webbed' in s[0],s)
            if k=='glutton':ok(f'{name}: the strip says he is about to bite',any(x in s[0] for x in('Bites your tower in','Eats ')),s)
            if k=='minotaur':ok(f'{name}: the strip says which lane','Charging down the' in s[0] or 'Charges ' in s[0],s)
            if k=='clockmaker':ok(f'{name}: the strip counts the cards','Strikes with your next card' in s[0],s)
            if k=='dealer':ok(f'{name}: the strip shows the signature and the stakes','Signed: ' in s[0] and '% damage' in s[1],s)
            g.screenshot(path=f'/tmp/bosses12_{name.replace(" ","_")}_{k}.png');g.reload();g.wait_for_timeout(900)
        # the Library
        J("()=>{__t.run=null;__t.seen=new Set([...__t.every(),...Object.keys(E.BOSS).map(k=>'b:'+k)]);__t.ui.fallen=Object.fromEntries(Object.keys(E.BOSS).map(k=>[k,3]));__t.library(true)}");g.wait_for_timeout(500);tap(g.locator('[data-s=bosses]'));g.wait_for_timeout(300);ok(f'{name}: twelve bosses in the Library',g.locator('#lib [data-k^="b:"]').count()==12)
        for k in NEW:
            tap(g.locator(f'#lib [data-k="b:{k}"]'));g.wait_for_timeout(200)
            for lv in(1,8):
                tap(g.locator(f'#file [data-flv="{lv}"]'));g.wait_for_timeout(120);t=' '.join(g.locator('#file').inner_text().split());ok(f'{name}: the file of {k} at level {lv}',J("k=>E.BOSS[k].hand",k) in t and ('Boss Fury' in t)==(lv==8) and ('The arena effect starts at level 2' in t)==(lv==1) and 'undefined' not in t and 'NaN' not in t and wide()<=0,t[:300])
        tap(g.locator('#chips [data-t=fallen]'));g.wait_for_timeout(300);ok(f'{name}: twelve stories',J("()=>document.querySelector('.told').textContent").startswith('12 of 12'),J("()=>document.querySelector('.told').textContent"));ok(f'{name}: they fit',wide()<=0,wide())
        tap(g.locator('#chips [data-t=guide]'));g.wait_for_timeout(300);t=text();ok(f'{name}: how bosses work','There are 12 bosses, 6 for rounds 3 and 6 and 6 for round 9' in t,t[:900])
        g.context.close()
    ok('no errors',not er,er[:4]);print('failed',bad);sys.exit(bad>0)
