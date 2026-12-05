"""v278: cats wash themselves regularly.
Self-grooming (licking a paw and wiping the face, licking a flank, licking behind) was already animated but cats
almost never picked it - a small slice of idle choices, and only when their coat was already fairly clean. Now each
cat has its own wash timer: about every 35-65 s, when it is idle, it sits down for a 4-7 s wash, clean or not.
Grooming gain per second goes from 0.15 to 0.17, which works out to about +1 coat per minute. A coat on its own loses
about 2.4 per minute, so washing slows a neglected coat down by roughly half but never stops it - the brush still matters."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("LICK_GAIN=0.15", "LICK_GAIN=0.17")
rep("function selfLick(c,short){ setState(c,'groom',short?rand(2.5,4):rand(3.5,6));",
    "function selfLick(c,short){ c.washT=W.time+rand(35,65); setState(c,'groom',short?rand(2.5,4):rand(4,7));")
rep("  if(lickSocial(c))return;\n  const r=Math.random();",
    "  if(lickSocial(c))return;\n"
    "  if(c.age>0.25&&W.time>(c.washT??(c.washT=W.time+rand(10,50)))){ selfLick(c); return; } /* a regular wash, clean or not */\n"
    "  const r=Math.random();")
open(P, 'w', encoding='utf-8').write(s)
print('v278 applied')
