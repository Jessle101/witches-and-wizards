# v1.2: the 66 achievements, their button, screen and banner, credit for old saves, and the list for the website
import sys,os,json,re;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0;KEY='witches-and-wizards-2'
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,x if not c else '',flush=True)
import http.server,threading,functools
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):0
V=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=str(R)));threading.Thread(target=V.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{V.server_port}/test.html' # a local file sometimes loses its storage on a reload
LIST=json.loads((R/'reference/achievements.json').read_text())
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);er=[]
    def page(save=None,w=390,h=760):
        g=b.new_context(viewport={'width':w,'height':h},has_touch=w<800,is_mobile=w<800).new_page();g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.set_default_timeout(6000)
        if save is not None:g.add_init_script(f"if(!localStorage.getItem('{KEY}'))localStorage.setItem('{KEY}',{json.dumps(json.dumps(save))})")
        g.goto(U);g.wait_for_timeout(1000);return g
    ach=lambda g:g.evaluate(f"()=>JSON.parse(localStorage.getItem('{KEY}')||'{{}}').ui?.ach||null")
    # a new player
    g=page();g.screenshot(path='/tmp/a1.png');ok('nothing for a new player',ach(g)=={},ach(g));ok('menu fits',g.evaluate("()=>{const s=document.getElementById('scr');return s.scrollHeight<=s.clientHeight+1}"));ok('no banner',g.locator('#cheer').count()==0)
    g.locator('#achs').click();g.wait_for_timeout(400);t=g.locator('#scr').inner_text();ok('66 on the screen',g.locator('.ach').count()==66 and '0 of 66' in t);ok('every one is listed for the website',all(a['name'] in t and a['how'] in t for a in LIST) and len(LIST)==66 and [a['name'] for a in LIST]==g.locator('.ach>div>b').all_inner_texts());g.screenshot(path='/tmp/a2.png')
    ok('ids',all(re.fullmatch('[a-z0-9]{2,24}',a['id']) for a in LIST) and len({a['id'] for a in LIST})==66)
    ok('icons',g.evaluate("()=>[...document.querySelectorAll('.ach canvas')].every(c=>{const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;return d.some((v,i)=>i%4==3&&v>99)})"))
    g.locator('[data-a=done]').click();ok('empty list says so','Nothing yet' in g.locator('#scr').inner_text());g.locator('#bk').click();g.wait_for_timeout(300);ok('back to the menu',g.locator('#achs').count()==1)
    # an old save gets what its records prove, once and with one banner
    st={'n':{'battles':150,'wins':120,'bosswins':30,'bought':40,'chests':90,'grimoires':3,'runes':12,'kills':1500,'perfect':3,'quickwins':2,'towers':260,'dealt':2e6,'runs':9,'mystics':0,'exiled':49},'cls':{'squire':{'b':5,'w':4}},'rec':{'streak':{'v':11,'l':'','d':1},'close':{'v':4.2,'l':'','d':1},'purse':{'v':249,'l':'','d':1}}}
    old={'seen':['knight','v:knight'],'run':None,'best':46,'bests':{'underdog:extreme':44},'clears':{'squire:apprentice':1,'gambler:extreme':1},'ui':{'taught':1,'fallen':{'bonewarden':3}},'stats':st,'eco':1}
    want={'firstblood','bossy','retailtherapy','treasurehunter','touchofmagic','runereader','beattheclock','notascratch','evolution','prestigious','knighted','monsterslayer','onaroll','tooclose','centurion','bosshunter','demolition','heavyhitter','houseloses','deepdiver','extrememeasures'}
    g=page(old);g.wait_for_timeout(300);A=ach(g);ok('old save gets credit',set(A or {})==want,set(A or {})^want);ok('one banner',g.locator('#cheer').count()==1 and f'{len(want)} Achievements' in g.locator('#cheer').inner_text(),g.locator('#cheer').all_inner_texts());g.screenshot(path='/tmp/a3.png');ok('times are seconds',all(1.7e9<v<4e9 for v in A.values()))
    g.wait_for_timeout(3300);ok('banner leaves',g.locator('#cheer').count()==0);g.locator('#achs').click();g.wait_for_timeout(400);g.screenshot(path='/tmp/a4.png');g.reload();g.wait_for_timeout(1200);ok('no second banner, same times',g.locator('#cheer').count()==0 and ach(g)==A)
    # moments
    X=lambda s:g.evaluate('()=>{'+s+'}')
    def fight(cls,mode,boss,hurt,win=True):
        X(f"const r=__t.run=E.newRun('{cls}','{mode}');if(r.draft)E.pickDeck(r,0);r.queue=[];r.mode='{mode}';r.at=8;r.stage='map';r.foes[8].boss='{boss}';r.fd=null;__t.go()");g.wait_for_timeout(200)
        X(f"const r=__t.run,B=__t.B=E.start(r);B.log={{by:{{}},dealt:9,tower:9,taken:9,thurt:{hurt},mana:9,dear:0,full:0}};B.t=200;const o=B.over={{win:{'true' if win else 'false'}}};__t.scoreBattle(o);__t.save()");g.wait_for_timeout(300)
    fight('merchant','extreme','kengreat',5);ok('hurt towers: no',ach(g) and 'whosthefinalboss' not in ach(g))
    print('   after one win',sorted(set(ach(g))-want))
    fight('enchanter','extreme','kengreat',0);A2=ach(g);g.wait_for_timeout(500);g.screenshot(path='/tmp/a6.png');ok("Who's the Final Boss Now?",'whosthefinalboss' in A2,sorted(A2));ok('Magnum Opus','magnumopus' in A2)
    # tutorial flag, Library, multiplayer, all classes
    X("__t.ui.tutd=1;__t.ui.fb={};for(const k in E.CLASSES)__t.ui.fb[k+':novice']=1;__t.save()");A3=ach(g);ok('New Beginnings and every class','newbeginnings' in A3 and 'jackofalltrades' in A3,sorted(A3))
    n=g.evaluate("()=>{const s=JSON.parse(localStorage.getItem('%s'));delete s.ui.ach;s.run=null;s.ui.got=__t.every();s.seen=__t.every();return [s.seen.length,s]}"%KEY)
    g=page(n[1]);ok('Enlightened needs everything','enlightened' in ach(g));n[1]['seen'].pop();n[1]['ui'].pop('ach',0);n[1]['ui']['got']=n[1]['seen'];g=page(n[1]);ok('one short is not enough','enlightened' not in ach(g) and 'scholar' in ach(g))
    # what a run can show covers the whole Library
    print('   not reachable by a run:',g.evaluate("""()=>{const f=(o)=>o,all={stage:'map',cmds:Object.keys(E.CMD),evoCmds:Object.keys(E.CMD),own:E.POOL.map(k=>{const e={id:k,evo:1};for(const q of [...E.ENCHANT,...E.PERMS])e[q]=1;return e}),arts:Object.keys(E.ARTS).map(k=>({k})),lords:Object.keys(E.BOSS),tried:[...Object.keys(E.RUNES).map(k=>'r:'+k),...Object.keys(E.GRIMS).map(k=>'g:'+k),...E.RELICS.map(k=>'t:'+k)]};const h=new Set(__t.holds(all));return __t.every().filter(k=>!h.has(k))}"""))
    # rewards: 10 flairs, 10 pictures, 10 cosmetics, 31 without
    ok('10, 10, 10 and 31',sorted(sum(a['reward']==k for a in LIST) for k in('flair','picture','cosmetic',''))==[10,10,10,31])
    ALL={a['id']:1798452000+i for i,a in enumerate(LIST)};sv=dict(old);sv['ui']={**old['ui'],'ach':ALL};sv['look']={'name':'mythic','back':'deep','team':'spirit','cheer':'embers'};sv['points']=500
    g=page(sv);ok('wearing survives a start',g.evaluate("()=>['mythic','deep','spirit','embers'].join()==[__t.look.name,__t.look.back,__t.look.team,__t.look.cheer].join()"));g.locator('#achs').click();g.wait_for_timeout(400);ok('50 rewards shown',g.locator('.gift').count()==50 and g.locator('.gift .flair').count()==15 and g.locator('.gift img.px').count()==15,g.locator('.gift').count())
    g.screenshot(path='/tmp/b1.png');g.locator('.ach').nth(35).scroll_into_view_if_needed();g.wait_for_timeout(300);g.screenshot(path='/tmp/b2.png');g.locator('.ach').nth(49).scroll_into_view_if_needed();g.wait_for_timeout(300);g.screenshot(path='/tmp/b3.png')
    g.locator('#bk').click();g.wait_for_timeout(300);g.locator('#cos').click();g.wait_for_timeout(1500);ok('all ten can be worn',g.evaluate("()=>[...document.querySelectorAll('.look[data-c]')].filter(x=>['spirit','confetti','fireworks','embers','tome','deep','steel','candle','ghost','mythic'].includes(x.dataset.k)&&!x.classList.contains('shut')).length")==10)
    for k in ('confetti','fireworks','embers'):g.locator(f'.look[data-k={k}]').click();g.wait_for_timeout(500)
    g.screenshot(path='/tmp/b4.png');g.locator('.look[data-k=mythic]').scroll_into_view_if_needed();g.wait_for_timeout(400);g.screenshot(path='/tmp/b5.png');g.locator('.look[data-k=tome]').click();g.wait_for_timeout(300);ok('put on',g.evaluate("()=>__t.look.back")=='tome')
    sv['ui']={**old['ui'],'ach':{}};g=page(sv);ok('not without the achievement',g.evaluate("()=>__t.look.name=='plain'&&__t.look.back=='wheel'"));g.locator('#cos').click();g.wait_for_timeout(900);n=g.evaluate("()=>JSON.parse(localStorage.getItem('%s')).points"%KEY);g.locator('.look[data-k=ghost]').click();g.wait_for_timeout(300);t=g.locator('#sheet').inner_text();ok('says how, and sells nothing','The Whole Story' in t and g.locator('#get').count()==0 and g.evaluate("()=>__t.look.name")=='plain',t);g.screenshot(path='/tmp/b6.png')
    sv['bests']={'squire:master':90};g=page({**sv,'ui':{**old['ui']}});ok('Master Strategist','masterstrategist' in ach(g));sv['bests']={'squire:apprentice':200};g=page({**sv,'ui':{**old['ui']}});ok('not on Apprentice','masterstrategist' not in ach(g))
    d=page(old,1280,800);d.wait_for_timeout(3500);d.screenshot(path='/tmp/a5.png')
    ok('no errors',not er,er);print('failed',bad);sys.exit(bad>0)
