"""v212: the belly-up invitation is a full-length stretch. In time with the slow rhythm the cat makes itself as long as
it can: front legs reach straight forward past the chin and hind legs straight back past the tail (shoulders and hips
shift out and the legs lengthen a little at full reach), then relax and reach again."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("legA=[-0.45-0.7*k2,-0.5-0.55*k2,0.4+0.65*k2,0.45+0.5*k2]; /* front legs reach forward, hind legs back */",
    "legA=[-0.9-0.6*k2,-0.85-0.6*k2,0.8+0.6*k2,0.75+0.6*k2]; /* front legs reach forward, hind legs back */")
# per-leg sideways tilt, shoulder/hip shift and length for the stretch
rep("  { const lz=st==='flop'&&c.flopInv?-0.55:0; /* belly-up stretch: legs splay out from the body, down along the ground */ c.legs.forEach((L,i)=>{ if(i!==2)L.rotation.z=lerp(L.rotation.z,lz,k); }); c.legZ=lz; } /* leg 2 is set with the itch pose below */",
    "  { const on=st==='flop'&&c.flopInv, k2=on?(c.flopS||0):0; /* belly-up stretch: as long as it can be */\n"
    "    c.legZ=on?-0.3:0; c.legOff=[0.2*k2,0.2*k2,-0.12*k2,-0.12*k2]; const sc=[0.45*k2,0.45*k2,0.3*k2,0.3*k2];\n"
    "    c.legs.forEach((L,i)=>{ const f=i<2, p0=L.userData.p0||(L.userData.p0=L.position.clone()); const sy0=L.userData.sy0??(L.userData.sy0=L.scale.y); L.scale.y=lerp(L.scale.y,sy0*(1+sc[i]),k);\n"
    "      if(i===2)return; /* leg 2's tilt and position are set with the itch pose below */\n"
    "      L.rotation.z=lerp(L.rotation.z,on?(f?-0.5:-0.3):0,k); L.position.z=lerp(L.position.z,p0.z+c.legOff[i],k); }); }")
rep("lerp(L.position.z,p0.z+(on?0.5:0),kk)); L.rotation.z=lerp(L.rotation.z,on?-0.5:c.legZ,on?kk:k); }",
    "lerp(L.position.z,p0.z+(on?0.5:(c.legOff?c.legOff[2]:0)),on?kk:k)); L.rotation.z=lerp(L.rotation.z,on?-0.5:c.legZ,on?kk:k); }")
open(P, 'w', encoding='utf-8').write(s)
print('v212 applied')
