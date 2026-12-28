from playwright.sync_api import sync_playwright
from look import fonts,R
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();er=[];g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(6000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900)
    n=0
    def shot():
        global n;g.screenshot(path=f'w{n}.png');n+=1
    # battle with wings
    g.evaluate("""()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];E.gainArt(r,'wings');const ids=['knight','archers','giant','pekka','hogrider','musketeer','valkyrie','miner'];const D=E.deckOf?0:0;r.stage='map';__t.go()}""");g.wait_for_timeout(400);shot()
    g.locator('#scr .go').last.tap();g.wait_for_timeout(1500)
    print(g.evaluate("""()=>{const B=__t.B;B.sides.forEach(s=>s.ai=false);B.waves&&(B.waves.length=0);window.pu=(id,x,y,s=0,o={})=>{const c=E.stat({...E.entry(id),...o});E.play&&0;const e=[];const q=__t.spawn;return 0};return [Object.keys(B).join(),Object.keys(B.sides[0]).join()]}"""))
    g.evaluate("""()=>{const B=__t.B,S=B.sides[0];S.nectar=10;const put=(id,x,y,o={})=>{const e={...E.entry(id),...o};S.hand[0]=e;S.wait=Array.isArray(S.wait)?S.wait.map(()=>0):0;S.out=Array.isArray(S.out)?S.out.map(()=>0):S.out;S.nectar=10;const r=E.play(B,0,0,x,y);return r};window.R=[];for(const a of [['knight',60,440,{wings:1}],['giant',130,440,{wings:1}],['archers',210,440,{wings:1}],['pekka',290,440,{wings:1}],['skeletonarmy',180,520,{wings:1}],['babydragon',60,540,{wings:1}]]){R.push(put(...a));for(let i=0;i<3;i++)E.step(B,1/30)}}""")
    print(g.evaluate("R"));g.wait_for_timeout(1700);shot();g.wait_for_timeout(250);shot()
    g.evaluate("""()=>{const B=__t.B;B.ents=B.ents.filter(e=>e.kind=='tower');B.fx.push({t:'bones',x:110,y:430,s:0,up:true},{t:'bones',x:240,y:430,s:0,up:false})}""")
    for w in (450,900,700,700): g.wait_for_timeout(w);shot()
    # cards
    g.evaluate("""()=>{const r=__t.run=E.newRun('squire');E.pickDeck(r,0);r.queue=[];r.coins=500;E.gainArt(r,'wings');const T=r.own.filter(e=>E.C[e.id].k=='unit'&&!E.C[e.id].fly);T.slice(0,3).forEach(e=>e.wild=1);r.stage='map';const b=E.start(r);b.over={win:true,how:'x'};b.t=99;E.winRound(r,b);E.openChest(r);E.emptyChest(r);r.stage='shop';r.queue=[{t:'pick',k:'grimoire',p:'grimoireE',opts:['flyhigh','oneonly','frank','spectrum'],left:2,got:[]}];__t.go()}""");g.wait_for_timeout(3800);shot()
    g.wait_for_timeout(1500);print(g.evaluate('[__t.run.stage,JSON.stringify(__t.run.queue).slice(0,300),document.querySelector("#scr").innerText.slice(0,200)]'))
    for i in (1,0):
        o=g.locator('.opt').nth(i);o.tap();g.wait_for_timeout(300);shot();g.locator('#scr .go').last.tap();g.wait_for_timeout(1500);shot();g.locator('#scr .go').last.tap();g.wait_for_timeout(2500)
    
    for _ in range(4):
        if g.evaluate("__t.run.queue.length"): g.locator('#scr .go').last.tap();g.wait_for_timeout(900)
    shot();g.evaluate("()=>{const r=__t.run;r.stage='map';const b=E.start(r);b.over={win:true,how:'x'};b.t=99;E.winRound(r,b);E.openChest(r);E.emptyChest(r);r.queue=[];r.stage='shop';r.coins=500;__t.go()}");g.wait_for_timeout(900);shot();print(g.evaluate('JSON.stringify(__t.run.shop)')[:600]);g.locator('.ware.only').first.tap();g.wait_for_timeout(500);shot()
    print(g.evaluate("[__t.run.only,__t.run.own.filter(e=>e.wings).map(e=>e.id),__t.run.queue.length,__t.run.stage]"),er);b.close()
m=Image.new('RGB',(390*6,760*((n+5)//6)))
for i in range(n): m.paste(Image.open(f'w{i}.png').convert('RGB'),(i%6*390,i//6*760))
m.save('wm.png');print(n)
