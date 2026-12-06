"""v299: petting lesson - the red 'too fast' ring around the left card is twice as wide and swells further on each pulse."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("0 0 0 3px rgba(235,60,50,.55),0 0 10px 2px rgba(235,60,50,.35)}", "0 0 0 6px rgba(235,60,50,.6),0 0 14px 5px rgba(235,60,50,.35)}")
rep("0 0 0 6px rgba(235,60,50,.95),0 0 26px 10px rgba(235,60,50,.6)}}", "0 0 0 15px rgba(235,60,50,.95),0 0 34px 18px rgba(235,60,50,.6)}}")
open(P, 'w', encoding='utf-8').write(s)
print('v299 applied')
