# In a match of runs, the pause menu asks to leave the match: it never ends the run or pays points.
import os,sys
D=os.path.dirname(os.path.abspath(__file__));sys.argv=['x','2','std']
_s=open(os.path.join(D,'race.py')).read();_i=_s.index("    for g in P:g.evaluate(BOT)")
_t='''
    for g in P:g.evaluate(BOT.replace("if(__t.live){","if(__t.live){return;"))
    g=P[0];ok('a battle against the computer',until(lambda:g.evaluate("!!__t.live&&__t.B?.t>1"),120))
    pts=g.evaluate("__t.ui.pp||__t.ui.points||0");g.evaluate("__t.pause?.()");g.wait_for_timeout(500)
    if not g.locator('#up').count():g.evaluate("__t.halted()");g.wait_for_timeout(300)
    g.screenshot(path='/tmp/rp1.png');g.locator('#up').click();g.wait_for_timeout(400);g.screenshot(path='/tmp/rp2.png');ok('asks to leave the match',g.locator('#ask').inner_text().find('Leave the Match?')>=0)
    g.locator('#ask button',has_text='Leave').last.click();g.wait_for_timeout(1200);g.screenshot(path='/tmp/rp3.png')
    ok('out of the match',g.evaluate("!__t.live&&!__t.MP.racing&&!__t.MP.R"),g.evaluate("[!!__t.live,__t.MP.racing,!!__t.MP.R]"))
    ok('own run untouched, nothing paid',g.evaluate("JSON.stringify([__t.run,[...__t.seen].length])")==kept[0] and g.evaluate("__t.ui.pp||__t.ui.points||0")==pts)
    ok('the other one is told',until(lambda:J(P[1],"return !R||R.phase=='over'||R.players.some(p=>p.left||p.gone)||R.players.length<2"),40),J(P[1],"return R&&[R.phase,R.players.map(p=>[p.left,p.gone])]"))
    print(er,len(bad),'failed');sys.exit(bool(bad or er))
'''
exec(compile(_s[:_i]+_t,os.path.join(D,'race.py'),'exec'))
