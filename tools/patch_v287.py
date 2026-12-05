"""v287: water-loving cats, and livelier leaps.
- Bengals and Turkish Angoras love water. Watching the fish at a pond, one may leap right in; chasing the laser,
  one may leap into a pond that's in the way. In it goes with a splash, paddles about for a moment, swims to the
  nearest shore, climbs out and shakes itself off (then has a good wash). Other breeds still never go in.
- Leaps keep the cat's running speed: a cat chasing the laser sails over a cat tree at nearly full speed instead of
  floating over slowly, and the hang time follows a real jump arc for its height. Even a cat starting from a
  standstill jumps off briskly. The leap animation itself is unchanged."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- leaps keep momentum, real arc timing ----
rep("  const tall=!!best&&['tree','gym','shelter'].includes(best.it.kind), dist=Math.min(best?clamp(best.t+best.r+0.45,0.6,3):0.9,L+0.5), dur=tall?1.1:0.75;\n",
    "  const tall=!!best&&['tree','gym','shelter'].includes(best.it.kind), H=tall?1.7:0.7, dur=2*Math.sqrt(2*H/9.8)*0.85, v0=Math.max((c.speed||0)*0.9,2.4); /* keep most of the run-up speed */\n"
    "  const need=best?clamp(best.t+best.r+0.45,0.6,3):0.9, dist=clamp(Math.max(need,Math.min(v0*dur,L+1.0)),0.6,4.2);\n")
rep("  hop(c,tall?1.7:0.7,dur); c.leap=true; c.vault=true;", "  hop(c,H,dur); c.leap=true; c.vault=true;")
rep("c.heading=Math.atan2(c.vaultD.x,c.vaultD.z); c.speed=0; return Math.hypot(wp.x-p.x,wp.z-p.z)<0.25; }",
    "c.heading=Math.atan2(c.vaultD.x,c.vaultD.z); c.speed=c.vaultV; return Math.hypot(wp.x-p.x,wp.z-p.z)<0.25; }\n"
    "/* ---------- water-loving breeds: splash in, paddle, climb out, shake ---------- */\n"
    "const WATER=c=>!!c.coat&&['bengal','angora'].includes(c.coat.base)&&c.age>=0.5;\n"
    "function pondAhead(p,ux,uz,L){ for(const [px,pz,r] of ponds()){ const ox=px-p.x, oz=pz-p.z, t=ox*ux+oz*uz, perp=Math.abs(ox*uz-oz*ux); if(perp<r*0.7&&t>0){ const entry=t-Math.sqrt(r*r-perp*perp); if(entry>0.2&&entry<2.6&&entry<L)return new V3(p.x+ux*(entry+0.9),0,p.z+uz*(entry+0.9)); } } return null; }\n"
    "function splashLeap(c,land){ const p=c.g.position, dx=land.x-p.x, dz=land.z-p.z, d=Math.hypot(dx,dz)||1, H=0.85, dur=2*Math.sqrt(2*H/9.8)*0.85;\n"
    "  hop(c,H,dur); c.leap=true; c.vault=true; c.vaultD=new V3(dx/d,0,dz/d); c.vaultV=d/dur; c.heading=Math.atan2(dx,dz); c.splashIn=true; setState(c,'leapIn',dur+1); rec('splash',c.name); }\n"
    "const drops=[];\n"
    "function splashFx(at){ for(let i=0;i<16;i++){ const m=mesh(G.sphLo,0xcfeefc,{p:[at.x,0.1,at.z],s:[0.045,0.06,0.045],cast:false}); scene.add(m); const a=rand(0,6.28), o=rand(0.6,1.6); drops.push({m,v:new V3(Math.cos(a)*o,rand(2.2,3.8),Math.sin(a)*o)}); }\n"
    "  spawnFx('spark',at.clone().setY(0.3),5,0.4); Snd.pop(); }\n"
    "function updateDrops(dt){ for(let i=drops.length-1;i>=0;i--){ const d=drops[i]; d.v.y-=9.8*dt; d.m.position.addScaledVector(d.v,dt); if(d.m.position.y<0){ scene.remove(d.m); drops.splice(i,1); } } }\n"
    "function startSplash(c){ c.splashIn=false; c.vault=false; const p=c.g.position, pd=ponds().find(([px,pz,r])=>Math.hypot(p.x-px,p.z-pz)<r);\n"
    "  if(!pd){ setState(c,'idle',1); c.shake=SH_D; return; } splashFx(p); const [px,pz,r]=pd, dx=p.x-px, dz=p.z-pz, d=Math.hypot(dx,dz)||1;\n"
    "  c.swimOut=new V3(px+dx/d*(r+0.45),0,pz+dz/d*(r+0.45)); c.swimT=rand(1.2,2.2); setState(c,'swim',99); W.stat.splashes=(W.stat.splashes||0)+1; }")
rep("function updateTreats(dt){", "function updateTreats(dt){ updateDrops(dt);")
# states: in the air toward the water, then swimming
rep("    case 'perch': s.fun=",
    "    case 'leapIn': if(c.hopT>0&&c.vaultV)vaultMove(c,c.g.position,dt); else startSplash(c); break;\n"
    "    case 'swim': { const p=c.g.position, o=c.swimOut; c.swimT-=dt; if(!o){ setState(c,'idle',1); break; }\n"
    "      if(c.swimT>0){ c.speed=0.3; c.heading+=dt*0.5; p.x+=Math.sin(c.heading)*0.18*dt; p.z+=Math.cos(c.heading)*0.18*dt; } /* a little paddle */\n"
    "      else { const dx=o.x-p.x, dz=o.z-p.z, d=Math.hypot(dx,dz); c.heading=angLerp(c.heading,Math.atan2(dx,dz),dt*4); c.speed=0.7; p.x+=Math.sin(c.heading)*0.75*dt; p.z+=Math.cos(c.heading)*0.75*dt;\n"
    "        if(d<0.15||(!inPond(p.x,p.z,0.12)&&c.swimT<-0.4)||c.swimT<-12){ c.swimOut=null; c.speed=0; setState(c,'idle',2.2); c.shake=SH_D; c.dryT=DRY_T; s.fun=Math.min(100,s.fun+12); s.groom=Math.max(0,s.groom-4); spawnFx('spark',p.clone().setY(0.5),4,0.3); } } /* out, and shake it off */\n"
    "      break; }\n"
    "    case 'perch': s.fun=")
rep("  else if(st==='perch'){ coreY=0.3;", "  else if(st==='swim'){ baseY=-0.3; hx=-0.3; tailUp=0.35; swish=0.1; }\n  else if(st==='perch'){ coreY=0.3;")
# ponds don't push a swimmer (or a cat diving in) back to the shore
rep("      for(const [px,pz,r,kd] of ponds().concat(W.decoObst||[])){ if(kd==='low'&&air(c))continue;",
    "      for(const [px,pz,r,kd] of (c.state==='swim'||c.state==='leapIn'?(W.decoObst||[]):ponds().concat(W.decoObst||[]))){ if(kd==='low'&&air(c))continue;")
# triggers: watching fish at the edge, or the laser across the water
rep("if(a==='pond'&&it){ c.pondAt=it;",
    "if(a==='pond'&&it&&WATER(c)&&Math.random()<0.3){ const p=c.g.position, dx=it.px-p.x, dz=it.pz-p.z, d=Math.hypot(dx,dz)||1; splashLeap(c,new V3(p.x+dx/d*1.3,0,p.z+dz/d*1.3)); return; }\n"
    "  if(a==='pond'&&it){ c.pondAt=it;")
rep("vaultOver(c,laser.pos); c.lvCD=W.time+1.5; c.lPath=null; } }",
    "vaultOver(c,laser.pos); c.lvCD=W.time+1.5; c.lPath=null; } }\n"
    "            else if(WATER(c)){ const sp=pondAhead(p,ux,uz,L); if(sp){ splashLeap(c,sp); c.lvCD=W.time+4; c.lPath=null; } } /* straight in after it */")
open(P, 'w', encoding='utf-8').write(s)
print('v287 applied')
s = s.replace("window.__wm={", "window.__wm={splashLeap,pondAhead,ponds,", 1)
open(P, 'w', encoding='utf-8').write(s)
