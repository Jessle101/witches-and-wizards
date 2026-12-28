# Boss rounds stay a secret, the question before the fight, Boss Reveal, centered chest rewards and the summary after the packs
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=[]
def ok(n,c,x=''):
    print('ok' if c else 'FAILED',n,x if not c else '');c or bad.append(n)
SET="const r=__t.run=E.newRun('squire','apprentice');E.pickDeck(r,0);r.queue=[];r.coins=300;r.arts=[];r.relic={p:'relic',sold:0,x:E.RELICS[0]};"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    for n,w,h in [q for q in [('ph',390,760),('pc',1366,768)] if q[0] in (sys.argv[1:] or ['ph','pc'])]:
        g=b.new_context(viewport={'width':w,'height':h}).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(5000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(1200)
        J=lambda s:g.evaluate('()=>{'+s+'}');T=lambda:g.evaluate("document.getElementById('scr').innerText+[...document.querySelectorAll('#scr [aria-label]')].map(e=>e.ariaLabel).join()+[...document.querySelectorAll('#scr canvas[data-px]')].map(e=>e.dataset.px).join()")
        def shot(k):g.screenshot(path=f'/tmp/b_{n}_{k}.png')
        NAMES=g.evaluate("Object.values(E.BOSS).map(b=>b.n.replace('The ',''))");leak=lambda:[x for x in NAMES if x.lower() in T().lower()]
        J(SET+"r.at=1;r.stage='map';__t.go()");g.wait_for_timeout(300);ok(n+' 3 skulls',g.locator('.track .sk').count()==3);ok(n+' map hides bosses',not leak(),leak())
        for i,t in [(0,'Boss Level'),(1,'Boss Level'),(2,'Final Boss')]:
            g.locator('.track .sk').nth(i).click();ok(n+' skull '+t,g.locator('#tip').inner_text()==t)
        shot('map');J("window.dispatchEvent(new Event('x'))")
        for at,q in [(2,'Are you ready to fight the Boss?'),(8,'Are you ready to fight the Final Boss?')]:
            for boss in ['executioner','kengreat']:
                J(SET+f"r.at={at};r.used={{[r.deck[0]]:9}};r.prestige=3;Object.assign(r.foes[{at}],{{boss:'{boss}',n:E.BOSS.{boss}.n,i:'{boss}'}});r.fd=null;r.stage='shop';E.stock(r);__t.go()");g.wait_for_timeout(200)
                ok(f'{n} shop {at} {boss} hides',not leak() and not g.evaluate("__t.run.own.some(e=>e.gob)"),leak());g.locator('#col').click();g.wait_for_timeout(200);ok(f'{n} collection {at} {boss} hides',not leak(),leak());g.locator('#bk').click();g.wait_for_timeout(200)
                nx=g.locator('#nx');ok(n+' white text',nx.evaluate("e=>getComputedStyle(e).color")=='rgb(255, 255, 255)');nx.click();ok(n+' asks',g.locator('#ask h3').inner_text()==q);
                if boss=='executioner' and at==2:
                    g.wait_for_timeout(250);shot('ask')
                g.locator('[data-no]').click();ok(n+' stays',g.evaluate("__t.run.stage")=='shop' and g.locator('#ask').count()==0);nx.click();g.locator('[data-yes]').click();g.wait_for_timeout(250)
                if boss=='kengreat':ok(n+' Ken drafts now','Drafted by Ken' in T());g.locator('.go').click();g.wait_for_timeout(200)
                ok(f'{n} fight screen {boss}',g.locator('#fight').count()==1 and g.locator('#bk').count()==0)
        J(SET+"r.at=1;E.gainArt(r,'bossreveal');r.stage='shop';E.stock(r);__t.go()");g.wait_for_timeout(500);ok(n+' reveal shop',g.locator('.track .mug').count()==2 and g.locator('.track .ski').count()==2);J("document.querySelector('.shoptrack').scrollIntoView({block:'center'})");g.locator('.ski').first.click();ok(n+' hint in italics',g.locator('#tip i').count()==1);shot('reveal')
        g.locator('#nx').click();g.wait_for_timeout(500);ok(n+' no question before a normal round',g.locator('#ask').count()==0)
        # chest
        def chest(x):J(SET+"E.stock(r);r.arts=[];r.stage='chest';r.chest=Object.assign({boss:0,pays:[['interest',12]],quick:0,time:80,S:0,up:0,gold:0,foe:'Bob',npc:null,rich:null,kind:'supernova',how:'x',open:0,coins:64,pack:'enhanced',bonus:null,more:[]},"+x+");__t.go()")
        MID="()=>{const P=[...document.querySelectorAll('.prize:not(.off)')].map(e=>{let x=e.offsetLeft,q=e.offsetParent;return[x,e.offsetTop,e.offsetWidth,e.offsetHeight]}),R={},W=document.querySelector('.prizes');for(const p of P)(R[p[1]]??=[]).push(p);const o=W.offsetLeft+W.offsetWidth/2,rel=W.contains(document.querySelector('.prize').offsetParent)?W.offsetWidth/2:o,rows=Object.values(R),off=rows.map(r=>Math.abs((r[0][0]+r.at(-1)[0]+r.at(-1)[2])/2-rel)),gx=rows.flatMap(r=>r.slice(1).map((p,i)=>p[0]-r[i][0]-r[i][2]));return{n:P.length,off:Math.max(...off),gx:[...new Set(gx.map(Math.round))]}}"
        for k,x in enumerate(["{more:['runeE']}","{more:['runeE','grimoireE']}","{more:['runeE','grimoireE','artifact1'],bonus:'runeS'}"]):
            chest(x);g.wait_for_timeout(1700)
            if k==0:shot('c0')
            g.locator('#hit').click();want=[3,4,6][k]
            for _ in range(60):
                g.wait_for_timeout(120)
                if g.locator('.prize').count():
                    m=g.evaluate(MID)
                    if m['off']>1.5 or len(m['gx'])>1:ok(f'{n} centered {k}',False,m);break
                    if m['n']==want:break
            ok(f'{n} {want} rewards centered',m['n']==want and m['off']<=1.5,m);g.wait_for_timeout(900)
            if k==2:
                g.locator('.bonus').click()
            g.wait_for_timeout(900);shot(f'c{k+1}');g.locator('#haul .go').click();g.wait_for_timeout(300)
            for _ in range(60):
                s=g.evaluate("""()=>{const r=__t.run;if(document.querySelector('.tally.end'))return 'end';const q=r.queue[0];if(!q)return 'none';if(q.t=='replace')E.choose(r,null);else if(q.t=='pack'){E.choose(r,q.opts.findIndex(o=>!o.got&&!o.soon))}else if(q.t=='pick'){let i=q.opts.findIndex((_,i)=>E.canPick(r,q,i));E.choose(r,i)}else if(q.from){E.choose(r,q.t=='cleanse'?[q.from[0]]:q.from[0])}else if(q.fx)E.choose(r,q.fx[0]);else E.choose(r,q.t=='find'?'take':1);__t.go();return q.t}""")
                if s=='end':break
                g.wait_for_timeout(60)
            ok(f'{n} summary {k}',s=='end',s);g.wait_for_timeout(500);t=T();ok(f'{n} summary shows cards',g.locator('.tally .pics .card').count()>=2 and 'New:' in t,t[:300]);shot(f't{k}')
            if k==0:
                sv=J("__t.go();return !!document.querySelector('.tally.end')");ok(n+' summary survives a redraw',sv)
            g.locator('.tally .go').click();g.wait_for_timeout(200);ok(n+' then the shop',g.locator('#nx').count()==1 and not g.evaluate("!!__t.run.tally"))
    print(set(er),len(bad),'failed');sys.exit(bool(bad or er))
