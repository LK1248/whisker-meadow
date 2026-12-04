"""v244:
- Intro: the heart above Mochi no longer flashes while the camera zooms in (its fade-out was visible); it fades in only
  once the camera has settled.
- Lesson cards: their clocks don't run while the cards are still invisible during the zoom, so the rushed card starts
  from the beginning when the player first sees it; the rushed cat takes 5 fast strokes (was 4) before it swipes and runs.
- The first petting lesson ends after 7 good strokes (was 5)."""
import sys, re
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("$('#pips').style.opacity=0; $('#introSkip').style.opacity=0; $('#ghost').innerHTML",
    "{ const pp=$('#pips'); pp.style.transition='none'; pp.style.opacity=0; void pp.offsetWidth; pp.style.transition=''; } /* no visible fade-out flash */ $('#introSkip').style.opacity=0; $('#ghost').innerHTML")
rep("if(intro.t>2.2){ $('#pips').style.opacity=''; $('#introSkip').style.opacity=''; $('#demo').style.opacity=''; }",
    "if(intro.t>2.2){ $('#introSkip').style.opacity=''; $('#demo').style.opacity=''; } else if(DM.cards)for(const C of DM.cards)if(C)C.t=0; /* the cards' clocks start when they show */ if(intro.t>2.7)$('#pips').style.opacity=''; /* the heart once the camera has settled */")
rep("INTRO_N=5;", "INTRO_N=7;")

# rushed card: one more fast stroke; everything after shifts by one stroke period
i0 = s.index("function demoBad(D,dt){"); i1 = s.index("\n}", i0) if False else s.index("D.veil=dSeg(t,DB_T-0.45,DB_T)+(1-dSeg(t,0,0.35)); }", i0)
body = s[i0:i1]
X = 0.64  # DB_PER
def sh(m): return f"{float(m)+X:.2f}".rstrip('0').rstrip('.')
pairs = [("dSeg(t,0.9,2.0)","dSeg(t,1.0,2.6)"),("dSeg(t,1.8,2.6)",f"dSeg(t,{sh(1.8)},{sh(2.6)})"),
 ("t>=3.0&&t<3.5",f"t>={sh(3.0)}&&t<{sh(3.5)}"),("dSeg(t,3.5,4.8)",f"dSeg(t,{sh(3.5)},{sh(4.8)})"),
 ("else if(t<3.05)",f"else if(t<{sh(3.05)})"),("dSeg(t,3.05,3.45)",f"dSeg(t,{sh(3.05)},{sh(3.45)})"),("if(t<3.05)D.lu0",f"if(t<{sh(3.05)})D.lu0"),
 ("t>=2.85&&t<3.6",f"t>={sh(2.85)}&&t<{sh(3.6)}"),("(t-2.85)/0.6",f"(t-{sh(2.85)})/0.6"),
 ("dSeg(t,3.0,3.1)*(1-dSeg(t,3.5,3.8))",f"dSeg(t,{sh(3.0)},{sh(3.1)})*(1-dSeg(t,{sh(3.5)},{sh(3.8)}))"),
 ("DB_TURN*dSeg(t,3.5,3.9); const go",f"DB_TURN*dSeg(t,{sh(3.5)},{sh(3.9)}); const go"),("Math.max(0,t-3.8)",f"Math.max(0,t-{sh(3.8)})"),
 ("1-dSeg(t,4.3,4.9)",f"1-dSeg(t,{sh(4.3)},{sh(4.9)})"),("D.sh.rotation.z=DB_TURN*dSeg(t,3.5,3.9)",f"D.sh.rotation.z=DB_TURN*dSeg(t,{sh(3.5)},{sh(3.9)})"),
 ("demoFlash(t,3.05)",f"demoFlash(t,{sh(3.05)})")]
for a,b in pairs:
    if body.count(a)!=1: sys.exit('demoBad match '+a+' '+str(body.count(a)))
    body=body.replace(a,b)
s = s[:i0]+body+s[i1:]
rep("DB_T=6.4;", f"DB_T={6.4+X:.2f};")
open(P, 'w', encoding='utf-8').write(s)
print('v244 applied')
