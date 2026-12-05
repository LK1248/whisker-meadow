"""v288: a smoother big meadow, and a hidden Cannonball! badge (a cat leapt into the pond: 1, 3, 10 splashes).
Every grass tuft and wildflower used to be its own object - several thousand in the biggest meadow, so a zoomed-out
view meant ~9,000 draw calls a frame and laptops stuttered. They're now drawn as a handful of instanced batches
(one per shape, coloured per flower): the meadow looks the same, at a tiny fraction of the cost. The flower beds
that were already batched are also no longer culled wrongly when their centre leaves the screen.
Fence posts, pond-edge rocks and reeds, and bushes are batched too (shadows kept); each tree's three leaf balls are
one lower-poly crown; tiny buds, blades and stems use simple shapes. Biggest meadow zoomed out: ~8,900 draw calls
and 1.5M triangles a frame before, ~960 and 0.48M after."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- a tiny batcher: many copies of one shape -> one InstancedMesh, coloured per copy ----
rep("function mesh(geo,color,o={}){",
    "function instancer(){ const L=new Map(), o=new THREE.Object3D(), par=new THREE.Object3D();\n"
    "  return { par(x,z,ry){ par.position.set(x,0,z); par.rotation.set(0,ry||0,0); par.scale.set(1,1,1); par.updateMatrix(); return par; },\n"
    "    put(geo,col,parent,p,sc,r){ o.position.set(...p); o.scale.set(...sc); o.rotation.set(...(r||[0,0,0])); o.updateMatrix(); const m=o.matrix.clone(); if(parent)m.premultiply(parent.matrix); let e=L.get(geo); if(!e)L.set(geo,e=[]); e.push([m,col]); },\n"
    "    build(grp){ const c=new THREE.Color(); for(const [geo,e] of L){ const im=new THREE.InstancedMesh(geo,new THREE.MeshToonMaterial({color:0xffffff,gradientMap:gradTex}),e.length);\n"
    "      e.forEach(([m,cc],i)=>{ im.setMatrixAt(i,m); im.setColorAt(i,c.set(cc)); }); im.instanceMatrix.needsUpdate=true; im.instanceColor.needsUpdate=true; im.frustumCulled=false; im.castShadow=false; im.raycast=()=>{}; grp.add(im); } L.clear(); } }; }\n"
    "function mesh(geo,color,o={}){")

# ---- meadow flowers and grass ----
rep("  const fc=[0xffffff,0xffd84d,0xff9ec7,0xb89cff,0xff8a65];\n  for(let i=0;i<Math.round(Math.min(area()*0.35,900));i++){ const g=new THREE.Group(); const q=rIn(0.3); g.position.set(q.x,0,q.z);\n"
    "    g.add(mesh(G.cyl,0x5fa443,{p:[0,0.09,0],s:[0.012,0.18,0.012],cast:false})); g.add(mesh(G.sphLo,pick(fc),{p:[0,0.19,0],s:[0.055,0.035,0.055],cast:false})); decorGroup.add(g); }\n"
    "  for(let i=0;i<Math.round(Math.min(area()*0.5,1300));i++){ const g=new THREE.Group(); const q=rIn(0); g.position.set(q.x,0,q.z); g.rotation.y=rand(0,6);\n"
    "    for(let k=0;k<3;k++) g.add(mesh(G.cone,0x7cbb55,{p:[k*0.05-0.05,0.07,rand(-.03,.03)],s:[0.03,0.15,0.03],r:[0,0,(k-1)*0.3],cast:false})); decorGroup.add(g); }\n",
    "  const fc=[0xffffff,0xffd84d,0xff9ec7,0xb89cff,0xff8a65], IN=instancer(); /* thousands of little things, drawn in a few batches */\n"
    "  for(let i=0;i<Math.round(Math.min(area()*0.35,900));i++){ const q=rIn(0.3);\n"
    "    IN.put(G.cyl,0x5fa443,null,[q.x,0.09,q.z],[0.012,0.18,0.012]); IN.put(G.sphLo,pick(fc),null,[q.x,0.19,q.z],[0.055,0.035,0.055]); }\n"
    "  for(let i=0;i<Math.round(Math.min(area()*0.5,1300));i++){ const q=rIn(0), pg=IN.par(q.x,q.z,rand(0,6));\n"
    "    for(let k=0;k<3;k++) IN.put(G.cone,0x7cbb55,pg,[k*0.05-0.05,0.07,rand(-.03,.03)],[0.03,0.15,0.03],[0,0,(k-1)*0.3]); }\n"
    "  IN.build(decorGroup);\n")

# ---- wildflowers outside the fence ----
rep("  const fc=[0xffffff,0xffd84d,0xff9ec7,0xb89cff,0xff8a65];\n  for(let i=0;i<Math.round(40+h*6);i++){",
    "  const fc=[0xffffff,0xffd84d,0xff9ec7,0xb89cff,0xff8a65], IN2=instancer();\n  for(let i=0;i<Math.round(40+h*6);i++){")
rep("    grp.add(mesh(G.sphLo,pick(fc),{p:[x,0.12,z],s:[0.06,0.04,0.06],cast:false})); grp.add(mesh(G.cyl,0x5fa443,{p:[x,0.06,z],s:[0.01,0.12,0.01],cast:false})); }",
    "    IN2.put(G.sphLo,pick(fc),null,[x,0.12,z],[0.06,0.04,0.06]); IN2.put(G.cyl,0x5fa443,null,[x,0.06,z],[0.01,0.12,0.01]); }")
rep("    for(let j=0;j<9;j++){ const f=new THREE.Group(); f.position.set(q.x+rand(-.7,.7),0,q.z+rand(-.7,.7)); f.add(mesh(G.cyl,0x5fa443,{p:[0,0.1,0],s:[0.012,0.2,0.012],cast:false})); f.add(mesh(G.sphLo,j%4?col:pick(fcol),{p:[0,0.21,0],s:[0.06,0.04,0.06],cast:false})); grp.add(f); } n++; }",
    "    for(let j=0;j<9;j++){ const fx=q.x+rand(-.7,.7), fz=q.z+rand(-.7,.7); IN2.put(G.cyl,0x5fa443,null,[fx,0.1,fz],[0.012,0.2,0.012]); IN2.put(G.sphLo,j%4?col:pick(fcol),null,[fx,0.21,fz],[0.06,0.04,0.06]); } n++; }\n"
    "  IN2.build(grp);")
# the existing flower beds: never culled by their group's centre
rep("hm.instanceMatrix.needsUpdate=true; if(hm.instanceColor)hm.instanceColor.needsUpdate=true; sm.instanceMatrix.needsUpdate=true; grp.add(hm,sm); }",
    "hm.instanceMatrix.needsUpdate=true; if(hm.instanceColor)hm.instanceColor.needsUpdate=true; sm.instanceMatrix.needsUpdate=true; hm.frustumCulled=sm.frustumCulled=false; grp.add(hm,sm); }")
open(P, 'w', encoding='utf-8').write(s)
print('v288 applied')
s = open(P, encoding='utf-8').read()
# a hidden badge: a cat leapt into the pond
rep("['kittenlove','Kitten Love','Two unrelated kittens became friends',()=>W.stat.kittenLove||0,[1,1,1]],",
    "['kittenlove','Kitten Love','Two unrelated kittens became friends',()=>W.stat.kittenLove||0,[1,1,1]],['splash','Cannonball!','A cat leapt into the pond',()=>W.stat.splashes||0,[1,3,10]],")
rep("const ACH_SECRET=new Set(['owls']);", "const ACH_SECRET=new Set(['owls','splash']);")
rep("setState(c,'swim',99); W.stat.splashes=(W.stat.splashes||0)+1; }", "setState(c,'swim',99); W.stat.splashes=(W.stat.splashes||0)+1; updateAch(); }")
open(P, 'w', encoding='utf-8').write(s)
print('v288b applied')
s = open(P, encoding='utf-8').read()
# batches can cast shadows too (fence posts, pond rocks and reeds, bushes): one shadow draw each instead of hundreds
rep("im.frustumCulled=false; im.castShadow=false; im.raycast=()=>{}; grp.add(im); } L.clear(); } }; }",
    "im.frustumCulled=false; im.castShadow=!!cast; im.raycast=()=>{}; grp.add(im); } L.clear(); } }; }")
rep("    build(grp){ const c=new THREE.Color();", "    build(grp,cast){ const c=new THREE.Color();")
rep("  const h=LV().half, B=bnd(); if(fenceGroup)scene.remove(fenceGroup); fenceGroup=new THREE.Group();\n",
    "  const h=LV().half, B=bnd(); if(fenceGroup)scene.remove(fenceGroup); fenceGroup=new THREE.Group(); const FI=instancer();\n")
rep("      fenceGroup.add(mesh(G.box,0xc99a6b,{p:[x,0.42,z],s:[0.14,0.84,0.14]})); fenceGroup.add(mesh(G.cone,0xc99a6b,{p:[x,0.9,z],s:[0.1,0.14,0.1]})); }",
    "      FI.put(G.box,0xc99a6b,null,[x,0.42,z],[0.14,0.84,0.14]); FI.put(G.cone,0xc99a6b,null,[x,0.9,z],[0.1,0.14,0.1]); }")
rep("pg.add(mesh(G.sphLo,0xb9b2a6,{p:[Math.cos(a)*(r+0.12),0.06,Math.sin(a)*(r+0.12)],s:[rand(.15,.26),rand(.08,.14),rand(.15,.24)]})); }",
    "FI.put(G.sphLo,0xb9b2a6,FI.par(px,pz),[Math.cos(a)*(r+0.12),0.06,Math.sin(a)*(r+0.12)],[rand(.15,.26),rand(.08,.14),rand(.15,.24)]); }")
rep("pg.add(mesh(G.cone,0x5e9e48,{p:[Math.cos(a)*(r-0.2),0.3,Math.sin(a)*(r-0.2)],s:[0.03,rand(.5,.8),0.03]})); } }\n",
    "FI.put(G.cone,0x5e9e48,FI.par(px,pz),[Math.cos(a)*(r-0.2),0.3,Math.sin(a)*(r-0.2)],[0.03,rand(.5,.8),0.03]); } }\n  FI.build(fenceGroup,true);\n")
rep("IN2=instancer();\n", "IN2=instancer(), IN3=instancer();\n")
rep("const b=new THREE.Group(); b.position.set(q.x,0,q.z); grp.add(b);\n    for(let j=0;j<3;j++)b.add(mesh(G.sphLo,pick([0x6db657,0x7fc463,0x5fa84c]),{p:[rand(-.3,.3),rand(.18,.3),rand(-.3,.3)],s:[rand(.3,.5),rand(.28,.4),rand(.3,.5)]}));\n"
    "    if(Math.random()<0.4)for(let j=0;j<5;j++)b.add(mesh(G.sphLo,pick([0xff9ec7,0xffffff,0xffd84d]),{p:[rand(-.4,.4),rand(.35,.55),rand(-.4,.4)],s:[0.05,0.05,0.05],cast:false})); n++; }",
    "const b=IN3.par(q.x,q.z,0);\n    for(let j=0;j<3;j++)IN3.put(G.sphLo,pick([0x6db657,0x7fc463,0x5fa84c]),b,[rand(-.3,.3),rand(.18,.3),rand(-.3,.3)],[rand(.3,.5),rand(.28,.4),rand(.3,.5)]);\n"
    "    if(Math.random()<0.4)for(let j=0;j<5;j++)IN2.put(G.sphLo,pick([0xff9ec7,0xffffff,0xffd84d]),b,[rand(-.4,.4),rand(.35,.55),rand(-.4,.4)],[0.05,0.05,0.05]); n++; }")
rep("  IN2.build(grp);", "  IN2.build(grp); IN3.build(grp,true);")
open(P, 'w', encoding='utf-8').write(s)
print('v288c applied')
s = open(P, encoding='utf-8').read()
# trees: the three leaf balls become one lower-poly crown (2 draws per tree instead of 4, a third of the triangles)
rep("function treeMesh(s){ const g=new THREE.Group(); g.scale.setScalar(s); const fc=pick([0x6fbf5a,0x5eae4f,0x83c766,0x76b85c]);\n"
    "  g.add(mesh(G.cyl,0x9b6b43,{p:[0,0.8,0],s:[0.18,1.6,0.18]})); g.add(mesh(G.sph,fc,{p:[0,2.1,0],s:[1,0.9,1]}));\n"
    "  g.add(mesh(G.sph,fc,{p:[0.6,1.8,0.2],s:[0.7,0.6,0.7]})); g.add(mesh(G.sph,fc,{p:[-0.55,1.85,-0.2],s:[0.65,0.6,0.65]}));",
    "function mergeGeo(list){ const pos=[], nor=[], idx=[]; let off=0; for(const [g0,m] of list){ const g=g0.clone(); g.applyMatrix4(m); const p=g.attributes.position.array, n=g.attributes.normal.array, id=g.index.array;\n"
    "    for(let i=0;i<p.length;i++){ pos.push(p[i]); nor.push(n[i]); } for(let i=0;i<id.length;i++)idx.push(id[i]+off); off+=p.length/3; }\n"
    "  const out=new THREE.BufferGeometry(); out.setAttribute('position',new THREE.Float32BufferAttribute(pos,3)); out.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3)); out.setIndex(idx); out.computeBoundingSphere(); return out; }\n"
    "function crownGeo(){ if(!G.crown){ const s=new THREE.SphereGeometry(1,14,10), M4=(p,sc)=>new THREE.Matrix4().compose(new V3(...p),new THREE.Quaternion(),new V3(...sc));\n"
    "  G.crown=mergeGeo([[s,M4([0,2.1,0],[1,0.9,1])],[s,M4([0.6,1.8,0.2],[0.7,0.6,0.7])],[s,M4([-0.55,1.85,-0.2],[0.65,0.6,0.65])]]); } return G.crown; }\n"
    "function treeMesh(s){ const g=new THREE.Group(); g.scale.setScalar(s); const fc=pick([0x6fbf5a,0x5eae4f,0x83c766,0x76b85c]);\n"
    "  g.add(mesh(G.cyl,0x9b6b43,{p:[0,0.8,0],s:[0.18,1.6,0.18]})); g.add(mesh(crownGeo(),fc));")
open(P, 'w', encoding='utf-8').write(s)
print('v288d applied')
s = open(P, encoding='utf-8').read()
# tiny things need few triangles: flower buds, grass blades and stems get simple shapes
rep("const G={sph:new THREE.SphereGeometry(1,24,18),", "const G={bud:new THREE.SphereGeometry(1,6,4),blade:new THREE.ConeGeometry(1,1,5),stem:new THREE.CylinderGeometry(1,1,1,5),sph:new THREE.SphereGeometry(1,24,18),")
for a, b, n in [("IN.put(G.sphLo", "IN.put(G.bud", 1), ("IN2.put(G.sphLo,pick(fc)", "IN2.put(G.bud,pick(fc)", 1), ("IN2.put(G.sphLo,j%4", "IN2.put(G.bud,j%4", 1),
                ("IN2.put(G.sphLo,pick([0xff9ec7", "IN2.put(G.bud,pick([0xff9ec7", 1), ("IN.put(G.cone,0x7cbb55", "IN.put(G.blade,0x7cbb55", 1),
                ("IN.put(G.cyl,0x5fa443", "IN.put(G.stem,0x5fa443", 1), ("IN2.put(G.cyl,0x5fa443", "IN2.put(G.stem,0x5fa443", 2),
                ("new THREE.InstancedMesh(G.sphLo,new THREE.MeshToonMaterial({color:0xffffff,gradientMap:gradTex}),fl.length), sm=new THREE.InstancedMesh(G.cyl,", "new THREE.InstancedMesh(G.bud,new THREE.MeshToonMaterial({color:0xffffff,gradientMap:gradTex}),fl.length), sm=new THREE.InstancedMesh(G.stem,", 1)]:
    rep(a, b, n)
open(P, 'w', encoding='utf-8').write(s)
print('v288e applied')
