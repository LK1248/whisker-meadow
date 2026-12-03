"""v233: body spots (Savannah spots, Bengal rosettes) now live on the body mesh itself, so they squash and stretch with
it when the cat arches, stretches or crouches, and they follow the true curve of the long body. Before, they sat on a
fixed ellipsoid next to the animated body and some hovered above the fur."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("    const spot=(parent,col,dir,eax,zone,r,flat)=>{ const d=new V3(...dir).normalize();",
    "    const spot=(parent,col,dir,eax,zone,r,flat)=>{ const d=new V3(...dir).normalize();\n"
    "      if(flat&&parent===core&&eax===ax){ const lf=(typeof flat==='number'?flat:0)/0.42, q=r/0.42, m=add(cat.bodyM,G.sph,col,[d.x*(1+lf),d.y*(1+lf),d.z*(1+lf)],[q,q,q*0.2],zone); m.quaternion.setFromUnitVectors(new V3(0,0,1),d); return m; } /* on the body mesh: it squashes and stretches with the body */")
rep("window.__wm={belly,", "window.__wm={makeCat,cam,belly,")
open(P, 'w', encoding='utf-8').write(s)
print('v233 applied')
