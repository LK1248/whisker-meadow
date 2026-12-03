"""v215: lesson cards polish.
- No corner badges. Instead a large green check flashes over the gentle story every few seconds (about a second each)
  and a large red X flashes over the rushed one at the swipe; the action keeps playing underneath.
- Game-like depth: key light from above and to the side (not from the camera), so the toon shading bands show, plus real
  shadows (the hand shadows the fur, the cat shadows the ground).
- The hand conforms in 3D: every finger is laid onto the cat's actual surface (body and head ellipsoids, found by
  ray casts in the hand's own frame), so outer fingers drop down the flanks, joints bend over the curve of the back,
  head and belly, and the thumb tucks against the side."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- badges out, big check overlay in ----
rep("#demo .badge{position:absolute;right:10px;top:10px;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;box-shadow:0 2px 6px rgba(0,0,0,.25);z-index:2}"
    "#demo .good .badge{background:#5fb35a}#demo .bad .badge{background:#e2574c}#demo .badge svg{width:20px;height:20px}", "")
rep("#demo .ov{position:absolute;inset:0;opacity:0;z-index:1}",
    "#demo .ov{position:absolute;inset:0;opacity:0;z-index:1}#demo .ov.fl{transform-origin:50% 50%;filter:drop-shadow(0 3px 5px rgba(0,0,0,.28))}")
rep("const DEMO_OK='<svg viewBox=\"0 0 24 24\"><path d=\"M5 12.5l4.5 4.5L19 7.5\" fill=\"none\" stroke=\"#fff\" stroke-width=\"3.4\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>';\n"
    "const DEMO_NO='<svg viewBox=\"0 0 24 24\"><path d=\"M6 6l12 12M18 6L6 18\" fill=\"none\" stroke=\"#fff\" stroke-width=\"3.4\" stroke-linecap=\"round\"/></svg>';\n",
    "const DEMO_CK='<svg viewBox=\"0 0 100 75\"><path d=\"M27 39L44 56L75 19\" stroke=\"#4fae4a\" stroke-width=\"11\" stroke-linecap=\"round\" stroke-linejoin=\"round\" fill=\"none\" opacity=\".95\"/></svg>';\n")
rep("<div class=\"ov bx\">${DEMO_X}</div><div class=\"veil\"></div><div class=\"badge\">${DEMO_NO}</div></div>`",
    "<div class=\"veil\"></div><div class=\"ov fl bx\">${DEMO_X}</div></div>`")
rep("<div class=\"dp good\"><canvas></canvas><div class=\"veil\"></div><div class=\"badge\">${DEMO_OK}</div></div>`",
    "<div class=\"dp good\"><canvas></canvas><div class=\"veil\"></div><div class=\"ov fl ck\">${DEMO_CK}</div></div>`")
# flash timing: a quick pop in, about a second, fade out
rep("{ const xp=t-4.0; D.x=xp<0?0:xp<0.25?xp/0.25:xp<1.8?(Math.floor(xp/0.3)%2?0.35:1):Math.max(0,1-(xp-1.8)/0.3); }",
    "D.x=demoFlash(t,3.05);")
rep("  demoFx(D,dt); D.veil=dSeg(t,DG_T-0.6,DG_T)+(1-dSeg(t,0,0.4)); }",
    "  D.x=Math.max(demoFlash(t,2.9),demoFlash(t,6.4),demoFlash(t,11.3));\n"
    "  demoFx(D,dt); D.veil=dSeg(t,DG_T-0.6,DG_T)+(1-dSeg(t,0,0.4)); }")
rep("const DG_T=14.5, DB_T=6.4;",
    "const DG_T=14.5, DB_T=6.4;\n"
    "function demoFlash(t,t0){ const x=t-t0; return x<0||x>1.15?0:x<0.12?x/0.12:x<0.85?1:1-(x-0.85)/0.3; }")
rep("    if(D.kind==='bad'){ D.el.querySelector('.bx').style.opacity=(D.x||0).toFixed(2); D.el.querySelector('.scr').style.opacity=(D.scr||0).toFixed(2); } } }",
    "    const ov=D.el.querySelector(D.kind==='bad'?'.bx':'.ck'), x=D.x||0; if(ov){ ov.style.opacity=x.toFixed(2); ov.style.transform=`scale(${(0.7+0.3*Math.min(1,x*1.6)+0.06*Math.sin(Math.min(1,x)*Math.PI)).toFixed(3)})`; }\n"
    "    if(D.kind==='bad')D.el.querySelector('.scr').style.opacity=(D.scr||0).toFixed(2); } }")

# ---- depth: light from above/side, real shadows ----
rep("function demoScene(kind,src){ const sc=new THREE.Scene(); sc.add(new THREE.HemisphereLight(0xfff4e6,0xb08d6a,0.5)); const d=new THREE.DirectionalLight(0xffe2bd,0.8); d.position.set(2.6,4,2.4); sc.add(d);",
    "function demoScene(kind,src){ const sc=new THREE.Scene(); sc.add(new THREE.HemisphereLight(0xfffaf0,0x9c7b5c,0.5)); const d=new THREE.DirectionalLight(0xfff0d6,0.85); d.position.set(0.4,4.2,2.6); sc.add(d); sc.add(d.target);\n"
    "  d.castShadow=true; d.shadow.mapSize.set(1024,1024); d.shadow.bias=-0.0015; d.shadow.normalBias=0.012; d.shadow.radius=3; { const c=d.shadow.camera; c.left=-1.6; c.right=1.6; c.top=1.6; c.bottom=-1.6; c.near=0.5; c.far=9; }\n"
    "  { const gnd=new THREE.Mesh(new THREE.PlaneGeometry(8,8),new THREE.ShadowMaterial({opacity:0.16})); gnd.rotation.x=-Math.PI/2; gnd.receiveShadow=true; sc.add(gnd); }")
rep("const k=demoCatMesh(src); sc.add(k.g); const sh=demoShadow(); sc.add(sh); const h=demoHand(); k.core.add(h);",
    "const k=demoCatMesh(src); sc.add(k.g); const sh=demoShadow(); sc.add(sh); const h=demoHand(); k.core.add(h);\n"
    "  h.traverse(o=>{ if(o.isMesh)o.castShadow=true; });")
rep("g.scale.setScalar(1.3); g.traverse(o=>{ if(o.isMesh)o.castShadow=false; }); return g; }",
    "g.scale.setScalar(1.45); return g; }")
rep("DM.ren=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true}); DM.ren.setClearColor(0x000000,0);",
    "DM.ren=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true}); DM.ren.setClearColor(0x000000,0); DM.ren.shadowMap.enabled=true; DM.ren.shadowMap.type=THREE.PCFSoftShadowMap;")

# ---- the hand conforms in 3D ----
rep("for(const fg of h.fingers){ fg.rotation.x=curl; fg.j.rotation.x=curl*0.9; } h.thumb.rotation.x=curl*0.6;\n",
    "for(const fg of h.fingers){ fg.rotation.x=curl; fg.j.rotation.x=curl*0.9; fg.position.y=0.012; } h.thumb.rotation.x=curl*0.6; h.thumb.position.y=0.012;\n"
    "  if(w>0)demoConform(D,w,curl);\n")
rep("function demoPlaceHand(D,pos,up,fwd,curl){", "function demoPlaceHand(D,pos,up,fwd,curl,w=1){")
rep("// stroke along the back: u 0 = top of the head",
    "// the cat's outer surface as two ellipsoids (body, head) in core space; distance along a ray to the first one it hits\n"
    "function demoRay(k,o,d){ let best=Infinity; const E=[[DE0.set(0,0,0),DE1.set(0.372,0.342,0.58*k.len+0.01)],[DE2.copy(k.head.position),DE3.set(0.3,0.27,0.27)]];\n"
    "  for(const [c,R] of E){ const ox=(o.x-c.x)/R.x, oy=(o.y-c.y)/R.y, oz=(o.z-c.z)/R.z, dx=d.x/R.x, dy=d.y/R.y, dz=d.z/R.z, a=dx*dx+dy*dy+dz*dz, b=2*(ox*dx+oy*dy+oz*dz), cc=ox*ox+oy*oy+oz*oz-1, q=b*b-4*a*cc;\n"
    "    if(q>=0){ const t=(-b-Math.sqrt(q))/(2*a); if(t>0&&t<best)best=t; } } return best; }\n"
    "const DE0=new THREE.Vector3(),DE1=new THREE.Vector3(),DE2=new THREE.Vector3(),DE3=new THREE.Vector3(),DRo=new THREE.Vector3(),DRd=new THREE.Vector3(),DMi=new THREE.Matrix4();\n"
    "// height of the fur under hand-local (x,z), in hand-local units (null when the ray misses the cat)\n"
    "function demoSurfY(D,x,z){ const h=D.h; DRo.set(x,0.6,z).applyMatrix4(h.matrix); DRd.set(0,-1,0).transformDirection(h.matrix); const t=demoRay(D.k,DRo,DRd); if(!isFinite(t))return null;\n"
    "  return DRo.addScaledVector(DRd,t).applyMatrix4(DMi).y; }\n"
    "// lay each finger onto the fur: the base drops to the surface beside the palm (outer fingers wrap down the flanks), and\n"
    "// both joints bend so the pads follow the curve under them; the thumb tucks against the side. w blends in from the pose\n"
    "function demoConform(D,w,curl){ const h=D.h; h.updateMatrix(); DMi.copy(h.matrix).invert(); const rf=0.027;\n"
    "  for(const fg of h.fingers){ const x=fg.position.x, z0=fg.position.z, L1=fg.j.position.z, L2=L1*0.85, y0=demoSurfY(D,x,z0); if(y0===null)continue;\n"
    "    const by=0.012+clamp(y0+rf-0.012,-0.14,0.03), y1=demoSurfY(D,x,z0+L1), y2=demoSurfY(D,x,z0+L1+L2);\n"
    "    const a1=y1===null?curl+0.5:clamp(Math.atan2(by-(y1+rf),L1),-0.5,1.5), j1=by-Math.sin(a1)*L1, a2=y2===null?a1+0.5:clamp(Math.atan2(j1-(y2+rf),L2),-0.5,1.7);\n"
    "    fg.position.y=lerp(0.012,by,w); fg.rotation.x=lerp(curl,a1,w); fg.j.rotation.x=lerp(curl*0.9,clamp(a2-a1,-0.3,1.3),w); }\n"
    "  const th=h.thumb, ty=demoSurfY(D,0.13,-0.02); if(ty!==null){ th.position.y=lerp(0.012,0.012+clamp(ty+0.03-0.012,-0.12,0.02),w); th.rotation.x=lerp(curl*0.6,clamp(-(ty-0.012)*6,0,1.0),w); } }\n"
    "// stroke along the back: u 0 = top of the head")
rep("demoPlaceHand(D,pos,up,new THREE.Vector3(0,dy,-1),0.32+press*2-lift*0.4); }",
    "demoPlaceHand(D,pos,up,new THREE.Vector3(0.5,dz,-1),0.32+press*2-lift*0.4,clamp(1-lift/0.07,0,1)); }")
rep("demoPlaceHand(D,hp,new THREE.Vector3(0,-1,0),new THREE.Vector3(0.2,0,1),0.28);",
    "demoPlaceHand(D,hp,new THREE.Vector3(0,-1,0),new THREE.Vector3(0.2,0,1),0.28,rub);")

# stroke path follows the true surface (body + head) a little down the near flank; the palm rolls to the fur's slope both ways
rep("function demoStrokeAt(D,u,lift,press){ const k=D.k, z0=k.head0.z+0.05, z1=-0.42*k.len, z=lerp(z0,z1,u), y=demoTop(k,z), e=0.01, dy=0.6*clamp((demoTop(k,z-e)-demoTop(k,z+e))/(2*e),-1.6,1.6);\n"
    "  const up=DV[3].set(0,1,dy).normalize(), pos=new THREE.Vector3(0.02,y,z).addScaledVector(up,0.062+lift-press);",
    "function demoH(k,x,z){ const t=demoRay(k,DRo.set(x,2,z),DRd.set(0,-1,0)); return isFinite(t)?2-t:0; }\n"
    "function demoStrokeAt(D,u,lift,press){ const k=D.k, z0=k.head0.z+0.05, z1=-0.42*k.len, z=lerp(z0,z1,u), x=0.1, y=demoH(k,x,z), e=0.012,\n"
    "    dz=0.6*clamp((demoH(k,x,z-e)-demoH(k,x,z+e))/(2*e),-1.6,1.6), dx=clamp((demoH(k,x-e,z)-demoH(k,x+e,z))/(2*e),-1.2,1.2);\n"
    "  const up=DV[3].set(dx,1,dz).normalize(), pos=new THREE.Vector3(x,y,z).addScaledVector(up,0.07+lift-press);")
rep("add(arm,G.cyl,sl,[0,0,-0.95],[0.09,1.6,0.08]", "add(arm,G.cyl,sl,[0,0,-0.95],[0.078,1.6,0.07]")
open(P, 'w', encoding='utf-8').write(s)
print('v215 applied')
