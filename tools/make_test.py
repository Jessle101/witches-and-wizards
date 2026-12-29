"""Writes test.html: index.html plus window.__t, which lets the browser tests reach inside the screens. Never release test.html."""
import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
HOOK='window.__nova=nova3;window.__t={ACC,MP,look,holds,award,earnAside,get live(){return live},get mp(){return mp},get ghost(){return ghost},classes,wardrobe,ended,tutorial,get tut(){return tut},V:()=>V,opt,keyOf,press,statsPage,ask,sure,purchase,scoreBattle,scoreRun,halted,pause,get T(){return T_},set T(t){T_=t},get paused(){return paused},get sel(){return sel},get ghost(){return ghost},STAGE,BUS,settings,get ui(){return ui},get sound(){return sound},get music(){return music},get B(){return B},set B(b){B=b},get run(){return run},set run(r){run=r},get seen(){return seen},set seen(x){seen=x},every,ledger,go,map,fight,library,title,save,load,how,collection,shop};'
AT="window.claude?.hot?.snapshot?.("
s=(R/'index.html').read_text(encoding='utf8')
assert s.count(AT)==1 and '__t=' not in s
(R/'test.html').write_text(s.replace(AT,HOOK+AT),encoding='utf8');print('test.html written')
