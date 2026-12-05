"""v268: livelier laser chases
- Cats notice the dot from about 5.5 m (was 3 m), join faster, chase for 12-20 s (was 7-11) and rest only 0.6-1.5 s
  before going again. A cat whose Fun is full still chases in short bursts (5-8 s, rest 3-6 s).
- The dot stays 'live' for 6 s after the pointer stops (was 4 s), so a short pause doesn't end the game.
- Smarter routes: when a tree, a pond, a shelter post or scenery is between the cat and the dot, the cat plans a route
  around it (re-checked twice a second) instead of running into it and sliding along.
- Chasing cats leap more: low things (bowls, beds, litter boxes, toys, other cats) are cleared from further away."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function laserGo(c){ setState(c,'laser',c.s.fun>=95?rand(3,5):rand(7,11)); }",
    "function laserGo(c){ setState(c,'laser',c.s.fun>=95?rand(5,8):rand(12,20)); c.lpT=0; c.lPath=null; }")
rep("  if(laser.active&&W.time>(c.laserCD||0)&&dist2(p,laser.pos)<9){ laserGo(c); return; }",
    "  if(laser.active&&W.time>(c.laserCD||0)&&dist2(p,laser.pos)<30){ laserGo(c); return; }")
rep("&&dist2(c.g.position,laser.pos)<9&&Math.random()<dt*(c.s.fun>=95?0.6:1.8))laserGo(c);",
    "&&dist2(c.g.position,laser.pos)<30&&Math.random()<dt*(c.s.fun>=95?0.8:3.2))laserGo(c);")
rep("c.laserCD=W.time+(s.fun>=95?rand(4,9):rand(1.5,3.5));", "c.laserCD=W.time+(s.fun>=95?rand(3,6):rand(0.6,1.5));")
rep("laser.active=W.tool==='laser'&&W.time-laser.lastMove<4;", "laser.active=W.tool==='laser'&&W.time-laser.lastMove<6;")
# route around big obstacles
rep("c.target.copy(laser.pos); const d=dist2(c.g.position,laser.pos);",
    "{ c.lpT=(c.lpT||0)-dt; if(c.lpT<=0){ c.lpT=0.5; c.lPath=losBlocked(c,laser.pos)?planTo(c,laser.pos.x,laser.pos.z):null; }\n"
    "        const p0=c.g.position; while(c.lPath&&c.lPath.length&&Math.hypot(c.lPath[0].x-p0.x,c.lPath[0].z-p0.z)<0.45)c.lPath.shift(); if(c.lPath&&!c.lPath.length)c.lPath=null;\n"
    "        c.target.copy(c.lPath?c.lPath[0]:laser.pos); c.target.y=0; } const d=dist2(c.g.position,laser.pos);")
rep("function laserGo(c){",
    "// is a tall obstacle (tree, pond, scenery, shelter post) between the cat and a point?\n"
    "function losBlocked(c,q){ const p=c.g.position, dx=q.x-p.x, dz=q.z-p.z, L2=dx*dx+dz*dz; if(L2<0.5)return false; const pad=0.3*c.g.scale.x;\n"
    "  const big=[]; for(const it of items){ if(it.kind==='tree'){ big.push([it.pos.x,it.pos.z,itemR(it)]); } else if(it.kind==='shelter'){ for(const [x,z] of it.posts)big.push([it.pos.x+x,it.pos.z+z,0.1]); } }\n"
    "  for(const [x,z,r,k] of ponds().concat(W.decoObst||[]))if(k!=='low')big.push([x,z,r]);\n"
    "  for(const [ox,oz,r] of big){ const t=clamp(((ox-p.x)*dx+(oz-p.z)*dz)/L2,0,1); if(Math.hypot(p.x+dx*t-ox,p.z+dz*t-oz)<r+pad)return true; } return false; }\n"
    "function laserGo(c){")
# leap low things from further away while chasing
rep("if(c.hopT<=0&&c.leapCD<=0&&along-o[2]<0.45+c.speed*0.1){",
    "if(c.hopT<=0&&c.leapCD<=0&&along-o[2]<0.45+c.speed*(c.state==='laser'||c.state==='chase'?0.16:0.1)){")
open(P, 'w', encoding='utf-8').write(s)
print('v268 applied')
