"""v251: belly-rub lesson works like the flea lesson but for the pet tool: while the bubble is up only the pet (hand)
tool can be chosen; if another tool is in hand the pet button pulses gold and the ghost hand taps it, and the cat
only responds once the hand is picked. Fixes the lesson getting stuck when it opened with the brush selected."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("if(tips.cur&&tips.cur.kind==='belly'&&!tips.cur.res)return {cats:[tips.cur.c],tools:[]};",
    "if(tips.cur&&tips.cur.kind==='belly'&&!tips.cur.res)return {cats:W.tool==='hand'?[tips.cur.c]:[],tools:['hand']};")
GH = "const gh=$('#ghost'); if(gh.hidden){ gh.innerHTML=`<svg viewBox=\"0 0 64 64\">${HAND_SVG.replace(/id=\"h(Scr|Aid)\"/g,'')}</svg>`; gh.classList.remove('tap'); gh.hidden=false; }"
rep("    if(tips.t>0.8&&!T.n){ " + GH + "\n      const b=toScreen(c.core.localToWorld(new V3(0,-0.12,0.04)));",
    "    const hb=$('[data-tool=hand]'), onH=W.tool==='hand'; hb.classList.toggle('tutGlow',!onH); /* belly rubs need the pet tool: point at it first */\n"
    "    if(!onH){ " + GH + " if(P.down&&P.lockPan&&W.time>(T.nudgeT||0)){ T.nudgeT=W.time+1.5; hb.classList.remove('nudge'); void hb.offsetWidth; hb.classList.add('nudge'); }\n"
    "      gh.classList.add('tap'); gh.style.opacity=''; const t=elC('[data-tool=hand]'); tapGesture(tips.t,t.x,t.y); }\n"
    "    else if(tips.t>0.8&&!T.n){ " + GH + " gh.classList.remove('tap');\n      const b=toScreen(c.core.localToWorld(new V3(0,-0.12,0.04)));")
rep("if(tips.cur.kind==='flea'){ $('[data-tool=brush]').classList.remove('tutGlow','nudge'); tips.cur.c.fleaT=0; }",
    "if(tips.cur.kind==='flea'){ $('[data-tool=brush]').classList.remove('tutGlow','nudge'); tips.cur.c.fleaT=0; } if(tips.cur.kind==='belly')$('[data-tool=hand]').classList.remove('tutGlow','nudge');")
s = s.replace("window.__wm={", "window.__wm={setTool,tutLock,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v251 applied')
