"""v203: butt taps fill the ring, like petting. Each tap on a cat that likes it makes it purr and moves the green ring
forward by the same amount, however fast or slow the taps are. When the ring is full the cat gets one big love reward
(a burst of hearts and a ding) instead of a small bit of love per tap. Five seconds without a tap empties the ring.
Cats that don't like butt taps are unchanged."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("const BUTT_N=20, BUTT_R=0.88, BUTT_A=3*(1-BUTT_R)/(1-BUTT_R**BUTT_N); // 20 follow-up taps add 3 love in all, each less than the last; then none until 10 s without taps",
    "const BUTT_TAPS=8, BUTT_LOVE=5; // taps to fill the ring, and the love it gives when full")

rep("  if(c.buttLike){ const fresh=W.time-(c.buttT??-99)>((c.buttN||0)>=BUTT_N?10:8); c.buttT=W.time; if(fresh)c.buttN=0; else c.buttN=(c.buttN||0)+1; c.purr=Math.max(c.purr,0.8); if(!c.buttKnown)floatWorld(c.g.position.clone().setY(1.3),'Loves butt taps!');\n"
    "    if(fresh){ s.aff=Math.min(100,s.aff+2.5); spawnFx('h',c.g.position.clone().setY(.9),1); W.stat.butt++; } else if(c.buttN<=BUTT_N)s.aff=Math.min(100,s.aff+BUTT_A*BUTT_R**(c.buttN-1)); }",
    "  if(c.buttLike){ if(W.time-(c.buttT??-99)>5)c.buttProg=0; c.buttT=W.time; c.purr=Math.max(c.purr,0.8); if(!c.buttKnown)floatWorld(c.g.position.clone().setY(1.3),'Loves butt taps!');\n"
    "    c.buttProg=Math.min(1,(c.buttProg||0)+1/BUTT_TAPS); /* every tap counts the same, fast or slow */\n"
    "    if(c.buttProg>=1){ c.buttProg=0; c.buttFullT=W.time; s.aff=Math.min(100,s.aff+BUTT_LOVE); W.stat.butt++; spawnFx('h',c.g.position.clone().setY(.95),6,.35); Snd.ding(); c.joy=Math.max(c.joy||0,0.8); } }")

# ring: during butt taps show the tap ring (held full for a moment after it completes), in green
rep("bt=bOn||bDn, p=bt?0:fresh?1:clamp(c.petProg||0,0,1);",
    "bt=bOn||bDn, bFull=W.time-(c.buttFullT??-99)<0.7, p=bt?(c.buttLike?(bFull?1:(W.time-(c.buttT??-99)>5?0:clamp(c.buttProg||0,0,1))):0):fresh?1:clamp(c.petProg||0,0,1);")
rep("fg.style.stroke=mixHex(p>=1||st==='on'||st==='fast'||ag>0?'#5fb35a'",
    "fg.style.stroke=mixHex(p>=1||(bt&&c.buttLike)||st==='on'||st==='fast'||ag>0?'#5fb35a'")
rep("window.__wm={setButtHead:", "window.__wm={buttTap,setButtHead:")
open(P, 'w', encoding='utf-8').write(s)
print('v203 applied')
