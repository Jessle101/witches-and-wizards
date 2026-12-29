"""Start a run in the real screens, reload, and check that nothing was lost. Also writes reference/example-save.json."""
import json,threading,http.server,functools
from playwright.sync_api import sync_playwright
from look import fonts,R
H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory=str(R))
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/index.html'
KEY='witches-and-wizards-2'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');er=[];g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page()
    g.on('pageerror',lambda x:er.append(str(x)));g.on('console',lambda m:m.type=='error' and er.append(m.text));fonts(g);g.add_init_script("sessionStorage.setItem('ww-in',1)");g.goto(U);g.wait_for_timeout(900)
    g.get_by_text('Start a Run').tap();g.wait_for_timeout(300);g.locator('[data-no]').tap();g.wait_for_timeout(300);g.locator('[data-yes]').tap();g.wait_for_timeout(900)
    for _ in range(9):
        if 'Round 1 of' in g.evaluate("scr.innerText"):break
        q=g.locator('#scr .go:not([disabled])');(q.last if q.count() else g.locator('#scr button:not([disabled])').nth(1)).tap();g.wait_for_timeout(1200)
    get=lambda:json.loads(g.evaluate("k=>localStorage.getItem(k)",KEY));a=get();(R/'reference'/'example-save.json').write_text(json.dumps(a,indent=1,ensure_ascii=False),encoding='utf8')
    g.reload();g.wait_for_timeout(900);assert 'Continue' in g.evaluate("scr.innerText");g.get_by_text('Continue').tap();g.wait_for_timeout(900);z=get()
    same=all(a['run'][k]==z['run'][k] for k in ('own','deck','coins','at','foes','cmds','v'));assert same and a['seen']==z['seen'];print('save and load OK, run version',z['run']['v'],'errors',er);assert not er;b.close()
