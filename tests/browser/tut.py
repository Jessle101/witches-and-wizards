from playwright.sync_api import sync_playwright
from look import fonts,R
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page();g.on('pageerror',lambda x:er.append(str(x)[:400]+(x.stack or '')[:300]));fonts(g);g.set_default_timeout(5000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(500);ev=g.evaluate
    ev("()=>{const r=__t.run=E.newRun('rogue');E.pickDeck(r,0);r.queue=[];r.stage='map';r.coins=77;__t.save();__t.how()}");g.wait_for_timeout(300);ev("scr.scrollTop=0");h=ev("scr.firstElementChild.scrollHeight");print('height',h);g.set_viewport_size({'width':390,'height':h+60});g.wait_for_timeout(300);g.screenshot(path='h0.png');g.set_viewport_size({'width':390,'height':760})
    g.get_by_text('Play Tutorial').tap();n=1
    def up(): g.wait_for_function("__t.tut&&__t.tut.up",timeout=30000);g.wait_for_timeout(300)
    def play(k,x,y):
        global n
        j=ev(f"__t.B.sides[0].hand.findIndex(e=>e.id=='{k}')");g.locator(f'[data-h="{j}"]').tap();q=ev(f"(()=>{{const r=document.getElementById('cv').getBoundingClientRect(),V=__t.V();return[r.left+V.x+V.k*{x},r.top+V.y+V.k*{y}]}})()");g.mouse.click(*q);g.wait_for_timeout(150)
    for i in range(7):
        up();g.screenshot(path=f'h{i+1}.png');w=ev("__t.tut.want");print(i,ev("__t.tut.i"),w,ev("document.querySelector('#coach h3').textContent"))
        if w: play(w,*{'knight':(180,400),'archers':(180,450),'fireball':(95,340),'giant':(75,360)}[w])
        else: g.locator('#coach .go').tap()
    for z in range(60):
        ev("__t.B.sides[0].nectar=10");play(ev("__t.B.sides[0].hand[0].id"),75,350);g.wait_for_timeout(700)
        if ev("!scr.hidden&&!__t.tut"): break
    g.wait_for_timeout(500);g.screenshot(path='h8.png');print(ev("[__t.run.cls,__t.run.coins,scr.innerText.slice(0,40),__t.T.n.battles||0]"))
    ev("__t.how()");g.get_by_text('Play Tutorial').tap();up();g.locator('#tutx').tap();g.wait_for_timeout(300);print('exit',ev("[!!__t.tut,__t.run.coins,scr.className]"));print(er);b.close()
m=Image.new('RGB',(390*5,1520))
for i in range(9):
    im=Image.open(f'h{i}.png').convert('RGB')
    if i==0: im=im.resize((int(im.width*760/im.height),760))
    m.paste(im,(i%5*390,i//5*760))
m.save('hm.png')
