"""v221: the first adoption family only comes once more than 4 cats are at home (cats away at the fair don't count) -
or, while the meadow only holds 4, once it is full with everyone home - so the first adoption can't empty the meadow."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "if(!f){ const rdy=W.cats.some(readyHome); if((rdy||W.homes.length>0)&&"
new = "if(!f){ const rdy=W.cats.some(readyHome), home=active().filter(c=>!c.outside&&!c.leaving).length; if((rdy||W.homes.length>0)&&(W.homes.length>0||home>=Math.min(FIRST_ADOPT_MIN+1,LV().cap))&&"
if s.count(old) != 1: sys.exit('match')
s = s.replace(old, new)
old2 = "function spawnFamily(){"
s = s.replace(old2, "const FIRST_ADOPT_MIN=4; // the first family waits until more than this many cats are home\nfunction spawnFamily(){", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v221 applied')
