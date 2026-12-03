"""v228: the kitten-birth card, like the stray card, lists only the new kitten(s) - not every cat in the sanctuary."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "$('#mRoster').innerHTML=(m.origin==='born'?W.cats:kits).map("
if s.count(old) != 1: sys.exit('match')
s = s.replace(old, "$('#mRoster').innerHTML=kits.map(")
s = s.replace("#meet.box .roster{grid-template-columns:minmax(150px,220px);justify-content:center}",
              "#meet .roster{grid-template-columns:repeat(auto-fit,minmax(150px,220px));justify-content:center}", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v228 applied')
