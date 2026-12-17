"""v388: from the play log.
- Adoption Day: families were held all day because a stray was 'owed' (a big meadow is under half full most of the time),
  and mama drop-offs kept arriving. Now on Adoption Day no strays are owed or dropped off (unless the meadow is at its floor),
  and petting / recent events no longer hold the next family.
- Laser stutter: the path finder rebuilt a whole-meadow grid against every obstacle for each cat, twice a second (~54 ms each
  on desktop). The obstacle grid is now stamped locally and cached, the nearest-free-cell search is a ring search, and at
  most 2 laser re-routes run per frame.
- Grooming arch: cats noticed it only within 3.3 m, below groom 75, 12% of decisions. Now 6 m, below groom 92, 18%,
  with a short per-cat cooldown.
- Cat gym 1.3x bigger, catnip patch 1.5x bigger (and noticed from farther away)."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

# ---- Adoption Day holds ----
rep("""function famHold(){ return !!(W.stat.aday&&!carQ.length&&(strayDue||W.cats.length<=adayFloor()))||!!FAM||!uiGapOk()||petRecent()||cardUp()||!!cam.meet||meetQ.length>0||!!(W.dropoff&&!W.dropoff.gift)||!!W.runaway||!!fairForce()||!!tips.cur||W.time-(W.lastEv??-999)<20; }""",
"""function famHold(){ const A=!!W.stat.aday; return !!(A&&!carQ.length&&W.cats.length<=adayFloor())||!!FAM||!uiGapOk()||(!A&&petRecent())||cardUp()||!!cam.meet||meetQ.length>0||!!(W.dropoff&&!W.dropoff.gift)||!!W.runaway||!!fairForce()||!!tips.cur||(!A&&W.time-(W.lastEv??-999)<20); } /* Adoption Day: families keep coming */""")
rep("""  if(!W.dropoff&&occ()<0.51){ if(!strayDue){""","""  const adayNo=!!W.stat.aday&&W.cats.length>adayFloor(); /* Adoption Day: no strays, the gate is for families */
  if(adayNo)strayDue=false; else if(!W.dropoff&&occ()<0.51){ if(!strayDue){""")
rep("""    if(!firstBye()&&!strayHold()&&(!famDue()||strayDue)""","""    if(!adayNo&&!firstBye()&&!strayHold()&&(!famDue()||strayDue)""")

# ---- path finder ----
rep("""  const pad=0.34*c.g.scale.x+0.12, O=navObst(), cost=new Float32Array(N); /* -1 = inside an obstacle; >0 = too close to one (costly, not forbidden) */
  for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){ const x=x0+i*S, z=z0+j*S; let k=0; for(const [ox,oz,r] of O){ const d=Math.hypot(x-ox,z-oz); if(d<r){ k=-1; break; } if(d<r+pad)k=Math.max(k,2+8*(1-(d-r)/pad)); } cost[j*nx+i]=k; }""",
"""  const pad=Math.round((0.34*c.g.scale.x+0.12)*20)/20, O=navObst(), cost=navCost(O,pad,x0,z0,nx,nz,S); /* -1 = inside an obstacle; >0 = too close to one (costly, not forbidden) */""")
rep("""  if(cost[gj*nx+gi]!==0){ exact=false; let bd=1e9, bi=gi, bj=gj; for(let j=0;j<nz;j++)for(let i=0;i<nx;i++)if(cost[j*nx+i]===0){ const d=(i-gi)**2+(j-gj)**2; if(d<bd){ bd=d; bi=i; bj=j; } } gi=bi; gj=bj; }""",
"""  if(cost[gj*nx+gi]!==0){ exact=false; let bd=1e9, bi=gi, bj=gj; for(let rr=1;rr<=Math.max(nx,nz)&&bd===1e9;rr++){ for(let j=Math.max(0,gj-rr);j<=Math.min(nz-1,gj+rr);j++)for(let i=Math.max(0,gi-rr);i<=Math.min(nx-1,gi+rr);i++){ if(Math.max(Math.abs(i-gi),Math.abs(j-gj))!==rr||cost[j*nx+i]!==0)continue; const d=(i-gi)**2+(j-gj)**2; if(d<bd){ bd=d; bi=i; bj=j; } } } gi=bi; gj=bj; } /* nearest free cell, ring by ring */""")
rep("""function planTo(c,tx,tz){""","""const NAVC=new Map(); /* obstacle cost grids, cached until the items move */
function navCost(O,pad,x0,z0,nx,nz,S){ const key=x0+','+z0+','+nx+','+nz+','+pad+'|'+O.map(o=>o[0].toFixed(2)+','+o[1].toFixed(2)+','+o[2].toFixed(2)).join(';'); let cost=NAVC.get(key); if(cost)return cost;
  cost=new Float32Array(nx*nz); for(const [ox,oz,r] of O){ const R=r+pad, i0=Math.max(0,Math.floor((ox-R-x0)/S)), i1=Math.min(nx-1,Math.ceil((ox+R-x0)/S)), j0=Math.max(0,Math.floor((oz-R-z0)/S)), j1=Math.min(nz-1,Math.ceil((oz+R-z0)/S));
    for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){ const n=j*nx+i; if(cost[n]<0)continue; const d=Math.hypot(x0+i*S-ox,z0+j*S-oz); if(d<r)cost[n]=-1; else if(d<R)cost[n]=Math.max(cost[n],2+8*(1-(d-r)/pad)); } } /* each obstacle stamps only the cells near it */
  if(NAVC.size>=8)NAVC.delete(NAVC.keys().next().value); NAVC.set(key,cost); return cost; }
function planTo(c,tx,tz){""")
rep("""{ c.lpT=(c.lpT||0)-dt; if(c.lpT<=0){ c.lpT=0.5; c.lPath=losBlocked(c,laser.pos)?planTo(c,laser.pos.x,laser.pos.z):null;""",
"""{ c.lpT=(c.lpT||0)-dt; if(lpAt!==W.time){ lpAt=W.time; lpN=0; } if(c.lpT<=0&&lpN<2){ c.lpT=0.5; const bl=losBlocked(c,laser.pos); if(bl)lpN++; c.lPath=bl?planTo(c,laser.pos.x,laser.pos.z):null; /* at most 2 re-routes a frame */""")
rep("""const laser={pos:new V3(),lastMove:-99,active:false};""","""const laser={pos:new V3(),lastMove:-99,active:false}; let lpAt=-1, lpN=0;""")

# ---- grooming arch appeal ----
rep("""  if(s.groom<75&&c.age>0.3&&Math.random()<0.12){ const a=nearest(items.filter(i=>i.kind==='spa'),c); if(a&&dist2(a.pos,p)<11){""",
"""  if(s.groom<92&&c.age>0.3&&W.time>(c.spaCD||0)&&Math.random()<0.18){ const a=nearest(items.filter(i=>i.kind==='spa'),c); if(a&&dist2(a.pos,p)<36){ c.spaCD=W.time+rand(20,40);""")

# ---- bigger gym and catnip ----
rep("""function itemR(it){""","""const GYM_K=1.3, NIP_K=1.5; /* gym and catnip patch drawn bigger */
function itemR(it){""")
rep("""({nip:0.5,gym:0.95,""","""({nip:0.5*NIP_K,gym:0.95*GYM_K,""")
rep("""return new V3(it.pos.x+0.7*Math.cos(r),0,it.pos.z-0.7*Math.sin(r)); }""","""return new V3(it.pos.x+0.7*GYM_K*Math.cos(r),0,it.pos.z-0.7*GYM_K*Math.sin(r)); }""")
rep("""placeSpot(kind==='gym'?2.4:""","""placeSpot(kind==='gym'?2.4*GYM_K:kind==='nip'?1.4*NIP_K:""")
rep("""  else if(kind==='nip'){ g.add(mesh(G.box,0xb07a4f,""","""  else if(kind==='nip'){ const g0=g; { const g=new THREE.Group(); g.scale.setScalar(NIP_K); g0.add(g); g.add(mesh(G.box,0xb07a4f,""")
rep("""g.add(mesh(G.sph,0xb48cff,{p:[x,0.52,z],s:[0.04,0.06,0.04],cast:false})); } }""","""g.add(mesh(G.sph,0xb48cff,{p:[x,0.52,z],s:[0.04,0.06,0.04],cast:false})); } } }""")
rep("""  else if(kind==='gym'){ g.add(mesh(G.box,0xd9c3a3,{p:[0,0.03,0],s:[2.1,0.06,0.9]}));""","""  else if(kind==='gym'){ const g0=g; { const g=new THREE.Group(); g.scale.setScalar(GYM_K); g0.add(g); g.add(mesh(G.box,0xd9c3a3,{p:[0,0.03,0],s:[2.1,0.06,0.9]}));""")
# the gym's spots line is the second of two identical lines (tree first)
a="""    it.spots=lv.map(([x,y,z])=>[x,y+0.04,z]); it.occ=it.spots.map((_,i)=>(it.occ&&it.occ[i])||null); }"""
assert s.count(a)==2; k=s.index(a,s.index("else if(kind==='gym'){ const g0=g;"))
s=s[:k]+"""    it.spots=lv.map(([x,y,z])=>[x*GYM_K,y*GYM_K+0.04,z*GYM_K]); it.occ=it.spots.map((_,i)=>(it.occ&&it.occ[i])||null); } }"""+s[k+len(a):]
rep("""({post:0.62,nip:0.3,""","""({post:0.62,nip:0.45,""")
rep("""if(s.fun<85&&c.age>0.3&&Math.random()<0.07){ const n=nearest(items.filter(i=>i.kind==='nip'),c); if(n&&dist2(n.pos,p)<9){ const [x,z]=approach(c,n,0.75);""",
"""if(s.fun<85&&c.age>0.3&&Math.random()<0.07){ const n=nearest(items.filter(i=>i.kind==='nip'),c); if(n&&dist2(n.pos,p)<25){ const [x,z]=approach(c,n,0.75*NIP_K);""")
open(p,'w',encoding='utf-8').write(s)
print('ok')
# ---- Adoption Day floor: from the cats you had when the day started, not a third of the meadow's capacity ----
s=open(p,encoding='utf-8').read()
rep("""W.stat.aday={t:len,len,n:0,goal:ADAY_GOAL,won:false}""","""W.stat.aday={t:len,len,n:0,goal:ADAY_GOAL,won:false,c0:W.cats.length}""")
rep("""function adayFloor(){ return Math.max(3,Math.ceil(LV().cap/3)); }""","""function adayFloor(){ const A=W.stat.aday; return Math.max(3,Math.min(Math.ceil(LV().cap/3),(A&&A.c0?A.c0:W.cats.length)-ADAY_GOAL)); }""")
open(p,'w',encoding='utf-8').write(s)
print('ok2')
