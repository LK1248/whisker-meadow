"""v289: butt taps only on top.
A tap counts as a butt tap only on the top of the cat's back near the tail - above where the tail joins - never on
the lower rear below the tail."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("if(lp.z<-0.26&&lp.y>-0.05)z='rump';",
    "if(lp.z<-0.24&&lp.y>0.14)z='rump';")  # tail joins at y 0.08: rump is only the top of the back above it
open(P, 'w', encoding='utf-8').write(s)
print('v289 applied')
