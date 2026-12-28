# v1.13 through the real buttons: six decks, Squire's discard and second chest, Enchanter, and a match against the computer opponent
import sys,os,json,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0;MODE='real' in sys.argv
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,x if not c else '',flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[]
    g=b.new_page(viewport={'width':390,'height':760});g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(6000);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900);J=g.evaluate
    J("()=>document.querySelector('#new').click()");g.wait_for_timeout(400);J("()=>document.querySelector('#ask [data-no]').click()");g.wait_for_timeout(300);J("()=>document.querySelector('#ask [data-yes]').click()");g.wait_for_timeout(500);ok('Enchanter can be picked',g.locator('.cls[data-k=enchanter]').count()==1)
    e=g.locator('.cls[data-k=enchanter]');e.scroll_into_view_if_needed();e.click();g.wait_for_timeout(300);g.screenshot(path='/tmp/v1.png')
    g.locator('.cls[data-k=squire]').click();J("()=>document.querySelector('#ok').click()");g.wait_for_timeout(500);ok('six decks',g.locator('.go[data-n]').count()==6,g.locator('.go[data-n]').count());g.screenshot(path='/tmp/v2.png')
    J("()=>document.querySelectorAll('.go[data-n]')[4].click()");g.wait_for_timeout(500);ok('discard screen','Discard a Card' in g.locator('#scr').inner_text());c=g.locator('#scr .card[data-k]');ok('8 to choose from',c.count()==8,c.count());c.nth(2).click();g.screenshot(path='/tmp/v3.png');J("()=>document.querySelector('#scr .go').click()");g.wait_for_timeout(300)
    if g.locator('#ask').count():g.locator('[data-yes]').click()
    g.wait_for_timeout(500);ok('7 cards, then the map',J("__t.run.deck.length==7&&__t.run.stage=='map'"),J("[__t.run.deck.length,__t.run.stage]"))
    def tapall(stop,n=60):
        for i in range(n):
            if J(stop):return True
            J("""()=>{const v=q=>[...document.querySelectorAll(q)].filter(x=>!x.disabled&&x.offsetParent);const y=v('#ask [data-yes]')[0];if(y)return y.click();const h=document.getElementById('hit');if(h&&!document.querySelector('#haul'))return h.click();const f=v('#haul .bonus')[0];if(f)return f.click();const q=__t.run.queue[0],gg=v('#scr .go')[0];if(gg)return gg.click();const o=v('#scr .opt,#scr .card[data-k],#scr [data-n],#scr .pick');if(o.length)return o[Math.random()*o.length|0].click();v('#scr .alt')[0]?.click()}""");g.wait_for_timeout(350)
        return False
    # win round 1 by the engine, then walk through both chests by hand
    J("()=>{const r=__t.run;E.winRound(r,{t:100,ents:['l','r','k'].map(at=>({s:0,at,hp:1,max:1})),over:{how:'x',win:true},sides:[{used:{},kills:0}]});go()}");g.wait_for_timeout(600);two=J("!!__t.run.chest.next");ok('first chest',two or J("__t.run.chest.kind")!='regular')
    ok('the second chest opens',not two or tapall("!!__t.run.chest?.twin"),J("JSON.stringify([__t.run.stage,__t.run.queue[0]])"));g.wait_for_timeout(700);g.screenshot(path='/tmp/v4.png');ok('then the shop',tapall("__t.run.stage=='shop'&&!__t.run.queue.length&&!__t.run.tally&&!__t.run.next"),J("__t.run.stage"));g.wait_for_timeout(500);ok('no other chest',J("__t.run.stage=='shop'"))
    # The Depths and the Enchanter's price
    J("()=>{const r=__t.run;r.cls='enchanter';r.wove=0;for(const k of E.POOL.filter(k=>!r.own.some(e=>e.id==k)).slice(0,4))r.own.push(E.entry(k));E.tidy(r);r.queue=[];E.gainArt(r,'depths');r.stage='map';go()}");g.wait_for_timeout(500);t=g.locator('#scr').inner_text();ok('the price is shown','No Magic, No Mercy' in t,t[:200]);g.screenshot(path='/tmp/v5.png');J("()=>document.querySelector('#scr .go').click()");g.wait_for_timeout(400);t=g.locator('#scr').inner_text();ok('The Depths answers','enchanted for free' in t and 'The Depths' in t,t[:200]);g.screenshot(path='/tmp/v6.png')
    ok('no errors in a run',not er,er)
    # nobody is looking: a computer opponent. Clock at 3x
    h=b.new_context(viewport={'width':390,'height':760}).new_page();h.on('pageerror',lambda x:er.append(str(x)[:200]+' '+str(x.stack)[:500]));fonts(h);h.set_default_timeout(6000)
    def serve(ws):
        def hear(m):
            m=json.loads(m)
            if m['event'] in('phx_join','heartbeat'):ws.send(json.dumps(dict(topic=m['topic'],event='phx_reply',payload={'status':'ok','response':{}},ref=m.get('ref'))))
            if m['event']=='presence':ws.send(json.dumps(dict(topic=m['topic'],event='presence_diff',payload={'joins':{'aaaaaaaa':{'metas':[]}},'leaves':{}},ref=None)))
        ws.on_message(hear)
    H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*'};asked=[]
    def rest(r):
        if r.request.method=='OPTIONS':return r.fulfill(status=204,headers=H)
        q=json.loads(r.request.post_data or '{}');asked.append((r.request.url.split('/')[-1],q))
        if 'mx_bots' in r.request.url:return r.fulfill(status=200,headers=H,json=[dict(name='Real Player',pic='3',flair='top1 dev winner nonsense')] if MODE else [])
        if 'mx_player' in r.request.url:return r.fulfill(status=200,headers=H,json=dict(name='Me',pic='heavyweight',flair='top3 dev masterstrategist') if q['p_name']=='Me' else None)
        if 'ww_load' in r.request.url:return r.fulfill(status=200,headers=H,json=dict(name='Me',rev=0,data=None))
        r.fulfill(status=200,headers=H,json='ok')
    h.route_web_socket(lambda u:'realtime' in u,serve);h.route('**/rest/v1/**',rest);h.add_init_script("(()=>{const d=Date.now.bind(Date),z=d();Date.now=()=>z+(d()-z)*3})();localStorage.setItem('witches-and-wizards-account',JSON.stringify({user:{id:'x',name:'Me',at:'t',rt:'r',exp:9e12,rev:0,sum:''}}))");h.goto((R/'test.html').as_uri());h.wait_for_timeout(900)
    h.evaluate("()=>{__t.run=null}") if False else None
    h.evaluate("()=>{document.querySelector('#library,[data-h=library],#lib_')?.click()}")
    h.evaluate("__t.library()");h.locator('[data-s=multi]').click();h.wait_for_timeout(400);t=h.locator('#lib').inner_text();ok('Library explains multiplayer and bots','may use bots' in t and 'opt out' in t and 'standard rules' in t,t[:300]);ok('reveal button there too','Reveal Everything' in h.locator('#scr').inner_text());h.screenshot(path='/tmp/w1.png');h.locator('#lib').screenshot(path='/tmp/w3.png')
    h.evaluate("__t.MP.hub()");h.locator('#cas').click();h.locator('#rnd').click();t0=time.time();K=lambda s:h.evaluate('()=>{const R=__t.MP.R,M=__t.MP.M;return '+s+'}')
    while time.time()-t0<30 and not K('!!R'):h.wait_for_timeout(200)
    w=(time.time()-t0)*3;ok('found after 31 to 65 seconds',30<w<75,w);ok('against a player with a name',K("R&&R.players.length==2&&R.players[1].name.length>3&&R.players[1].name!='Me'"));print('   opponent',K('R.players[1].name'));ok('asked the server for a name',any(f=='mx_bots' for f,q in asked))
    if MODE:ok('the registered player',K("R.players[1].name=='Real Player'"))
    BOT="""setInterval(()=>{const M=__t.MP,scr=document.getElementById('scr');if(M.on){const B=__t.B;if(!B?.over)for(let i=0;i<4;i++)if(Math.random()<.35&&M.play(B,0,Math.random()*4|0,40+Math.random()*280,[350,420,560][Math.random()*3|0]))break;return}
 if(M.R?.phase!='build'||scr.classList.contains('waiting'))return;const v=q=>[...scr.querySelectorAll(q)].filter(x=>!x.disabled&&x.offsetParent);if(document.getElementById('rnd')&&document.getElementById('go')?.disabled)return document.getElementById('rnd').click();const g=v('.go'),o=v('.pick,.opt,.card[data-k]');if(o.length&&Math.random()<.6)return o[Math.random()*o.length|0].click();(g[0]||o[0]||v('.alt')[0])?.click()},150)"""
    h.evaluate(BOT);t0=time.time()
    while time.time()-t0<60 and K("R.phase")!='fight':h.wait_for_timeout(300)
    ok('the match starts',K("R.phase=='fight'"),K("R.phase"));h.wait_for_timeout(14000);h.screenshot(path='/tmp/v7.png');MODE and ok('three flairs in battle',h.locator('#foe .flair').count()==3);n=0;t0=time.time();most=0
    while time.time()-t0<150 and K("R.phase")!='over':
        most=max(most,K("M?M.b.sides[1-M.side].played:0"));h.wait_for_timeout(500)
    ok('it played cards',most>5,most);ok('the match ends',K("R.phase=='over'"));print('   winner',K("R.win==__t.MP.ME?'player':R.win?'computer':'nobody'"),'cards',most);h.wait_for_timeout(700);h.screenshot(path='/tmp/v8.png');h.evaluate("__t.earnAside('goodgame')");h.locator('#bk').click();h.wait_for_timeout(700);ok('a multiplayer win counts after leaving',h.evaluate("!!__t.ui.ach.goodgame&&!!JSON.parse(localStorage.getItem('witches-and-wizards-2')).ui.ach.goodgame"));h.wait_for_timeout(1500)
    for _ in range(3):
        if h.locator('#multi').count():break
        h.locator('#bk').click();h.wait_for_timeout(500)
    h.wait_for_timeout(3000);h.screenshot(path='/tmp/v9.png');ok('three flairs on the menu',h.locator('.corner .flair').count()==3);ok('leaving gives everything back',h.evaluate("!__t.MP.R&&!__t.mp"));ok('it is not announced to the server',not any(f=='mx_here' for f,q in asked),asked[:3])
    ok('no errors',not er,er);print('failed',bad);sys.exit(bad>0)
