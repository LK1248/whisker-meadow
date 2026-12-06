"""v298: petting lesson - the green bar fills at an even pace through the stroke instead of following the hand,
which slows at the nape (so the bar stalled there and then rushed along the back)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "demoStrokeAt(D,u,Math.max(0,0.05-ph*0.2),press); demoBar(D,DG_ON,DG_BK,ph,u);"
if s.count(old) != 1: sys.exit('no match')
s = s.replace(old, "demoStrokeAt(D,u,Math.max(0,0.05-ph*0.2),press); demoBar(D,DG_ON,DG_BK,ph,q); /* even fill, not the hand's warped pace */")
open(P, 'w', encoding='utf-8').write(s)
print('v298 applied')
