"""v209: a cat lying on its side with the belly showing stretches its legs outward: front legs reach forward past the
chin and hind legs back past the tail, splayed down along the ground instead of folding flat against the belly. The
slow rhythmic stretch stays."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("legA=[-0.45-1.0*k2,-0.55-0.9*k2,0.35+0.95*k2,0.45+0.85*k2];",
    "legA=[-0.45-0.7*k2,-0.5-0.55*k2,0.4+0.65*k2,0.45+0.5*k2]; /* front legs reach forward, hind legs back */")
rep("  c.legs.forEach((L,i)=>{ L.rotation.x=lerp(L.rotation.x,legA[i],moving||c.carried?1:(st==='itch'&&i===2?Math.min(1,dt*22):k)); });",
    "  c.legs.forEach((L,i)=>{ L.rotation.x=lerp(L.rotation.x,legA[i],moving||c.carried?1:(st==='itch'&&i===2?Math.min(1,dt*22):k)); });\n"
    "  { const lz=st==='flop'&&c.flopInv?-0.55:0; /* belly-up stretch: legs splay out from the body, down along the ground */ c.legs.forEach(L=>{ L.rotation.z=lerp(L.rotation.z,lz,k); }); }")
rep("c.legs.forEach(L=>{ L.rotation.z=lerp(L.rotation.z,lz,k); }); }",
    "c.legs.forEach((L,i)=>{ if(i!==2)L.rotation.z=lerp(L.rotation.z,lz,k); }); c.legZ=lz; } /* leg 2 is set with the itch pose below */")
rep("L.rotation.z=lerp(L.rotation.z,on?-0.5:0,kk); }", "L.rotation.z=lerp(L.rotation.z,on?-0.5:c.legZ,on?kk:k); }")
open(P, 'w', encoding='utf-8').write(s)
print('v209 applied')
