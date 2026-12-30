"""The Global Chat countdown must only write into its own elements, never into stat icons or Library filters. python3 marks.py [other index.html]"""
import sys,pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent.parent;s=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else R/'index.html').read_text(encoding='utf8')
A="window.claude?.hot?.snapshot?.(";assert s.count(A)==1
f=pathlib.Path(tempfile.mkdtemp())/'t.html';f.write_text(s.replace(A,"window.__m={SOC,library,intro,rows,show};"+A),encoding='utf8')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);er=[];g=b.new_page(viewport={'width':390,'height':760});g.on('pageerror',lambda e:er.append(str(e)))
    g.add_init_script("sessionStorage.setItem('ww-in',1)");g.goto(f.as_uri());g.wait_for_timeout(1200)
    q="""()=>{const bad=[];for(const k of E.POOL){__m.show(`<div class="t_">${__m.intro(E.C[k].name,'','',__m.rows(E.entry(k)))}</div><span id="u" data-until="${new Date(Date.now()+65e3).toISOString()}"></span>`);const a=scr.querySelector('.t_').innerHTML;__m.SOC.marks();if(scr.querySelector('.t_').innerHTML!=a||!scr.querySelector('.chip svg'))bad.push(E.C[k].name+': '+scr.querySelector('.chip')?.textContent)}
      const u=document.getElementById('u').textContent;__m.library();const l=scr.innerText;__m.SOC.marks();return{cards:E.POOL.length,bad:bad.length,first:bad[0]||'',filters:scr.innerText==l,countdown:u}}"""
    r=g.evaluate(q);print(r,er);b.close();assert not r['bad'] and r['filters'] and r['countdown'].startswith('1m') and not er;print('failed 0')
