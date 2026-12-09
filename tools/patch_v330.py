"""v330: petting lesson - while the player pets at the right pace, the right demo's inner background slowly pulses green."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("#demo .bad.warn:before{animation:dRed .85s ease-in-out infinite}",
    "#demo .bad.warn:before{animation:dRed .85s ease-in-out infinite}"
    "#demo .good:before{content:'';position:absolute;inset:0;opacity:0;pointer-events:none;transition:opacity 1.2s;background:radial-gradient(110% 90% at 50% 45%,rgba(190,245,160,.35) 0%,rgba(80,190,75,.7) 100%)}"
    "#demo .good.ok:before{animation:dGreen 2.6s ease-in-out infinite}"
    "@keyframes dGreen{0%,100%{opacity:.15}50%{opacity:.85}}")
rep("function floatHourglass(x,y,fast){",
    "function demoOk(){ const g=document.querySelector('#demo:not([hidden]) .good'); if(!g)return; g.classList.add('ok'); clearTimeout(demoOk.t); demoOk.t=setTimeout(()=>g.classList.remove('ok'),1500); } /* petting at the right pace */\n"
    "function floatHourglass(x,y,fast){")
rep("  else { gain=gap*PET_RATE*(x<-tol&&!slowOk()?0.5:1); }",
    "  else { gain=gap*PET_RATE*(x<-tol&&!slowOk()?0.5:1); if(x>=-tol&&(c.fastM||0)<0.45)demoOk(); }")
rep("window.__wm={thClamp,", "window.__wm={demoOk,thClamp,")
open(P, 'w', encoding='utf-8').write(s)
print('v330 applied')
