"""v239: the black cat (jet) always has green eyes."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "if(c.base==='jet'&&c.eye===0x6ec3f0)c.eye=pick([0xf2b632,0x8fd14f,0xd9a441]);"
if s.count(old) != 1: sys.exit('no match')
s = s.replace(old, "if(c.base==='jet')c.eye=0x8fd14f; /* black cats have green eyes */")
open(P, 'w', encoding='utf-8').write(s)
print('v239 applied')
