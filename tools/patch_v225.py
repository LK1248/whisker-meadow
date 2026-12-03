"""v225: lesson cards - after each stroke the hand returns from the rump to the head in one smooth arc through the air
(straight line between the two ends, one lift, palm tilt blended), instead of retracing the back's bumps."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function demoStrokeAt(D,u,lift,press){",
    "// where the hand rests on the fur at stroke position u (pos already lifted off the fur by the palm's thickness)\n"
    "function demoSurf(k,u){ const z0=k.head0.z+0.05, z1=-0.42*k.len, z=lerp(z0,z1,u), x=0.16, y=demoH(k,x,z), e=0.012,\n"
    "    dz=0.6*clamp((demoH(k,x,z-e)-demoH(k,x,z+e))/(2*e),-1.6,1.6), dx=clamp((demoH(k,x-e,z)-demoH(k,x+e,z))/(2*e),-1.2,1.2);\n"
    "  const up=new THREE.Vector3(dx,1,dz).normalize(); return [new THREE.Vector3(x,y,z).addScaledVector(up,0.07),up]; }\n"
    "// back from the rump to the head: one smooth arc through the air, not along the back\n"
    "function demoReturn(D,e,h,l0,l1){ const [p1,u1]=demoSurf(D.k,1), [p0,u0]=demoSurf(D.k,0), r=e;\n"
    "  const pos=p1.clone().lerp(p0,r), up=u1.clone().lerp(u0,r).normalize(); pos.addScaledVector(up,lerp(l1,l0,r)); pos.y+=Math.sin(Math.PI*r)*h;\n"
    "  const lift=lerp(l1,l0,r)+Math.sin(Math.PI*r)*h; demoPlaceHand(D,pos,up,new THREE.Vector3(-1,0,0),0.32-lift*0.4,clamp(1-lift/0.07,0,1)); D.lu=1-r; }\n"
    "function demoStrokeAt(D,u,lift,press){")
rep("else { const r=(ph-DG_ON)/DG_BK, e=dS(r); demoStrokeAt(D,1-e,0.06+Math.sin(Math.PI*r)*0.22,0); demoBar(D,DG_ON,DG_BK,ph,1); }",
    "else { const r=(ph-DG_ON)/DG_BK; demoReturn(D,dS(r),0.2,0.05,0); demoBar(D,DG_ON,DG_BK,ph,1); }")
rep("else { const r=(ph-DB_ON)/DB_BK; demoStrokeAt(D,1-dS(r),0.03+Math.sin(Math.PI*r)*0.1,0); demoBar(D,DB_ON,DB_BK,ph,1); } }",
    "else { const r=(ph-DB_ON)/DB_BK; demoReturn(D,dS(r),0.1,0,0); demoBar(D,DB_ON,DB_BK,ph,1); } }")
open(P, 'w', encoding='utf-8').write(s)
print('v225 applied')
