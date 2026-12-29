"""Your profile in the game, name colors, and the drop-down in the shop. python3 profile.py [folder for pictures]"""
import sys;sys.path.pop(0) # this folder: `profile` is also a Python module
import json,pathlib;H=pathlib.Path(__file__).resolve().parent;sys.path.append(str(H))
from playwright.sync_api import sync_playwright
from look import fonts,R
P=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else None
page=(R/'test.html').read_text(encoding='utf8');U='https://example.test/';AK='witches-and-wizards-account';K='witches-and-wizards-2'
save=json.loads((R/'reference/example-save.json').read_text());save.update(points=5,bought=['name.ruby','name.gold'],look={'name':'plain'})
C={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-web-security']);er=[]
    def dev(user=None,data=None,old=False,ink=None,size=(390,760),dev_=False):
        S={'pic':'','flair':'new','n':0,'ink':'white','log':[],'about':'Hello','bot':True,'rude':False,**(ink or {})}
        def rpc(r):
            f=r.request.url.split('/')[-1];B=json.loads(r.request.post_data or '{}');S['log'].append((f,B));d=None;st=200
            if r.request.method=='OPTIONS':return r.fulfill(status=200,headers=C)
            have=(['dev'] if dev_ else [])+['new','winner','stargazer']
            if f=='mx_player':d={'name':B['p_name'],'pic':S['pic'],'flair':'top2 '+('dev ' if dev_ else '')+S['flair']}
            elif f=='mx_my_flairs':d={'have':have,'wear':S['flair'],'top':'top2','pics':['medalist'],'pick':S['flair']}
            elif f=='mx_picture':S['pic']=B['p_pic'];d='ok'
            elif f=='mx_wear':S['flair']=B['p_flair'];d='ok'
            elif f=='mx_my_page':d={'about':S['about'],'ench':['evo','lucky','rich'],'stats':None,'have':[['wins',44],['best',12],['open',9000]],'auto':False,'ach':['firstblood'],'got':[['firstblood',5],['bossy',6]]}
            elif f=='mx_set_page':S['page']=B;d='rude' if S['rude'] else 'ok'
            elif f=='mx_set_ach':S['ach']=B;d='ok'
            elif f=='mx_bot_ok':S['bot']=B.get('p_ok',S['bot']) if B else S['bot'];d=S['bot']
            elif f=='ww_load':d={'name':user['name'],'rev':1,'data':None}
            elif f=='ww_save':S['save']=json.loads(B['p_data']);d=2
            elif f=='mx_my_ink' and not old:d={'ink':S['ink'],'n':S['n'],'have':[]}
            else:st=404
            r.fulfill(status=st,body=json.dumps(d),headers=C,content_type='application/json')
        c=b.new_context(viewport={'width':size[0],'height':size[1]},has_touch=size[0]<800,is_mobile=size[0]<800);g=c.new_page();g.on('pageerror',lambda x:er.append(str(x)));g.S=S
        g.route('**/*',lambda r:r.abort());fonts(g);g.route('**/app.json*',lambda r:r.fulfill(body='{"required":1}',headers=C));g.route('**/rest/v1/rpc/*',rpc);g.route(U,lambda r:r.fulfill(body=page,content_type='text/html; charset=utf-8'))
        first=[(AK,json.dumps({'user':user,'wait':None}) if user else None),(K,json.dumps(data) if data else None)]
        g.add_init_script("if(!localStorage.getItem('set')){localStorage.setItem('set',1);for(const [k,v] of %s)if(v)localStorage.setItem(k,v)}"%json.dumps(first));g.goto(U);g.wait_for_timeout(1300);g.locator('#asme' if user else '#gp').click();g.wait_for_timeout(1500);return g
    txt=lambda g:g.evaluate("document.getElementById('scr').innerText");ink=lambda g:g.evaluate("__t.look.name");shot=lambda g,n:P and g.screenshot(path=str(P/n))
    def full(g,n):
        if P:
            h=g.evaluate("scr.scrollHeight");v=g.viewport_size;g.set_viewport_size({'width':v['width'],'height':h+20});g.wait_for_timeout(500);shot(g,n);g.set_viewport_size(v);g.wait_for_timeout(300)
    def tap(g,q,ms=500):g.locator(q).first.click();g.wait_for_timeout(ms)
    me={'id':'1'*8+'-1111-1111-1111-'+'1'*12,'name':'Jess','at':'x','rt':'y','exp':9e9,'rev':1,'sum':''}
    # new players get black or white at random, and guests can change it
    got=set()
    for i in range(9):
        g=dev();got.add(ink(g));assert g.evaluate("__t.ui.inkNew")==1
        if len(got)>1 and i:break
        g.context.close()
    assert got=={'black','white'},got;shot(g,'menu-guest.png');tap(g,'#prof');t=txt(g);assert 'You need an account' in t and not g.locator('#pfs').count(),t
    assert g.locator('#inks button').count()==6;tap(g,'#inks [data-k=darkblue]');assert ink(g)=='darkblue' and not g.evaluate("__t.ui.inkNew");full(g,'guest.png')
    tap(g,'#bk');assert g.locator('#prof .nc-darkblue').count();g.reload();g.wait_for_timeout(1500);assert ink(g)=='darkblue';g.context.close()
    # an account: picture, flair, colors, public page
    g=dev(me,save);assert ink(g)=='plain','older players keep their color';shot(g,'menu.png');tap(g,'#prof',900);assert g.locator('#inks button').count()==8,txt(g)
    tap(g,'#pfs [data-v="3"]');assert g.S['pic']=='3' and g.locator('#me_ .pfp canvas').count();tap(g,'#pfs [data-v=flawless]');assert 'Earn the achievement "Flawless"' in txt(g) and g.S['pic']=='3'
    tap(g,'#pfs [data-v=medalist]');assert g.S['pic']=='medalist' and g.locator('#me_ .pfp img').count() and 'Earn the achievement "Flawless"' not in g.locator('#oops').inner_text()
    tap(g,'#flrs [data-f=winner]');assert g.S['flair']=='winner' and 'Winner' in g.locator('#me_').inner_text() and '#2' in g.locator('#me_').inner_text();tap(g,'#flrs [data-f=""]');assert g.S['flair']=='';tap(g,'#flrs [data-f=stargazer]')
    tap(g,'#inks [data-k=gold]');assert ink(g)=='gold' and g.locator('#me_ .nc-gold').count();full(g,'profile.png')
    for d in 'dhow','dpage','dach','dbot':tap(g,f'#{d} summary',250)
    full(g,'profile-open.png');g.fill('#pabout','My page');tap(g,'.orbs_ [data-e=rich]');tap(g,'#psave');assert 'Pick 3' in txt(g) and 'page' not in g.S;tap(g,'.orbs_ [data-e=wild]');g.locator('#auto_').uncheck();g.locator('#psts input[value=open]').uncheck();tap(g,'#psave')
    assert g.S['page']=={'p_about':'My page','p_ench':['evo','lucky','wild'],'p_stats':['wins','best']},g.S['page'];g.S['rude']=True;tap(g,'#psave');assert 'blocked word' in txt(g)
    g.locator('#acl input[value=bossy]').check();g.wait_for_timeout(300);assert g.S['ach']=={'p_auto':False,'p_ach':['firstblood','bossy']};g.locator('#bok').uncheck();g.wait_for_timeout(300);assert g.S['bot'] is False
    g.wait_for_timeout(4200);assert g.S['save']['look']['name']=='gold';tap(g,'#bk');assert g.locator('#prof .pfp img').count() and g.locator('#prof .nc-gold').count()
    # the shop: only colors you don't own, the static ones in a drop-down that stays open
    tap(g,'#cos',900);assert not g.locator('[data-c=name][data-k=gold]').count() and g.locator('[data-c=name][data-k=rainbow]').count() and not g.locator('[data-c=name][data-k=black]').count()
    assert g.locator('#stat .look').count()==14 and not g.locator('#stat .look').first.is_visible();g.locator('#stat').scroll_into_view_if_needed();shot(g,'shop-closed.png');tap(g,'#stat summary');shot(g,'shop.png');tap(g,'[data-c=name][data-k=teal]');tap(g,'#get',900)
    assert ink(g)=='teal' and g.locator('.purse b').inner_text()=='4' and g.locator('#stat .look').first.is_visible() and g.locator('[data-k=teal]').count();shot(g,'bought.png')
    tap(g,'#toprof',900);assert g.locator('#inks [data-k=teal][aria-pressed=true]').count();tap(g,'#shop_',900);assert g.locator('#stat .look').count()==13 and not g.locator('[data-k=teal][data-c=name]').count();g.context.close()
    # chosen on the website: a new number wins once, then the game's choice stays
    g=dev(me,save,ink={'ink':'yellow','n':3});assert ink(g)=='yellow' and g.evaluate("__t.ui.inkSeen")==3 and g.locator('#prof .nc-yellow').count();tap(g,'#prof',700);tap(g,'#inks [data-k=red]');g.reload();g.wait_for_timeout(1800);assert ink(g)=='red';g.context.close()
    g=dev(me,save,ink={'ink':'rainbow','n':1});assert ink(g)=='plain','not owned';g.context.close()
    # the server does not know name colors yet: everything else works
    g=dev(me,save,old=True);tap(g,'#prof',900);tap(g,'#inks [data-k=red]');tap(g,'#pfs [data-v="7"]');assert ink(g)=='red' and g.S['pic']=='7';g.context.close()
    # computer, and the team's upload
    g=dev(me,save,size=(1280,800),dev_=True);tap(g,'#prof',900);assert g.locator('#pfile').count();shot(g,'pc.png')
    png=g.evaluate("()=>{const c=document.createElement('canvas');c.width=300;c.height=200;c.getContext('2d').fillRect(0,0,99,99);return c.toDataURL().split(',')[1]}");import base64;g.set_input_files('#pfile',files=[{'name':'a.png','mimeType':'image/png','buffer':base64.b64decode(png)}]);g.wait_for_timeout(700);assert g.S['pic'].startswith('data:image/jpeg') and g.locator('#me_ .pfp img').count()
    assert not er,er;print('profile OK');b.close()
