"""v263: family members no longer walk through each other.
- Each member gets its own lane: they start side by side 0.6 m apart and keep that offset at every turn of the path
  in and out (the routes used to pinch everyone through the same corner point).
- A soft push keeps any two family members (and the drop-off visitor) at least ~0.5 m apart while they move."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function routeIn(h,i,n){ const gx=(i-(n-1)/2)*0.65; return [new V3(-3.6+gx*0.5,0,-h-8.3),new V3(-3.6,0,-h-2.9),new V3(gx,0,-h-1.05)]; }\n"
    "function routeOut(h,i){ return [new V3(-3.6,0,-h-2.9),new V3(-3.6+i*0.3-0.3,0,-h-8.3)]; }",
    "function routeIn(h,i,n){ const gx=(i-(n-1)/2)*0.65, ox=(i-(n-1)/2)*0.6; /* each person keeps their own lane */ return [new V3(-3.6+ox,0,-h-8.3),new V3(-3.6+ox,0,-h-2.9-ox*0.5),new V3(gx,0,-h-1.05)]; }\n"
    "function routeOut(h,i,n=3){ const ox=(i-(n-1)/2)*0.6; return [new V3(-3.6+ox,0,-h-2.9+ox*0.5),new V3(-3.6+ox,0,-h-8.3)]; }\n"
    "// people never overlap: a soft push keeps them about half a metre apart\n"
    "function sepPeople(ps,dt){ const R=0.5, k=Math.min(1,dt*12); for(let a=0;a<ps.length;a++)for(let b=a+1;b<ps.length;b++){ if(!ps[a].g.visible||!ps[b].g.visible)continue; const A=ps[a].g.position, B=ps[b].g.position, dx=B.x-A.x, dz=B.z-A.z, d=Math.hypot(dx,dz);\n"
    "  if(d<R){ const ux=d>1e-4?dx/d:1, uz=d>1e-4?dz/d:0, push=(R-d)*0.5*k; A.x-=ux*push; A.z-=uz*push; B.x+=ux*push; B.z+=uz*push; } } }")
rep("m.g.visible=false; m.g.position.set(-3.6+i*0.3,0,-h-8.3);", "m.g.visible=false; m.g.position.set(-3.6+(i-(n-1)/2)*0.6,0,-h-8.3);")
rep("f.members.forEach((m,i)=>{ m.kneel=false; m.g.visible=true; m.route=routeOut(h,i); });", "f.members.forEach((m,i)=>{ m.kneel=false; m.g.visible=true; m.route=routeOut(h,i,f.members.length); });")
rep("f.members.forEach((m,i)=>m.route=routeOut(h,i));", "f.members.forEach((m,i)=>m.route=routeOut(h,i,f.members.length));")
rep("function updateFamilyMeshes(dt,t){ updateCars(dt); const f=W.family; if(f)f.members.forEach((m,i)=>stepPerson(m,dt,t,i===1&&(f.state==='arrive'||f.state==='bye'))); if(W.dropoff)stepPerson(W.dropoff.p,dt,t,false); }",
    "function updateFamilyMeshes(dt,t){ updateCars(dt); const f=W.family; if(f)f.members.forEach((m,i)=>stepPerson(m,dt,t,i===1&&(f.state==='arrive'||f.state==='bye'))); if(W.dropoff)stepPerson(W.dropoff.p,dt,t,false);\n"
    "  const ps=[...(f?f.members:[]),...(W.dropoff&&W.dropoff.p?[W.dropoff.p]:[])]; if(ps.length>1)sepPeople(ps,dt); }")
open(P, 'w', encoding='utf-8').write(s)
print('v263 applied')
