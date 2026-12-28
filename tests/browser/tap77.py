import random,time,sys
from playwright.sync_api import sync_playwright
from look import fonts,R
random.seed(int(sys.argv[1]));T=time.time()
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]+str(x.stack)[:400]));g.on('console',lambda m:m.type=='error' and 'net::' not in m.text and er.append('console '+m.text[:200]));fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(800);won=0;log={}
    g.evaluate("()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.coins=400;E.gainArt(r,'wings');const e=r.own.find(e=>E.C[e.id].k=='unit');e.wings=1;e.wild=1;r.stage='map';__t.go()}")
    while time.time()-T<95:
        st=g.evaluate("(()=>{const B=__t.B;const sc=document.querySelector('#scr');if(B&&!B.over&&(sc.hidden||getComputedStyle(sc).display=='none'||getComputedStyle(sc).pointerEvents=='none'||getComputedStyle(sc).visibility=='hidden'||!sc.innerText.trim()||window.__f&&sc.innerText==window.__f)){for(let i=0;i<300&&!B.over;i++){if(i%30==0){const S=B.sides[0],k=Math.random()*S.hand.length|0;E.play(B,0,k,40+Math.random()*280,340+Math.random()*180)}for(const e of B.ents)if(e.kind=='tower'&&e.s==1&&i%10==0)e.hp-=60;E.step(B,1/30)}return 'battle'}const L=[...document.querySelectorAll('#scr button,#ask button,.opt,.ware,.card')].filter(e=>e.offsetParent&&!e.disabled&&!/menu|quit|new run|abandon|discard/i.test(e.innerText));if(!L.length)return 'none';const go=L.filter(e=>e.classList.contains('go'));const e=Math.random()<.45&&go.length?go.at(-1):L[Math.random()*L.length|0];window.__f=/fight/i.test(e.innerText)?sc.innerText:'';e.click();return (__t.run?.stage||'')+' '+(__t.run?.at??'')})()")
        log[st]=log.get(st,0)+1;g.wait_for_timeout(random.choice([120,250,500]))
    print(log,'round',g.evaluate("__t.run&&__t.run.at"),'ERRORS',list(dict.fromkeys(er)));g.screenshot(path='tap%s.png'%sys.argv[1]);b.close()
