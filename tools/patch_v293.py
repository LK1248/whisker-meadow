"""v293: gentler turn in the petting lesson.
The slow demo hand now eases all the way to a stop at the base of the tail (it used to still be gliding when it
turned back), and the return arc through the air starts and ends more gently, so the hand turns around smoothly."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("const q=ph/DG_ON, u=dS(q)*0.85+q*0.15, press=", "const q=ph/DG_ON, u=dS(q), press=")  # comes to rest at the tail
rep("demoReturn(D,dS(r),0.2,0.05,0); demoBar(D,DG_ON,DG_BK,ph,1); }",
    "demoReturn(D,r*r*r*(10-15*r+6*r*r),0.2,0.05,0); demoBar(D,DG_ON,DG_BK,ph,1); } /* soft start and finish */")
open(P, 'w', encoding='utf-8').write(s)
print('v293 applied')
