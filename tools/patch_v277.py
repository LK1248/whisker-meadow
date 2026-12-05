"""v277: strays come much more often, and the emptier the meadow, the sooner.
The wait between strays now follows the number of open spaces: about 150 / (open + 1) seconds, kept between 18 s and
75 s (+-15%). So 1 open space ~ 75 s, 2 ~ 50 s, 4 ~ 30 s, 8 or more ~ 18 s. It never stops while there is room.
(Before: 45-70 s in a meadow under half full, up to 110-150 s when nearly full.) The first stray of a new game and
the stray after an adoption also come sooner when the meadow is mostly empty."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function strayGap(){ const f=W.cats.length/LV().cap; return f<0.5?rand(45,70):f<0.8?rand(75,110):rand(110,150); }",
    "function strayGap(){ const open=Math.max(1,LV().cap-W.cats.length); return clamp(150/(open+1),18,75)*rand(0.85,1.15); } /* more room, more strays */")
rep("strayT=Math.min(strayT,rand(30,50));", "strayT=Math.min(strayT,Math.min(rand(30,50),strayGap()));")
open(P, 'w', encoding='utf-8').write(s)
print('v277 applied')
