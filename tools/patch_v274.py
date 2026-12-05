"""v274: strays keep coming.
Strays wait while a family visit is due, so the two don't arrive on top of each other. After the first adoption, a
visit counted as 'due' even when no cat was ready for a home - but no family comes then, so the wait never ended and
strays stopped for good (a big meadow could sit at 4 cats forever). Now a visit is only due when a cat is actually
ready, and a meadow that is less than a third full never holds strays back for families at all."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function famDue(){ return !W.family&&visitT<=0&&(W.stat.aday||(W.night||0)<0.55)&&(W.cats.some(readyHome)||W.homes.length>0); }",
    "function famDue(){ return !W.family&&visitT<=0&&(W.stat.aday||(W.night||0)<0.55)&&W.cats.some(readyHome)&&W.cats.length>=LV().cap/3; }")
open(P, 'w', encoding='utf-8').write(s)
print('v274 applied')
