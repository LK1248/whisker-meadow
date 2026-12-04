"""v248: a picked-up cat keeps its head about level, drooping a touch forward (more when relaxed), never tipped back."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("swSpd=9; } }", "swSpd=9; }\n    hx=-rx+(c.s.aff>=60?0.24:0.12); /* head stays about level, drooping a touch forward, never back */ }")
open(P, 'w', encoding='utf-8').write(s)
print('v248 applied')
s = s.replace("window.__wm={updateAch,", "window.__wm={startCarry,updateAch,", 1); open(P, 'w', encoding='utf-8').write(s)
