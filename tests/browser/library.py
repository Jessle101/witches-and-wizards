"""Pictures of the Library on a PC and a phone, and a check that nothing runs over its edge: python3 library.py folder [pc|phone|laptop|small]"""
import sys,os,pathlib;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
P=pathlib.Path(sys.argv[1]);P.mkdir(parents=True,exist_ok=True);bad=0
PAGES=[('cards','all'),('fam',''),('crew',''),('boosts','all'),('boosts','relics'),('bosses','bosses'),('bosses','guide'),('foes','foes'),('foes','guests'),('class','classes'),('class','modes'),('loot','chests'),('loot','packs'),('how','battle'),('how','field'),('how','deck'),('how','power'),('how','runs'),('words','all'),('multi',''),('all','')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for name,w,h,touch in [('pc',1600,900,False),('phone',390,844,True),('laptop',1180,720,False),('small',340,640,True)]:
        if len(sys.argv)>2 and name!=sys.argv[2]:continue
        g=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,device_scale_factor=1).new_page();er=[];g.on('pageerror',lambda x:er.append(str(x)[:300]));fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900)
        full=name in('pc','phone');J=g.evaluate;J("__t.library(true)");g.wait_for_timeout(500)
        def shot(n,whole=False):
            g.wait_for_timeout(350)
            if whole:
                H=J("document.getElementById('scr').scrollHeight");g.set_viewport_size({'width':w,'height':min(6000,H+10)});g.wait_for_timeout(350);g.screenshot(path=str(P/f'{name}-{n}.jpg'),type='jpeg',quality=82);g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(200)
            else:g.screenshot(path=str(P/f'{name}-{n}.jpg'),type='jpeg',quality=82)
        for s,t in PAGES:
            g.locator(f'[data-s={s}]').click();g.wait_for_timeout(200)
            if t:
                x=g.locator(f'#chips [data-t={t}]')
                if x.count() and x.get_attribute('aria-pressed')!='true':x.click();g.wait_for_timeout(200)
            J("document.getElementById('scr').scrollTop=0")
            if full:shot(f'{s}-{t or "all"}')
            if s!='all' or name=='pc':J("document.querySelectorAll('#lib details').forEach(d=>d.open=true)")
            g.wait_for_timeout(250)
            over=J("""()=>{const S=document.getElementById('scr'),W=S.clientWidth,o=[];if(S.scrollWidth>W+1)o.push('page '+S.scrollWidth+'>'+W);for(const e of S.querySelectorAll('.secs button,#lib *,#sheet *')){const r=e.getBoundingClientRect();if(r.width&&(r.right>W+1||r.left<-1)&&!e.closest('#chips'))o.push(e.tagName+'.'+String(e.className.baseVal??e.className).slice(0,30)+' '+Math.round(r.right))}for(const e of S.querySelectorAll('.secs button'))if(e.scrollWidth>e.clientWidth+1)o.push('tab '+e.innerText+' '+e.scrollWidth+'>'+e.clientWidth);return o.slice(0,5)}""")
            if over:bad+=1;print('OVER',name,s,t,over)
            if full and s in('how','fam','class','foes','bosses','multi','loot') and t!='bosses':shot(f'{s}-{t or "all"}-open',True)
        if full:
            for s,k in [('cards','megaknight'),('boosts','a:mixology'),('boosts','n:swift'),('boosts','t:closedmarket'),('boosts','t:adapt'),('boosts','g:gr_counter'),('boosts','n:vampiric'),('boosts','r:highhopes'),('crew','hydra'),('bosses','b:hydra')]:
                g.locator(f'[data-s={s}]').click();g.wait_for_timeout(200);e=g.locator(f'#lib [data-k="{k}"]').first
                e.scroll_into_view_if_needed();e.click();shot('entry-'+k.replace(':','-'))
            for q in ['exile','ban']:J("q=>{const b=document.getElementById('hunt');b.value=q;b.oninput()}",q);g.wait_for_timeout(400);J("document.getElementById('scr').scrollTop=0");shot('search-'+q)
            J("__t.library()");g.wait_for_timeout(400);shot('locked')
        print(name,'errors',er[:3]);bad+=bool(er)
print('bad',bad);sys.exit(bad>0)
