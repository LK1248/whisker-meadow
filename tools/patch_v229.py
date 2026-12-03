"""v229: rushed lesson card - the cat runs off almost straight to the LEFT edge of the card (was mostly away into the
distance and only a little left, which could read as the wrong way)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "const DB_TURN=-2.75;"
if s.count(old) != 1: sys.exit('match')
s = s.replace(old, "const DB_TURN=-3.0;")
open(P, 'w', encoding='utf-8').write(s)
print('v229 applied')
