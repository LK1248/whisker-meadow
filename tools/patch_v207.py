"""v207: butt taps give love once per tapping session, and each counting tap chimes a step higher.
- Each tap that moves the ring plays a soft chime, rising one step up a pentatonic scale, up to and including the tap
  that fills the ring and gives the love.
- After the ring is full, more taps keep the cat purring but add no ring and no love (the ring stays full).
- The session resets after 10 s with no taps; then the ring starts again from empty."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("  if(c.buttLike){ if(W.time-(c.buttT??-99)>5)c.buttProg=0; c.buttT=W.time;",
    "  if(c.buttLike){ if(W.time-(c.buttT??-99)>BUTT_RESET){ c.buttProg=0; c.buttDone=false; } c.buttT=W.time;")
rep("    c.buttProg=Math.min(1,(c.buttProg||0)+1/BUTT_TAPS); /* every tap counts the same, fast or slow */\n"
    "    if(c.buttProg>=1){ c.buttProg=0; c.buttFullT=W.time; s.aff=Math.min(100,s.aff+BUTT_LOVE); W.stat.butt++; spawnFx('h',c.g.position.clone().setY(.95),6,.35); Snd.ding(); c.joy=Math.max(c.joy||0,0.8); } }",
    "    if(!c.buttDone){ const n=Math.round((c.buttProg||0)*BUTT_TAPS); Snd.step(n); /* one step up the scale per tap */\n"
    "      c.buttProg=Math.min(1,(n+1)/BUTT_TAPS); /* every tap counts the same, fast or slow */\n"
    "      if(c.buttProg>=1){ c.buttDone=true; c.buttFullT=W.time; s.aff=Math.min(100,s.aff+BUTT_LOVE); W.stat.butt++; spawnFx('h',c.g.position.clone().setY(.95),6,.35); c.joy=Math.max(c.joy||0,0.8); } } } /* once full: just purrs until 10 s without taps */")
rep("const BUTT_TAPS=8, BUTT_LOVE=5;", "const BUTT_TAPS=8, BUTT_LOVE=5, BUTT_RESET=10;")
# ring: full once done, empty after the reset gap
rep("p=bt?(c.buttLike?(bFull?1:(W.time-(c.buttT??-99)>5?0:clamp(c.buttProg||0,0,1))):0)",
    "p=bt?(c.buttLike?(bFull||c.buttDone&&W.time-(c.buttT??-99)<=BUTT_RESET?1:(W.time-(c.buttT??-99)>BUTT_RESET?0:clamp(c.buttProg||0,0,1))):0)")
# rising pentatonic chime
rep("  ding(){ if(!this.ac)return;",
    "  step(i){ if(!this.ac)return; const P5=[0,2,4,7,9], k=Math.max(0,i|0), f=784*Math.pow(2,(P5[k%5]+12*Math.floor(k/5))/12), t=this.ac.currentTime; this.note(f,t,0.08,0.4,'sine'); this.note(f*2,t,0.015,0.25,'sine'); }, // pentatonic steps up from G5\n"
    "  ding(){ if(!this.ac)return;")
open(P, 'w', encoding='utf-8').write(s)
print('v207 applied')
