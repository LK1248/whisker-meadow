"""v276: the butt-tap hand aims higher on the rump - on top of the back, about halfway between the middle of the back
and the base of the tail (it used to point low, down toward the hips)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("BUTT_AIM=[0.15,-0.4];", "BUTT_AIM=[0.28,-0.31];")
open(P, 'w', encoding='utf-8').write(s)
print('v276 applied')
