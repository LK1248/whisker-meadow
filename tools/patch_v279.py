"""v279: Ragdolls love belly rubs.
- A ragdoll that flops over always enjoys a belly rub, whatever its love: no scratch, no running off, and fast rubbing
  doesn't wind it up either. Every rub counts as a good one (love, purring, the belly badge).
- Ragdolls only start arriving as rare breeds after the player has seen the belly-rub bubble at least 3 times, so the
  normal 'only when they really trust you' rule is learned first."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function belly(c,frantic){\n  const s=c.s; if(frantic)c.over+=1;",
    "const bellyOk=c=>c.s.aff>=75||c.coat.base==='ragdoll'; /* ragdolls always welcome a belly rub */\n"
    "function belly(c,frantic){\n  const s=c.s; if(frantic&&c.coat.base!=='ragdoll')c.over+=1;")
rep("      if(s.aff>=75){ T.n=(T.n||0)+1;", "      if(bellyOk(c)){ T.n=(T.n||0)+1;")
rep("  if(s.aff>=75){ s.aff=Math.min(100,s.aff+5*(1-s.aff/130));", "  if(bellyOk(c)){ s.aff=Math.min(100,s.aff+5*(1-s.aff/130));")
rep("all=Object.keys(BREEDS).filter(b=>!BREEDS[b].noArrive),",
    "all=Object.keys(BREEDS).filter(b=>!BREEDS[b].noArrive&&(b!=='ragdoll'||(W.stat.bellyTipN||0)>=3)), /* ragdolls once belly rubs have been taught */")
open(P, 'w', encoding='utf-8').write(s)
print('v279 applied')
s = s.replace("window.__wm={", "window.__wm={belly,", 1)
open(P, 'w', encoding='utf-8').write(s)
