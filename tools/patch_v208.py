"""v208: butt-tap love comes in small steps. Every 8 taps fill the ring once: a little love, a couple of hearts and a
chime, each chime one pentatonic step higher than the last. After the 5th fill the cat just purrs (ring stays full, no
chime, no love) until 10 s pass without taps; then it starts again from the lowest note."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("if(W.time-(c.buttT??-99)>BUTT_RESET){ c.buttProg=0; c.buttDone=false; }",
    "if(W.time-(c.buttT??-99)>BUTT_RESET){ c.buttProg=0; c.buttDone=false; c.buttRings=0; }")
rep("    if(!c.buttDone){ const n=Math.round((c.buttProg||0)*BUTT_TAPS); Snd.step(n); /* one step up the scale per tap */\n"
    "      c.buttProg=Math.min(1,(n+1)/BUTT_TAPS); /* every tap counts the same, fast or slow */\n"
    "      if(c.buttProg>=1){ c.buttDone=true; c.buttFullT=W.time; s.aff=Math.min(100,s.aff+BUTT_LOVE); W.stat.butt++; spawnFx('h',c.g.position.clone().setY(.95),6,.35); c.joy=Math.max(c.joy||0,0.8); } } }",
    "    if(!c.buttDone){ const n=Math.round((c.buttProg||0)*BUTT_TAPS)+1; c.buttProg=Math.min(1,n/BUTT_TAPS); /* every tap counts the same, fast or slow */\n"
    "      if(c.buttProg>=1){ const r=c.buttRings||0; c.buttRings=r+1; c.buttFullT=W.time; c.buttProg=0; Snd.step(r); /* one step up the scale per fill */\n"
    "        s.aff=Math.min(100,s.aff+BUTT_LOVE); spawnFx('h',c.g.position.clone().setY(.95),2+r,.3);\n"
    "        if(c.buttRings>=BUTT_RINGS){ c.buttDone=true; W.stat.butt++; c.joy=Math.max(c.joy||0,0.8); } } } }")
rep("const BUTT_TAPS=8, BUTT_LOVE=5, BUTT_RESET=10;", "const BUTT_TAPS=8, BUTT_LOVE=1.2, BUTT_RINGS=5, BUTT_RESET=10; // 8 taps per small reward, 5 rewards per session")
open(P, 'w', encoding='utf-8').write(s)
print('v208 applied')
