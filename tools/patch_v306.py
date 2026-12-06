"""v306: the first-boop 'Boop!' pops with a burst of hearts around it."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "if(s.ok)floatAt(s.x,s.y,'Boop!','boop'); }"
if s.count(old) != 1: sys.exit('no match')
s = s.replace(old, "if(s.ok)floatAt(s.x,s.y,'Boop!','boop'); const hp=headOf(c).clone().add(new V3(0,0.25,0)); spawnFx('h',hp,8,0.5,0.45); setTimeout(()=>spawnFx('h',hp,5,0.4,0.4),350); } /* a burst of hearts: boops build love */")
open(P, 'w', encoding='utf-8').write(s)
print('v306 applied')
