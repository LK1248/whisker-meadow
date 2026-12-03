"""v223: the gentle petting-lesson story is strokes only - three slow head-to-rump strokes, the hand lifts away, the
loop restarts. No roll onto the back and no belly rub (the lesson cat won't do that this early)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("DG_R0=DG_S0+3*DG_PER, DG_T=DG_R0+6.2;", "DG_R0=DG_S0+3*DG_PER, DG_T=DG_R0+1.1; /* strokes only: no roll / belly rub */")
rep("if(t<R0){ const tt=t-DG_S0,", "if(t<DG_T){ const tt=t-DG_S0,")
rep("else if(n>=3){ demoStrokeAt(D,1,0.12,0); }", "else if(n>=3){ demoStrokeAt(D,1,0.12+0.45*dSeg(t,R0,R0+0.7),0); } /* lift away, then the loop restarts */")
rep("D.x=Math.max(demoFlash(t,DG_S0+DG_ON+0.1),demoFlash(t,DG_S0+2*DG_PER+DG_ON+0.1),demoFlash(t,R0+3));",
    "D.x=Math.max(demoFlash(t,DG_S0+DG_ON+0.1),demoFlash(t,DG_S0+2*DG_PER+DG_ON+0.1));")
open(P, 'w', encoding='utf-8').write(s)
print('v223 applied')
