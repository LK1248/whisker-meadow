"""v316: (1) adoption belly-up: a cat that likes the family rolls over looking at them (playful), not off to the side.
(2) helpers walk around cats instead of shoving them like boxes; on contact the helper gives way; if it's still stuck
against a resting cat after ~0.6 s, the cat wakes and hops clear."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- (1) head turned to the family (angles solved for the family's side of the pose) ----
rep("tailUp=0; swish=0.35; swSpd=4; eye=0.45; hz=-0.6; hx=-0.2; }",
    "tailUp=0; swish=0.35; swSpd=4; eye=0.75; hx=1.1; hy=-0.5; hz=-1.1+Math.sin(t*2.4)*0.08; } /* looking at the family */")
rep("tailUp=0.1; swish=0.35; swSpd=4; eye=0.45; hz=-0.5; hx=-0.2; }",
    "tailUp=0.1; swish=0.35; swSpd=4; eye=0.75; hx=0.9; hy=0; hz=-0.8+Math.sin(t*2.4)*0.08; } /* looking at the family */")

# ---- (2a) helpers steer around cats in their way ----
rep("    else { hp.heading=angLerp(hp.heading,Math.atan2(wx,wz),dt*6); hp.speed=lerp(hp.speed,Math.min(hp.vol?0.6:1.1,d*2.5),Math.min(1,dt*4));",
    "    else { const h0=Math.atan2(wx,wz), fx=Math.sin(h0), fz=Math.cos(h0), tc=hp.task&&hp.task.cat; let off=0, wmax=0; /* sidestep cats ahead */\n"
    "      for(const c of active()){ if(c===tc||c.carried||c.outside)continue; const rx=c.g.position.x-p.x, rz=c.g.position.z-p.z, al=rx*fx+rz*fz; if(al<=0.05||al>Math.min(1.3,d+0.2))continue;\n"
    "        const lat=rx*fz-rz*fx, R=0.75; if(Math.abs(lat)>=R)continue; const w=(1-al/1.3)*(R-Math.abs(lat))/R+0.15; off+=(lat>=0?-1:1)*w*1.5; wmax=Math.max(wmax,w); }\n"
    "      hp.heading=angLerp(hp.heading,h0+clamp(off,-1.3,1.3),dt*6); hp.speed=lerp(hp.speed,Math.min(hp.vol?0.6:1.1,d*2.5)*(1-0.45*Math.min(1,wmax)),Math.min(1,dt*4));")

# ---- (2b) contact: the helper gives way; a cat stuck in a helper's path wakes and hops clear ----
rep("      for(const hp of helpers){ if(c.vault)break; const hpp=hp.g.position; for(const cc of catCircles(c)){ const dx=cc[0]-hpp.x,dz=cc[1]-hpp.z,d=Math.hypot(dx,dz)||0.001,m=cc[2]+0.3; if(d<m){ c.g.position.x+=dx/d*(m-d); c.g.position.z+=dz/d*(m-d); } } }",
    "      for(const hp of helpers){ if(c.vault)break; const hpp=hp.g.position; let hit=false; for(const cc of catCircles(c)){ const dx=cc[0]-hpp.x,dz=cc[1]-hpp.z,d=Math.hypot(dx,dz)||0.001,m=cc[2]+0.3; if(d<m){ hit=true; const k=m-d; hpp.x-=dx/d*k*0.9; hpp.z-=dz/d*k*0.9; c.g.position.x+=dx/d*k*0.1; c.g.position.z+=dz/d*k*0.1; } } /* the person steps back; the cat barely moves */\n"
    "        if(iter===0){ const mine=hp.task&&hp.task.cat===c; if(hit&&hp.state==='walk'&&!mine){ c.bumpT=(c.bumpT||0)+(c.lastDt||0.016); if(c.bumpT>0.6)catDodge(c,hp); } else if(!hit&&c.bumpT)c.bumpT=Math.max(0,c.bumpT-(c.lastDt||0.016)); } }")
rep("function hop(c,h,dur=0.5){ c.hopT=dur; c.hopDur=dur; c.hopH=h; }",
    "function hop(c,h,dur=0.5){ c.hopT=dur; c.hopDur=dur; c.hopH=h; }\n"
    "function catDodge(c,hp){ c.bumpT=0; if(c.carried||c.hopT>0||['litter','eat','treat','perch','boop','greet','path','bye','pet','hiding','swim','leapIn','romp','gateWait','home'].includes(c.state))return;\n"
    "  const p=c.g.position, hpp=hp.g.position; let ax=p.x-hpp.x, az=p.z-hpp.z; const L=Math.hypot(ax,az)||1; ax/=L; az/=L; const sx=-Math.cos(hp.heading), sz=Math.sin(hp.heading), sd=(ax*sx+az*sz)>=0?1:-1; /* out of the person's way, to the side it's already on */\n"
    "  if(c.state==='sleep')showIcon(c,'huff',1); setState(c,'idle',0.4); hop(c,0.28,0.42); goTo(c,clampX(p.x+(ax*0.5+sx*sd)*1.1,0.5),clampZ(p.z+(az*0.5+sz*sd)*1.1,0.5),null); }")
open(P, 'w', encoding='utf-8').write(s)
print('v316 applied')
