"""v322: the butt-tap (rump) area reaches further up the back, toward the shoulders (was the rear ~30% of the body; now ~40%)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("if(lp.z<-0.24&&lp.y>0.14)z='rump';", "if(lp.z<-0.12&&lp.y>0.14)z='rump';")
open(P, 'w', encoding='utf-8').write(s)
print('v322 applied')
