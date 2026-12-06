"""v302: cats' whole bodies stay inside the fence, not just their middles - the nose and the rump are kept clear of it
too, so a cat standing nose-to-fence no longer pokes its head through."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "  for(const c of cs){ const p=c.g.position; p.x=clampX(p.x,0.35); p.z=clampZ(p.z,0.35); }\n"
if s.count(old) != 1: sys.exit('no match')
s = s.replace(old,
  "  for(const c of cs){ const p=c.g.position; p.x=clampX(p.x,0.35); p.z=clampZ(p.z,0.35);\n"
  "    const sc=c.g.scale.x, dx=Math.sin(c.heading), dz=Math.cos(c.heading); /* nose and rump clear of the fence too */\n"
  "    for(const L of [0.72*sc,-0.55*sc]){ const x=p.x+dx*L, z=p.z+dz*L; p.x+=clampX(x,0.18)-x; p.z+=clampZ(z,0.18)-z; } }\n")
open(P, 'w', encoding='utf-8').write(s)
print('v302 applied')
