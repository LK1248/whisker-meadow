"""v227: gentle lesson card - the petted cat moves like cats being petted in the game: head tilts and sways, the body
rocks a little, the chin lifts, the tail swishes in time with the strokes, and once it's relaxed the front paws knead.
It all grows with the calm (0 -> 1 over the first strokes)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "k.eyes.forEach(e=>e.scale.y=1-0.68*calm); demoTail(k,t,0.2+0.08*calm,false); k.core.scale.setScalar(1+0.006*Math.sin(t*22)*calm); }"
new = ("k.eyes.forEach(e=>e.scale.y=1-0.68*calm); demoTail(k,t,0.2+0.08*calm,false,0.18*Math.sin(t*Math.PI/DG_PER)*(0.4+0.6*calm)); k.core.scale.setScalar(1+0.006*Math.sin(t*22)*calm);\n"
       "    { const j=calm; /* the in-game petting sway: head tilt and turn, slow body rock, chin up, kneading once relaxed */\n"
       "      k.head.rotation.z=Math.sin(t*2.2)*(0.18+0.15*j); k.head.rotation.y=Math.sin(t*2.6)*(0.3+0.3*j)*(0.3+0.7*j); k.head.rotation.x+=-0.1-0.15*j;\n"
       "      k.core.rotation.z=Math.sin(t*1.6)*(0.05+0.09*j);\n"
       "      if(j>0.3){ const kn=(0.35+0.25*j)*Math.min(1,(j-0.3)/0.3); k.legs[0].rotation.x=Math.max(0,Math.sin(t*5))*-kn; k.legs[1].rotation.x=Math.max(0,-Math.sin(t*5))*-kn; } } }")
if s.count(old) != 1: sys.exit('match')
s = s.replace(old, new)
open(P, 'w', encoding='utf-8').write(s)
print('v227 applied')
