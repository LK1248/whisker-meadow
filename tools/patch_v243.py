"""v243: collisions around the gate and helpers.
- The gate is hinged and swings open (inward, against the fence) while a cat goes through it, then closes.
- The 'Whisker Meadow' sign stands beside the driveway instead of on the path the family and adopted cats walk.
- Two cats adopted together go through the gate opening side by side (the 2nd one used to walk through the right post),
  and they set off a moment after the family so they don't walk through the people.
- Helpers and volunteers plan a route around trees, beds, bowls, litter boxes, shelter posts, ponds and the big-meadow
  decor instead of walking straight through them, and are pushed out of them like cats are; two helpers don't overlap.
- A runaway plans its way to the gate around obstacles (it used to walk straight there, through anything)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- hinged gate ----
rep("const items=[], bonds={}, helpers=[];", "const items=[], bonds={}, helpers=[]; let gateHinge=null, gateOpen=0;")
rep("  const gate=mesh(G.box,0xe8c89c,{p:[0,0.4,-h],s:[1.06,0.62,0.05]}); fenceGroup.add(gate);",
    "  { const hg=new THREE.Group(); hg.position.set(-0.53,0.4,-h); hg.add(mesh(G.box,0xe8c89c,{p:[0.53,0,0],s:[1.06,0.62,0.05]})); fenceGroup.add(hg); gateHinge=hg; hg.rotation.y=-1.62*gateOpen; } /* hinged on the left post */")
rep("function collide(){",
    "// the gate swings open while a cat goes through it (or waits right at it), then closes\n"
    "function gateTick(dt){ if(!gateHinge)return; const h=LV().half; let want=0;\n"
    "  for(const c of W.cats){ if(c.away>0||c.carried)continue; const p=c.g.position, dx=p.x, dz=p.z+h, d=Math.hypot(dx,dz); if(d>1.5)continue; if(c.outside||c.leaving||c.state==='path'||dz<0.15){ want=1; break; } }\n"
    "  const was=gateOpen; gateOpen=clamp(gateOpen+(want?dt*2.4:-dt*1.3),0,1); if(was<0.02&&gateOpen>=0.02)Snd.pop&&Snd.pop(); gateHinge.rotation.y=-1.62*(gateOpen<0.5?2*gateOpen*gateOpen:1-2*(1-gateOpen)*(1-gateOpen)); }\n"
    "function collide(){")
rep("  collide();", "  collide(); gateTick(dt);")

# ---- sign beside the driveway ----
rep("const sign=new THREE.Group(); sign.position.set(-2.6,0,1.6); sign.rotation.y=0.25;",
    "const sign=new THREE.Group(); sign.position.set(-5.7,0,2.3); sign.rotation.y=0.3; /* beside the driveway, not on the family's path */")

# ---- adopted pair through the gate opening, after the family ----
rep("if(f.byeT>3.2&&!f.walking){ f.walking=true; f.cats.forEach((k,i)=>{ const o=i*0.6; walkPath(k,[new V3(rand(-.2,.2)+o,0,-h-0.9-o*0.4),new V3(-3.6+o,0,-h-2.9-o*0.3),new V3(-3.6+o,0,-h-8.2)],'out',0.85); }); /* side by side, not one inside the other */ f.members.forEach((m,i)=>m.route=routeOut(h,i)); }",
    "if(f.byeT>3.2&&!f.walking){ f.walking=true; f.members.forEach((m,i)=>m.route=routeOut(h,i)); }\n"
    "      if(f.walking&&!f.catsGo&&f.byeT>4.2){ f.catsGo=true; const two=f.cats.length>1; f.cats.forEach((k,i)=>{ const o=i*0.6, gx=two?(i?0.24:-0.24):rand(-.15,.15); walkPath(k,[new V3(gx,0,-h+0.3),new V3(gx,0,-h-0.9-o*0.4),new V3(-3.6+o,0,-h-2.9-o*0.3),new V3(-3.6+o,0,-h-8.2)],'out',0.85); }); } /* through the opening side by side (clear of the posts), after the family has moved off */")
rep("if(f.walking&&k.state!=='path')walkPath(k,[new V3(rand(-.2,.2),0,-h-0.9),",
    "if(f.catsGo&&k.state!=='path')walkPath(k,[new V3(rand(-.2,.2),0,-h-0.9),")

# ---- runaway plans its way to the gate ----
rep("  c.outside=true; if(tag.c===c)tag.c=null; walkPath(c,pts.map(v=>v.clone()),'hide',1.3); c.flick=1;",
    "  c.outside=true; if(tag.c===c)tag.c=null; walkPath(c,planTo(c,0,-h+0.5).concat(pts.slice(1).map(v=>v.clone())),'hide',1.3); c.flick=1; /* around obstacles to the gate, then out */")

# ---- helpers: planned routes ----
rep("    const dx=hp.target.x-p.x, dz=hp.target.z-p.z, d=Math.hypot(dx,dz);\n    if(d<0.12||hp.t<=0)helperArrive(hp);\n    else { hp.heading=angLerp(hp.heading,Math.atan2(dx,dz),dt*6);",
    "    const dx=hp.target.x-p.x, dz=hp.target.z-p.z, d=Math.hypot(dx,dz);\n"
    "    /* route around trees, items, ponds and decor; re-plan when the goal moves (a cat walking off) or now and then */\n"
    "    hp.routeT=(hp.routeT||0)-dt; if(!hp.route||hp.routeT<=0||!hp.routeGoal||Math.hypot(hp.routeGoal.x-hp.target.x,hp.routeGoal.z-hp.target.z)>0.5){ hp.route=planTo(hp,hp.target.x,hp.target.z); hp.routeGoal=hp.target.clone(); hp.routeT=1.5; }\n"
    "    while(hp.route.length&&Math.hypot(hp.route[0].x-p.x,hp.route[0].z-p.z)<0.22)hp.route.shift(); const wp=hp.route.length>1||(hp.route[0]&&d>0.6)?hp.route[0]:hp.target, wx=wp.x-p.x, wz=wp.z-p.z;\n"
    "    if(d<0.12||hp.t<=0){ hp.route=null; helperArrive(hp); }\n"
    "    else { hp.heading=angLerp(hp.heading,Math.atan2(wx,wz),dt*6);")

# ---- helpers: pushed out of obstacles, apart from each other ----
rep("  for(const it of items)if(it.kind==='ball'&&it.tier===1)for(const hp of helpers){",
    "  { const O=navObst(); for(let i=0;i<helpers.length;i++){ const hp=helpers[i], p=hp.g.position; if(!hp.g.visible)continue;\n"
    "    for(const [ox,oz,r] of O){ const dx=p.x-ox, dz=p.z-oz, d=Math.hypot(dx,dz)||0.001, m=r+0.22; if(d<m){ p.x+=dx/d*(m-d); p.z+=dz/d*(m-d); } }\n"
    "    for(let j=i+1;j<helpers.length;j++){ const q=helpers[j].g.position, dx=q.x-p.x, dz=q.z-p.z, d=Math.hypot(dx,dz)||0.001; if(d<0.5){ const k=(0.5-d)/2; p.x-=dx/d*k; p.z-=dz/d*k; q.x+=dx/d*k; q.z+=dz/d*k; } }\n"
    "    p.x=clampX(p.x,0.3); p.z=clampZ(p.z,0.3); } } /* helpers don't walk through things either */\n"
    "  for(const it of items)if(it.kind==='ball'&&it.tier===1)for(const hp of helpers){")
open(P, 'w', encoding='utf-8').write(s)
print('v243 applied')
s = open(P, encoding='utf-8').read()
s = s.replace("window.__wm={S,", "window.__wm={LV,gateSt:()=>({open:gateOpen,rot:gateHinge&&gateHinge.rotation.y}),helpers,makeHelper,runaway,S,", 1)
open(P, 'w', encoding='utf-8').write(s)
