"""v235: agreeing to pick a cat for adoption switches to the hand, so a laser or brush in hand doesn't block the pick."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "W.pickHome=true; renderFamily(); };"
if s.count(old) != 1: sys.exit('match')
s = s.replace(old, "W.pickHome=true; if(W.tool!=='hand')setTool('hand'); renderFamily(); };")
open(P, 'w', encoding='utf-8').write(s)
print('v235 applied')
