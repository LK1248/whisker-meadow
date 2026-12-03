"""v237: the gentle lesson card no longer loops: the hand keeps stroking the cat for as long as the card is up (the cat
stays relaxed, the purr stays, the green check flashes after every other stroke) instead of restarting after 3 strokes."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function demoGood(D,dt){ const k=D.k, t=D.t=(D.t+dt)%DG_T;", "function demoGood(D,dt){ const k=D.k, t=D.t=D.t+dt; /* no loop: keeps stroking */")
rep("  if(t<DG_T){ const tt=t-DG_S0, ph=tt<0?-1:(tt%DG_PER), n=Math.floor(Math.max(0,tt)/DG_PER);", "  if(true){ const tt=t-DG_S0, ph=tt<0?-1:(tt%DG_PER);")
rep("    else if(n>=3){ demoStrokeAt(D,1,0.12+0.45*dSeg(t,R0,R0+0.7),0); } /* lift away, then the loop restarts */\n", "")
rep("const po=dSeg(t,3,3.6)*(1-dSeg(t,R0+4.5,R0+5.1));", "const po=dSeg(t,3,3.6);")
rep("  D.x=Math.max(demoFlash(t,DG_S0+DG_ON+0.1),demoFlash(t,DG_S0+2*DG_PER+DG_ON+0.1));\n  demoFx(D,dt); D.veil=dSeg(t,DG_T-0.6,DG_T)+(1-dSeg(t,0,0.4)); }",
    "  D.x=t<DG_S0?0:demoFlash(DG_S0+(t-DG_S0)%(2*DG_PER),DG_S0+DG_ON+0.1); /* a check after every other stroke */\n  demoFx(D,dt); D.veil=1-dSeg(t,0,0.4); }")
open(P, 'w', encoding='utf-8').write(s)
print('v237 applied')
