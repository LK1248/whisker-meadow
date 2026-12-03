"""v230: rushed lesson card - back to running off up-and-left into the distance (v226), rather than straight off the left edge."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "const DB_TURN=-3.0;"
if s.count(old) != 1: sys.exit('match')
s = s.replace(old, "const DB_TURN=-2.75;")
open(P, 'w', encoding='utf-8').write(s)
print('v230 applied')
