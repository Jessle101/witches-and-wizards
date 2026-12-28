# A Library that the old permanent button unlocked goes back to what was really found, once. Every other save stays as it is.
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
bad=0;K='witches-and-wizards-2'
def ok(t,c,x=''):
    global bad;bad+=not c;print('ok  ' if c else 'FAIL',t,'' if c else x)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':390,'height':760});er=[];g.on('pageerror',lambda x:er.append(str(x)[:200]));fonts(g);U=(R/'test.html').as_uri();J=g.evaluate
    def load(d):
        g.goto('about:blank');g.goto(U);g.wait_for_timeout(500);J("d=>{window.onpagehide=null;__t.save=()=>{};localStorage.setItem('%s',JSON.stringify(d));Storage.prototype.setItem=()=>{}}"%K,d);g.reload();g.wait_for_timeout(900)
    def lib():g.evaluate("()=>document.querySelector('#cards').click()");g.wait_for_timeout(200);g.locator('[data-s=all]').click();g.wait_for_timeout(300);return g.locator('#lib .unseen').count(),g.locator('#lib #bare').count()
    now=lambda:J("(__t.save(),JSON.parse(localStorage.getItem('%s')))"%K)
    g.goto(U);g.wait_for_timeout(900);n,btn=lib();ok('a new save starts gray, with the button',n>300 and btn==1,(n,btn));ok('??? on locked cards','???' in g.locator('#lib .unseen').first.inner_text());ok('label',g.locator('#bare').inner_text().strip().lower()=='reveal everything in library',g.locator('#bare').inner_text())
    new=now();g.locator('#bare').click();g.locator('#yes').click();g.wait_for_timeout(300)
    keys=J("[...document.querySelectorAll('#lib [data-k]')].map(x=>x.dataset.k)");full=J("typeof every_=='function'?every_():null")
    every=sorted(set(keys));print(len(every),'entries in the Library')
    old=json.loads(json.dumps(new));old['ui'].pop('gray',None);old['stats']['cards']={'knight':{'b':3},'archers':{'b':2}};old['stats']['items']={'a:whetstone':{'n':1}};old['ui']['fallen']={'executioner':1};old['ui']['bk']=1;old['points']=77
    part=json.loads(json.dumps(old));part['seen']=['knight','k:king','c:towerprincess','megaknight']
    load(part);d=now();ok('a normal save is untouched',set(part['seen'])<=set(d['seen']) and len(d['seen'])<9,len(d['seen']));ok('no list replaced','gray' not in d['ui'])
    old['seen']=every;load(old);d=now();s=set(d['seen']);ok('real finds stay',{'knight','archers','a:whetstone','b:executioner','k:king','c:towerprincess'}<=s,s);ok('the rest is gray',len(s)<12,len(s));ok('old list kept',len(d['ui']['gray'])>len(every)-6);ok('points stay',d['points']==77);n,btn=lib();ok('gray with the button',n>300 and btn==1,(n,btn))
    d['seen']=every;d['ui']['got']=['n:multi','zap'];load(d);d=now();ok('again if the old list comes back, new finds stay',len(d['seen'])<14 and 'zap' in d['seen'],len(d['seen']))
    v77=json.loads(json.dumps(old));v77['seen']=[k for k in every if k!='a:bossreveal'][:-7];load(v77);ok('older reveals too',len(now()['seen'])<12,len(now()['seen']))
    load(new|{'seen':every[:200]});lib()
    for x in ('cards','crew','boosts','bosses','loot','multi'):
        g.locator(f'[data-s={x}]').click();g.wait_for_timeout(250);bad_=J("[...document.querySelectorAll('#lib .unseen')].filter(b=>!b.innerText.includes('???')).length");ok('every gray one says ??? in '+x,bad_==0,bad_)
    load(new);lib();g.locator('[data-s=boosts]').click();g.wait_for_timeout(400);g.screenshot(path='/tmp/boosts.png')
    ok('no errors',not er,er)
print('failed',bad);sys.exit(bad>0)
