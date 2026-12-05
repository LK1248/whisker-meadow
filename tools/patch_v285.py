"""v285: late-game items, steeper prices, an Adoption Day car queue, big leaps, kitten star points, mug postcard.
- Prices climb faster with meadow size: x(1 + 0.9 per size past the second) instead of 0.6 (x1.9, x2.8 ... x6.4).
- Three new things to save up for, each unlocked by meadow size and stars, up to 2 of each, each copy pricier:
  Catnip patch (3rd meadow, 3 stars): cats wander over, roll around blissfully, lots of fun.
  Cat gym (4th meadow, 4 stars): two towers and a rope bridge, 5 perches, perching there is extra fun.
  Grooming arch (5th meadow, 4 stars): scruffy cats walk through the brushes and come out tidier.
- Adoption Day: while a family is visiting, up to two more cars pull up and wait in line behind. When the family
  leaves, the next car moves up and its family gets out. When the day ends, the waiting cars back up, pull out into
  the other lane, drive around the car in front, merge back and drive off.
- A cat whose way is blocked while walking somewhere (to a family, back, home) now leaps right over the obstacle -
  really high over cat trees, gyms and roofs - instead of hopping in place against it.
- Every kitten born is worth 10 star points (was 2).
- Mug postcard: the cat looks at the mug instead of burying its face in its chest, and the whole head is in frame.
- Leaps now really leave the ground (the leap pose used to pin the body down, so a stuck cat hopped in place forever).
- Chasing the laser, a cat leaps clean over a tree, gym, roof or other item in the way - never over a pond.
- Adoption Day lasts 720 s (was 420), and always costs $1,000 (no more free tickets every 5th home).
- Ears ease back as the red meter fills and come forward again as it drains, instead of snapping back at the end.
- All postcards are framed a little wider so no ear or tail gets clipped at the edge.
- Cats play with balls more often, and tapping a ball sends up to 3 nearby cats racing over to pounce on it."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- mug postcard ----
rep("const MUG_LOOK=[1.05,0];", "const MUG_LOOK=[0.3,0], MUG_CAM=[[0.3,1.05,3.3],[0,0.6,0]];")
rep("c.head.rotation.set(MUG_LOOK[0],MUG_LOOK[1],0); }); camAt([0.3,0.9,2.8],[0,0.45,0]);",
    "c.head.rotation.set(MUG_LOOK[0],MUG_LOOK[1],0); }); camAt(MUG_CAM[0],MUG_CAM[1]);")

# ---- kittens count for stars ----
rep("W.stat.kittens*2+", "W.stat.kittens*10+")

# ---- prices ----
rep("const PRICE_LV=()=>1+0.6*Math.max(0,W.level-2);", "const PRICE_LV=()=>1+0.9*Math.max(0,W.level-2);")
rep("const PRICE_G={ball:1.15,", "const PRICE_G={nip:1.5,gym:1.5,spa:1.5,ball:1.15,")

# ---- new items: shop ----
rep("  {id:'litter',name:()=>TIERS.litter[W.tier.litter-1],desc:'Fresher meadow',cost:()=>grow('litter',20),max:()=>W.level+1,buy(){addItem('litter');}},\n",
    "  {id:'litter',name:()=>TIERS.litter[W.tier.litter-1],desc:'Fresher meadow',cost:()=>grow('litter',20),max:()=>W.level+1,buy(){addItem('litter');}},\n"
    "  {id:'nip',lv:3,name:()=>'Catnip patch',desc:'Rolling, purring bliss',cost:()=>grow('nip',150),need:()=>3,max:()=>2,buy(){addItem('nip');}},\n"
    "  {id:'gym',lv:4,name:()=>'Cat gym',desc:'5 perches & a rope bridge',cost:()=>grow('gym',450),need:()=>4,max:()=>2,buy(){addItem('gym');}},\n"
    "  {id:'spa',lv:5,name:()=>'Grooming arch',desc:'Cats brush themselves',cost:()=>grow('spa',380),need:()=>4,max:()=>2,buy(){addItem('spa');}},\n")
rep("const cards=SHOP.map(it=>{", "const cards=SHOP.filter(it=>!it.lv||W.level>=it.lv).map(it=>{")
rep("const IC={", "const IC={"
    "nip:'<rect x=\"3\" y=\"14\" width=\"18\" height=\"6\" rx=\"1.5\" fill=\"#b07a4f\"/><circle cx=\"7\" cy=\"12.5\" r=\"3\" fill=\"#6cbf6a\"/><circle cx=\"12\" cy=\"11\" r=\"3.6\" fill=\"#5aa85a\"/><circle cx=\"17\" cy=\"12.5\" r=\"3\" fill=\"#6cbf6a\"/><circle cx=\"9.5\" cy=\"7\" r=\"1.4\" fill=\"#b48cff\"/><circle cx=\"15\" cy=\"7.6\" r=\"1.4\" fill=\"#b48cff\"/>',"
    "gym:'<rect x=\"2\" y=\"20\" width=\"20\" height=\"2\" rx=\"1\" fill=\"#d9c3a3\"/><rect x=\"5\" y=\"6\" width=\"2\" height=\"14\" fill=\"#c8a27a\"/><rect x=\"17\" y=\"3\" width=\"2\" height=\"17\" fill=\"#c8a27a\"/><rect x=\"6\" y=\"10\" width=\"12\" height=\"1.8\" fill=\"#d9b48a\"/><path d=\"M6 8.5q6 1.6 12 0\" fill=\"none\" stroke=\"#a98058\" stroke-width=\"1\"/><rect x=\"2.5\" y=\"15\" width=\"7\" height=\"2\" rx=\"1\" fill=\"#9a86cf\"/><rect x=\"2.5\" y=\"5\" width=\"7\" height=\"2\" rx=\"1\" fill=\"#9a86cf\"/><rect x=\"14.5\" y=\"2.5\" width=\"7\" height=\"2\" rx=\"1\" fill=\"#9a86cf\"/><rect x=\"14.5\" y=\"14\" width=\"7\" height=\"2\" rx=\"1\" fill=\"#9a86cf\"/>',"
    "spa:'<path d=\"M5 21V9a7 7 0 0 1 14 0v12\" fill=\"none\" stroke=\"#c99a6b\" stroke-width=\"2.6\"/><g stroke=\"#ff8fb1\" stroke-width=\"1.7\" stroke-linecap=\"round\"><path d=\"M7.2 11h2.6M7.2 14h2.6M7.2 17h2.6M16.8 11h-2.6M16.8 14h-2.6M16.8 17h-2.6M10 5.8l.9 2.2M14 5.8l-.9 2.2M12 5v2.4\"/></g>',")

# ---- new items: footprint, placement, obstacles ----
rep("({bowl:0.34,litter:T>=2?0.62:0.52,", "({nip:0.5,gym:0.95,bowl:0.34,litter:T>=2?0.62:0.52,")
rep("placeSpot(kind==='tree'||kind==='ball'?1.8:1.4)", "placeSpot(kind==='gym'?2.4:kind==='tree'||kind==='ball'||kind==='spa'?1.8:1.4)")
rep("function itemFoot(it){ return it.kind==='shelter'?1.25:", "function itemFoot(it){ return it.kind==='shelter'?1.25:it.kind==='spa'?0.6:")
rep("L.push(it.kind==='tree'?[it.pos.x,it.pos.z,r,'big',0]:[it.pos.x,it.pos.z,r,'low',({bowl:0.32,",
    "L.push(it.kind==='tree'||it.kind==='gym'?[it.pos.x,it.pos.z,r,'big',0]:[it.pos.x,it.pos.z,r,'low',({nip:0.3,bowl:0.32,")
rep("if(it.kind==='tree'){ big.push([it.pos.x,it.pos.z,itemR(it)]); } else if(it.kind==='shelter'){",
    "if(it.kind==='tree'||it.kind==='gym'){ big.push([it.pos.x,it.pos.z,itemR(it)]); } else if(it.kind==='shelter'||it.kind==='spa'){")
rep("function navObst(){ const L=[]; for(const it of items){ if(it.kind==='shelter'){",
    "function navObst(){ const L=[]; for(const it of items){ if(it.kind==='shelter'||it.kind==='spa'){")
rep("(air(c)&&((it.kind!=='tree'&&it.kind!=='shelter')||c.vault))", "((air(c)||c.vault)&&((it.kind!=='tree'&&it.kind!=='shelter'&&it.kind!=='gym')||c.vault))")

# ---- new items: models ----
rep("  g.traverse(o=>{ if(o.isMesh)o.userData.item=it; });\n}",
    "  else if(kind==='nip'){ g.add(mesh(G.box,0xb07a4f,{p:[0,0.12,0],s:[1.0,0.24,0.62]})); g.add(mesh(G.box,0x6b4a32,{p:[0,0.245,0],s:[0.9,0.02,0.52],cast:false}));\n"
    "    for(const [x,z,k] of [[-0.32,-0.12,1],[-0.12,0.12,0.9],[0.1,-0.1,1.1],[0.32,0.1,0.95],[-0.35,0.14,0.8],[0.3,-0.15,0.85],[0,0.02,1]]){ g.add(mesh(G.sph,k>0.95?0x5aa85a:0x6cbf6a,{p:[x,0.3,z],s:[0.14*k,0.12*k,0.14*k]})); }\n"
    "    for(const [x,z] of [[-0.2,0],[0.05,0.15],[0.22,-0.05],[-0.05,-0.16]]){ g.add(mesh(G.cyl,0x4f8f4f,{p:[x,0.4,z],s:[0.012,0.22,0.012],cast:false})); g.add(mesh(G.sph,0xb48cff,{p:[x,0.52,z],s:[0.04,0.06,0.04],cast:false})); } }\n"
    "  else if(kind==='gym'){ g.add(mesh(G.box,0xd9c3a3,{p:[0,0.03,0],s:[2.1,0.06,0.9]}));\n"
    "    const lv=[[-0.7,0.65,0],[-0.7,1.35,0],[0,1.38,0],[0.7,0.85,0],[0.7,1.95,0]];\n"
    "    g.add(mesh(G.cyl,0xc8a27a,{p:[-0.7,0.675,0],s:[0.1,1.35,0.1]})); g.add(mesh(G.cyl,0xc8a27a,{p:[0.7,0.975,0],s:[0.1,1.95,0.1]}));\n"
    "    for(const [x,top] of [[-0.7,1.35],[0.7,1.95]])for(let i=0;i<Math.round(top/0.13)-1;i++)g.add(mesh(new THREE.TorusGeometry(0.105,0.02,6,16),0xa98058,{p:[x,0.15+i*0.13,0],r:[Math.PI/2,0,0],cast:false}));\n"
    "    for(const [x,y,z] of lv){ if(x===0)continue; g.add(mesh(G.cyl,0x9a86cf,{p:[x,y,z],s:[0.36,0.08,0.36]})); g.add(mesh(G.sph,0xb6a5e3,{p:[x,y+0.05,z],s:[0.29,0.05,0.29],cast:false})); }\n"
    "    g.add(mesh(G.box,0xd9b48a,{p:[0,1.36,0],s:[1.05,0.05,0.34]})); for(let i=-4;i<=4;i++)g.add(mesh(G.box,0xc19a6b,{p:[i*0.115,1.39,0],s:[0.03,0.012,0.34],cast:false}));\n"
    "    for(const z of [-0.17,0.17]){ const pts=[]; for(let i=0;i<=12;i++){ const t=i/12; pts.push(new V3(-0.62+t*1.24,1.62-Math.sin(t*Math.PI)*0.1,z)); } g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts),new THREE.LineBasicMaterial({color:0x8a6a48}))); for(const x of [-0.55,0.55])g.add(mesh(G.cyl,0x8a6a48,{p:[x,1.5,z],s:[0.01,0.24,0.01],cast:false})); }\n"
    "    g.add(mesh(G.cyl,0xffffff,{p:[0.95,1.72,0.2],s:[0.006,0.42,0.006],cast:false})); it.toy=mesh(G.sph,0xff8fb1,{p:[0.95,1.5,0.2],s:[0.06,0.06,0.06]}); g.add(it.toy);\n"
    "    g.add(mesh(G.sph,0xf4a6b8,{p:[0.05,0.55,0.32],s:[0.3,0.07,0.2]})); for(const x of [-0.25,0.35])g.add(mesh(G.cyl,0xa98058,{p:[x,0.3,0.32],s:[0.022,0.6,0.022]}));\n"
    "    it.spots=lv.map(([x,y,z])=>[x,y+0.04,z]); it.occ=it.spots.map((_,i)=>(it.occ&&it.occ[i])||null); }\n"
    "  else if(kind==='spa'){ it.posts=[[-0.42,0],[0.42,0]]; g.add(mesh(G.box,0x8fd0a0,{p:[0,0.015,0],s:[1.05,0.03,1.5],cast:false,recv:true}));\n"
    "    for(const x of [-0.42,0.42]){ g.add(mesh(G.cyl,0xc99a6b,{p:[x,0.47,0],s:[0.07,0.94,0.07]})); for(let y=0.16;y<0.8;y+=0.11)for(const z of [-0.05,0.05])g.add(mesh(G.cyl,0xff8fb1,{p:[x-Math.sign(x)*0.12,y,z],s:[0.022,0.16,0.022],r:[0,0,Math.PI/2],cast:false})); }\n"
    "    g.add(mesh(G.box,0xc99a6b,{p:[0,0.96,0],s:[0.98,0.09,0.18]})); g.add(mesh(G.box,0xffd84d,{p:[0,1.12,0],s:[0.34,0.22,0.04]})); g.add(mesh(G.sph,0xff8fb1,{p:[0,1.12,0.025],s:[0.07,0.06,0.01],cast:false}));\n"
    "    for(let x=-0.27;x<=0.28;x+=0.09)for(const z of [-0.05,0.05])g.add(mesh(G.cyl,0xff8fb1,{p:[x,0.84,z],s:[0.02,0.14,0.02],cast:false})); }\n"
    "  g.traverse(o=>{ if(o.isMesh)o.userData.item=it; });\n}")
rep("else if(it.kind==='tree'&&it.toy){ it.toy.position.x=0.3+Math.sin(W.time*2)*0.04; }",
    "else if(it.kind==='tree'&&it.toy){ it.toy.position.x=0.3+Math.sin(W.time*2)*0.04; } else if(it.kind==='gym'&&it.toy){ it.toy.position.x=0.95+Math.sin(W.time*2.2)*0.04; }")

# ---- new items: behaviour ----
rep("i.kind==='tree'&&freeSpot(i)>=0", "(i.kind==='tree'||i.kind==='gym')&&freeSpot(i)>=0")
rep("case 'perch': s.fun=Math.min(100,s.fun+dt*0.5);", "case 'perch': s.fun=Math.min(100,s.fun+dt*(c.useItem&&c.useItem.kind==='gym'?1.2:0.5));")
rep("  if(lickSocial(c))return;\n",
    "  if(lickSocial(c))return;\n"
    "  if(s.fun<85&&c.age>0.3&&Math.random()<0.07){ const n=nearest(items.filter(i=>i.kind==='nip'),c); if(n&&dist2(n.pos,p)<9){ const [x,z]=approach(c,n,0.75); goTo(c,x,z,'nip',n); return; } } /* catnip: roll in bliss */\n"
    "  if(s.groom<75&&c.age>0.3&&Math.random()<0.12){ const a=nearest(items.filter(i=>i.kind==='spa'),c); if(a&&dist2(a.pos,p)<11){ const sd=p.z<a.pos.z?-1:1; goTo(c,a.pos.x,a.pos.z+sd*0.95,'spa1',{it:a,sd}); return; } } /* walk through the grooming arch */\n")
rep("  setState(c,'idle',rand(2,5));\n}\nfunction bat(",
    "  if(a==='nip'&&it){ c.heading=Math.atan2(it.pos.x-c.g.position.x,it.pos.z-c.g.position.z); setState(c,'flop',rand(5,8)); c.petT=0; c.s.fun=Math.min(100,c.s.fun+25); c.s.aff=Math.min(100,c.s.aff+1); c.purr=Math.max(c.purr||0,1); spawnFx('h',c.g.position.clone().setY(.8),2); return; }\n"
    "  if(a==='spa1'&&it&&it.it&&items.includes(it.it)){ goTo(c,it.it.pos.x,it.it.pos.z-it.sd*0.95,'spa2',it.it); return; }\n"
    "  if(a==='spa2'&&it){ c.s.groom=Math.min(100,c.s.groom+30); c.purr=Math.max(c.purr||0,1); spawnFx('spark',c.g.position.clone().setY(.5),5,.3); }\n"
    "  setState(c,'idle',rand(2,5));\n}\nfunction bat(")

# ---- big leaps over whatever blocks the way ----
rep("hop(c,0.55,0.7); c.leap=true; c.vault=true; c.vaultCD=1.6; rec('vault',c.name);", "vaultOver(c,wp);")
rep("c.target.copy(wp); if(moveToward(c,dt,c.pathSpeed||1,0.2)){ c.path.shift();",
    "c.target.copy(wp); if(c.vault&&c.hopT>0&&c.vaultV?vaultMove(c,wp,dt):moveToward(c,dt,c.pathSpeed||1,0.2)){ c.path.shift();")
rep("function hop(c,h,dur=0.5){ c.hopT=dur; c.hopDur=dur; c.hopH=h; }",
    "function hop(c,h,dur=0.5){ c.hopT=dur; c.hopDur=dur; c.hopH=h; }\n"
    "/* stuck on the way somewhere: leap clean over the thing in the way - really high over trees, gyms and roofs */\n"
    "function vaultBlock(p,ux,uz,ahead=1.2){ let best=null; for(const it of items){ const r=itemR(it)||(it.kind==='shelter'||it.kind==='spa'?0.5:0); if(!r)continue; const ox=it.pos.x-p.x, oz=it.pos.z-p.z, t=ox*ux+oz*uz, perp=Math.abs(ox*uz-oz*ux); if(t>-r&&t<r+ahead&&perp<r+0.35&&(!best||t<best.t))best={t,r,it}; } return best; }\n"
    "function vaultOver(c,wp){ const p=c.g.position, dx=wp.x-p.x, dz=wp.z-p.z, L=Math.hypot(dx,dz)||1, ux=dx/L, uz=dz/L, best=vaultBlock(p,ux,uz,1.8);\n"
    "  const tall=!!best&&['tree','gym','shelter'].includes(best.it.kind), dist=Math.min(best?clamp(best.t+best.r+0.45,0.6,3):0.9,L+0.5), dur=tall?1.1:0.75;\n"
    "  hop(c,tall?1.7:0.7,dur); c.leap=true; c.vault=true; c.vaultCD=1.6; c.vaultD=new V3(ux,0,uz); c.vaultV=dist/dur; c.heading=Math.atan2(ux,uz); rec('vault',c.name+(best?' over '+best.it.kind:'')); }\n"
    "function vaultMove(c,wp,dt){ const p=c.g.position; p.x+=c.vaultD.x*c.vaultV*dt; p.z+=c.vaultD.z*c.vaultV*dt; c.heading=Math.atan2(c.vaultD.x,c.vaultD.z); c.speed=0; return Math.hypot(wp.x-p.x,wp.z-p.z)<0.25; }")

# ---- laser: leap clean over a tall thing between the cat and the dot (never over a pond) ----
rep("c.lPath=losBlocked(c,laser.pos)?planTo(c,laser.pos.x,laser.pos.z):null; }",
    "c.lPath=losBlocked(c,laser.pos)?planTo(c,laser.pos.x,laser.pos.z):null;\n"
    "          if(c.lPath&&c.hopT<=0&&W.time>(c.lvCD||0)){ const p=c.g.position, dx=laser.pos.x-p.x, dz=laser.pos.z-p.z, L=Math.hypot(dx,dz)||1, ux=dx/L, uz=dz/L, b=vaultBlock(p,ux,uz,1.8);\n"
    "            if(b&&['tree','gym','shelter','bed','litter','spa','nip'].includes(b.it.kind)){ const far=b.t+b.r+0.45, lx=p.x+ux*far, lz=p.z+uz*far; if(L>far-0.2&&!inPond(lx,lz,0.35)&&inB(lx,lz,0.3)){ vaultOver(c,laser.pos); c.lvCD=W.time+1.5; c.lPath=null; } } } }")
rep("      if(c.hopT<=0||c.leap)moveToward(c,dt,4.6,0.3); break; }",
    "      if(c.vault&&c.hopT>0&&c.vaultV){ vaultMove(c,laser.pos,dt); break; }\n"
    "      if(c.hopT<=0||c.leap)moveToward(c,dt,4.6,0.3); break; }")
# ---- a longer Adoption Day ----
rep("const ADAY_LEN=420,", "const ADAY_LEN=720,")

# ---- Adoption Day car queue ----
rep("function carLeave(car){ if(car)car.state='out'; }",
    "function carLeave(car){ if(car)car.state='out'; }\n"
    "/* Adoption Day: up to two more cars wait in line behind the visiting family's car */\n"
    "const carQ=[]; let qT=20; const Q_X=i=>-3.6-2.6*(i+1);\n"
    "function queueCar(){ const c=carVisit(null); c.stopX=Q_X(carQ.length); c.queued=true; carQ.push(c); rec('aday','queue '+carQ.length); }\n"
    "function queueLeave(){ if(!carQ.length)return; carQ.slice().sort((a,b)=>a.g.position.x-b.g.position.x).forEach((c,i)=>{ const p=c.g.position, x0=p.x, z0=p.z, zL=z0-1.1; /* back up, pull out, pass, merge back */\n"
    "    c.state='exit'; c.wait=0.6+i*1.8; c.speed=0; c.queued=false; c.route=[{x:x0-1.1,z:z0,rev:1},{x:x0+1.3,z:zL},{x:-1.0,z:zL},{x:2.8,z:z0},{x:40,z:z0,fast:1}]; }); carQ.length=0; rec('aday','queue leaves'); }")
rep("  if(c.state==='in'){ const d=c.stopX-p.x; c.speed=Math.min(7,Math.max(0.4,d*1.6)); p.x+=c.speed*dt;",
    "  if(c.state==='in'){ const d=c.stopX-p.x; c.speed=Math.min(7,Math.max(0.4,d*1.6)); p.x+=c.speed*dt;\n"
    "    for(const o of cars){ if(o===c||o.state==='exit')continue; const q=o.g.position; if(q.x>p.x+0.01&&Math.abs(q.z-p.z)<0.6&&p.x>q.x-2.5){ p.x=q.x-2.5; c.speed=0; } } /* keep a gap to the car in front */")
rep("  else if(c.state==='out'){ c.speed=Math.min(8,c.speed+dt*4); p.x+=c.speed*dt; if(p.x>34){ scene.remove(c.g); cars.splice(i,1); continue; } }",
    "  else if(c.state==='out'){ c.speed=Math.min(8,c.speed+dt*4); p.x+=c.speed*dt; if(p.x>34){ scene.remove(c.g); cars.splice(i,1); continue; } }\n"
    "  else if(c.state==='exit'){ if(c.wait>0){ c.wait-=dt; c.speed=0; } else { const w=c.route[0], dx=w.x-p.x, dz=w.z-p.z, d=Math.hypot(dx,dz), ry=c.g.rotation.y;\n"
    "      if(w.rev){ c.speed=Math.min(1.4,0.25+d*2); const st=Math.min(d,c.speed*dt); p.x-=Math.sin(ry)*st; p.z-=Math.cos(ry)*st; if(d<0.05){ c.route.shift(); c.speed=0; } }\n"
    "      else { c.speed=Math.min(w.fast?8:3,c.speed+dt*(w.fast?4:2.5)); let da=Math.atan2(dx,dz)-ry; da=Math.atan2(Math.sin(da),Math.cos(da)); c.g.rotation.y+=clamp(da,-dt*2.2,dt*2.2); p.x+=Math.sin(c.g.rotation.y)*c.speed*dt; p.z+=Math.cos(c.g.rotation.y)*c.speed*dt; if(d<0.6||(!w.fast&&p.x>w.x+0.3))c.route.shift(); }\n"
    "      if(!c.route.length||p.x>34){ scene.remove(c.g); cars.splice(i,1); continue; } } }")
rep("  const car=carVisit(()=>{ members.forEach((m,i)=>{ m.g.visible=true; m.route=routeIn(h,i,n); }); });\n  W.family={",
    "  const onPark=()=>{ members.forEach((m,i)=>{ m.g.visible=true; m.route=routeIn(h,i,n); }); }; let car;\n"
    "  if(carQ.length){ car=carQ.shift(); car.queued=false; car.onPark=onPark; car.stopX=-3.6; car.state='in'; carQ.forEach((q,i)=>{ q.stopX=Q_X(i); q.state='in'; }); } /* the next car in line moves up */\n"
    "  else car=carVisit(onPark);\n  W.family={")
rep("  if(!f){ const rdy=W.cats.some(readyHome), home=",
    "  if(f&&W.stat.aday&&W.stat.aday.t>0){ qT-=dt; if(qT<=0){ qT=rand(12,22); if(carQ.length<2&&W.cats.filter(readyHome).length>=carQ.length+2)queueCar(); } } else if(!W.stat.aday)qT=rand(10,16);\n"
    "  if(!f){ const rdy=W.cats.some(readyHome), home=")
rep("A.t-=dt; if(A.t<=0&&!W.family){ endAday(); return; }", "A.t-=dt; if(A.t<=0){ queueLeave(); if(!W.family){ endAday(); return; } }")
rep("if(W.dropoff||(!gift&&W.cats.length>=LV().cap))return; const h=LV().half; rec('stray'", "if(W.dropoff||carQ.length||(!gift&&W.cats.length>=LV().cap))return; const h=LV().half; rec('stray'")

open(P, 'w', encoding='utf-8').write(s)
print('v285 applied')
s = s.replace("window.__wm={", "window.__wm={useItem,ballCall,MUG_LOOK,MUG_CAM,carQ,cars,queueCar,queueLeave,vaultOver,", 1)
open(P, 'w', encoding='utf-8').write(s)
s = open(P, encoding='utf-8').read()
# the leap pose pinned the body to the ground, so a vault never left it: a vault really rises now
rep("  c.g.position.y=gal?baseY:lerp(c.g.position.y,baseY+c.jump,", "  c.g.position.y=c.vault&&c.hopT>0?baseY+c.jump:gal?baseY:lerp(c.g.position.y,baseY+c.jump,")
open(P, 'w', encoding='utf-8').write(s)
print('v285b applied')
s = open(P, encoding='utf-8').read()
# ears follow the red meter: they ease back as it fills and come forward again as it drains
rep("  if(warn||c.trap>0){ earBack=1; earOut=Math.max(earOut,0.55); } /* pinned back: angry, ready to pounce */",
    "  { const ang=c.trap>0?1:clamp((c.over-0.25)/2.5,0,1); if(ang>0){ earBack=ang; earOut=Math.max(earOut,0.55*ang); } } /* ears ease back with the red meter, flat when ready to pounce */")
rep("e.rotation.x=lerp(e.rotation.x,-EAR_BACK*earBack,Math.min(1,dt*(earBack?14:5)))", "e.rotation.x=lerp(e.rotation.x,-EAR_BACK*earBack,Math.min(1,dt*(c.trap>0?14:6)))")
open(P, 'w', encoding='utf-8').write(s)
print('v285c applied')
s = open(P, encoding='utf-8').read()
# postcards: a little more room around every shot so no ear or tail is clipped at the edge
rep("  pCam.aspect=rect[2]/rect[3]; pCam.updateProjectionMatrix();", "  pCam.aspect=rect[2]/rect[3]; pCam.fov*=CARD_ROOM; pCam.updateProjectionMatrix();")
rep("const MUG_LOOK=", "const CARD_ROOM=1.1; const MUG_LOOK=")
open(P, 'w', encoding='utf-8').write(s)
print('v285d applied')
s = open(P, encoding='utf-8').read()
# balls: cats like them more, and a tap on a ball sends nearby cats racing over to pounce on it
rep("if(r<0.16&&s.fun<88){ const b=nearest(items.filter(i=>i.kind==='ball'),c);", "if(r<0.24&&s.fun<95){ const b=nearest(items.filter(i=>i.kind==='ball'),c);")
rep("  else if(it.kind==='ball'&&!(it.tier>1)){ it.vel.set(rand(-3,3),0,rand(-3,3)); Snd.jingle(); }",
    "  else if(it.kind==='ball'){ if(it.tier>1)it.spin=7; else it.vel.set(rand(-3,3),0,rand(-3,3)); Snd.jingle(); ballCall(it); }")
rep("function bat(c,ball){",
    "function ballCall(it){ const ok=['idle','walk','sit','watch','groom','flop','pondwatch'], near=W.cats.filter(c=>c.age>0.2&&!c.carried&&c.away<=0&&!c.outside&&!c.leaving&&ok.includes(c.state)&&c.s.fun<98&&dist2(c.g.position,it.pos)<7).sort((a,b)=>dist2(a.g.position,it.pos)-dist2(b.g.position,it.pos)).slice(0,3);\n"
    "  near.forEach((c,i)=>{ c.offer=false; goTo(c,it.pos.x,it.pos.z,'play',it); c.run=true; showIcon(c,'paw',1); }); } /* the jingle sets them off */\n"
    "function bat(c,ball){")
open(P, 'w', encoding='utf-8').write(s)
print('v285e applied')
s = open(P, encoding='utf-8').read()
# Adoption Day always costs $1,000: no more free tickets every 5th home
rep("cost:()=>W.stat.adayTix>0?0:ADAY_COST,avail:()=>!W.stat.aday&&W.homes.length>=1,buy(){ if(W.stat.adayTix>0)W.stat.adayTix--; startAday(); }}",
    "cost:()=>ADAY_COST,avail:()=>!W.stat.aday&&W.homes.length>=1,buy(){ startAday(); }}")
rep("adayHome(); if(W.homes.length%5===0){ W.stat.adayTix=(W.stat.adayTix||0)+1; setTimeout(()=>toast(`${hIco(IC.aday,22)} Free Adoption Day in the shop!`,'badge',3600),2500); }", "adayHome();")
open(P, 'w', encoding='utf-8').write(s)
print('v285f applied')
