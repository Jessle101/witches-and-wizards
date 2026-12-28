# Every small picture in the game must draw without an error.
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from look import fonts,R
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':900,'height':500});er=[];g.on('pageerror',lambda x:er.append(str(x)[:200]));fonts(g);g.goto((R/'test.html').as_uri());g.wait_for_timeout(900)
    bad=g.evaluate("()=>{const c=document.createElement('canvas');c.dataset.w=58;c.dataset.h=54;return Object.keys(SP).flatMap(k=>{try{icon(c,k);return[]}catch(e){return[k+': '+e.message]}})}")
    g.evaluate("()=>{const L=['regular','pristine','supernova','satchel'],d=document.createElement('div');d.style='position:fixed;inset:0;z-index:99;background:#241430;display:flex;gap:20px;padding:40px;align-items:center';for(const k of L)for(const w of [130,46]){const c=document.createElement('canvas');c.dataset.w=w;c.dataset.h=w*.94;c.style=`width:${w}px;height:${w*.94}px`;d.append(c);icon(c,k)}document.body.append(d)}")
    g.screenshot(path='/tmp/pics.png');n=g.evaluate("Object.keys(SP).length");print(n,'pictures,',len(bad),'failed',bad,er);sys.exit(bool(bad or er))
