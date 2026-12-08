"""v328: collision review.
(1) head licks: the cats no longer stand so close that their heads sink into each other - the licked cat dips and turns
its head and the licker reaches over it;
(2) a cat coming back from the fair is set down in a free spot near the gate, not on top of another cat;
(3) hopping / jumping cats stay solid to other cats unless they're really above them (they used to pass through);
(4) a cat asleep in a bed, in the litter box or on a perch is something the others walk around, not through;
(5) two cats pressed against the fence no longer squeeze into each other."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# (1) lick spacing + poses (tunable)
rep("(c.boopKind==='lick'?1.32:1.56)*(c.g.scale.x+o.g.scale.x)/2;",
    "(c.boopKind==='lick'?LK.d:1.6)*(c.g.scale.x+o.g.scale.x)/2;")
rep("if(c.licker){ hx=(c.lickPart==='body'?0.5:c.boopP&&c.boopP.age<1?0.35:0.15)+Math.sin(t*9)*0.18; hz=Math.sin(t*4.5)*0.2; eye=0.5; } else { eye=c.boopKind==='lick'?0.15:0.45; hx=c.boopKind==='lick'?0.25:-0.05; hz=c.boopKind==='lick'?-0.25:0; } }",
    "if(c.licker){ hx=(c.lickPart==='body'?0.5:c.boopP&&c.boopP.age<1?0.35:LK.lx)+Math.sin(t*9)*0.18; hz=Math.sin(t*4.5)*0.2; eye=0.5; } else { eye=c.boopKind==='lick'?0.15:0.45; hx=c.boopKind==='lick'?LK.hx:-0.05; hy=c.boopKind==='lick'?LK.hy:0; hz=c.boopKind==='lick'?LK.hz:0; } }")
rep("function catCircles(c){", "const LK={d:1.6,lx:0.3,hx:0.25,hy:0,hz:-0.25}; /* head lick: spacing, licker's nod, licked cat's head (dip, turn, tilt) */\nfunction catCircles(c){")
# (3) hops stay solid; skip a pair only while one is really above the other
rep("&&!(c.state==='sleep'&&c.useItem)&&(c.jump<0.15||c.leap||c.state==='romp'); }",
    "&&!(c.state==='sleep'&&c.useItem); }")
rep("const a=cs[i],b=cs[j]; if(air(a)||air(b)||dist2(a.g.position,b.g.position)>1.6||(a.state==='boop'&&a.boopP===b))continue;",
    "const a=cs[i],b=cs[j]; if(above(a,b)||above(b,a)||dist2(a.g.position,b.g.position)>1.6||(a.state==='boop'&&a.boopP===b))continue;")
rep("function solid(c){", "function above(x,y){ return x.g.position.y>0.7*y.g.scale.y; } /* clear over the other cat's back */\nfunction solid(c){")
# (2) fair return: a free spot near the gate
rep("const h=LV().half; c.g.position.set(rand(-1,1),0,-h+1.5); c.g.visible=true; setState(c,'idle',3);",
    "const h=LV().half, sp=freeSpot(rand(-1,1),-h+1.5,c); c.g.position.set(sp.x,0,sp.z); c.g.visible=true; setState(c,'idle',3);")
rep("function returnFromShow(c){",
    "function freeSpot(x,z,me){ const others=active().filter(o=>o!==me&&!o.carried&&!o.outside&&o.g.visible); let best=null, bd=-1;\n"
    "  for(let k=0;k<24;k++){ const r=k?0.45+0.22*k:0, a=k*2.4, px=clampX(x+Math.cos(a)*r,0.6), pz=clampZ(z+Math.sin(a)*r*0.7,0.6); let m=9; for(const o of others)m=Math.min(m,dist2(o.g.position,{x:px,z:pz})); if(m>1.2)return {x:px,z:pz}; if(m>bd){ bd=m; best={x:px,z:pz}; } }\n"
    "  return best||{x,z}; } /* the nearest spot with room for a cat */\n"
    "function returnFromShow(c){")
# (4) cats settled in a bed / litter box / perch are fixed obstacles for other cats (they used to be walked through)
rep("  const cs=active().filter(solid);\n  const pinned=",
    "  const cs=active().filter(solid), fixed=c=>['litter','perch'].includes(c.state)||(c.state==='sleep'&&c.useItem), cp=cs.concat(active().filter(c=>!solid(c)&&c.away<=0&&!c.carried&&!c.outside&&!c.leaving&&fixed(c)));\n  const pinned=")
rep("for(let i=0;i<cs.length;i++)for(let j=i+1;j<cs.length;j++){ const a=cs[i],b=cs[j];",
    "for(let i=0;i<cp.length;i++)for(let j=i+1;j<cp.length;j++){ const a=cp[i],b=cp[j];")
rep("if(d<m){ const wa=a.pinP?0:1, wb=b.pinP?0:1;",
    "if(d<m){ const wa=a.pinP||fixed(a)?0:1, wb=b.pinP||fixed(b)?0:1;")
rep("c.lickCD=W.time+rand(60,100); goNear(c,o,1.1,{o,part:'head'});",
    "c.lickCD=W.time+rand(60,100); goNear(c,o,LK.d*(c.g.scale.x+o.g.scale.x)/2,{o,part:'head'});")  # walk up to licking distance
# (5) against the fence: what the fence pushes back goes to the other cat, so two cats can't squeeze into each other there
rep("a.g.position.x-=nx*pa; a.g.position.z-=nz*pa; b.g.position.x+=nx*pb; b.g.position.z+=nz*pb; } } }",
    "a.g.position.x-=nx*pa; a.g.position.z-=nz*pa; b.g.position.x+=nx*pb; b.g.position.z+=nz*pb;\n"
    "          for(const [c,o] of [[a,b],[b,a]]){ if(fixed(c))continue; const p=c.g.position, x0=p.x, z0=p.z; fence(c); const ex=p.x-x0, ez=p.z-z0; if((ex||ez)&&!o.pinP&&!fixed(o)){ o.g.position.x+=ex; o.g.position.z+=ez; } } } } }")
rep("  for(const c of cs){ const p=c.g.position; p.x=clampX(p.x,0.35); p.z=clampZ(p.z,0.35);\n    const sc=c.g.scale.x, dx=Math.sin(c.heading), dz=Math.cos(c.heading); /* nose and rump clear of the fence too */\n    for(const L of [0.72*sc,-0.55*sc]){ const x=p.x+dx*L, z=p.z+dz*L; p.x+=clampX(x,0.18)-x; p.z+=clampZ(z,0.18)-z; } }",
    "  for(const c of cs)fence(c);")
rep("function collide(){",
    "function fence(c){ const p=c.g.position; p.x=clampX(p.x,0.35); p.z=clampZ(p.z,0.35);\n"
    "  const sc=c.g.scale.x, dx=Math.sin(c.heading), dz=Math.cos(c.heading); /* nose and rump clear of the fence too */\n"
    "  for(const L of [0.72*sc,-0.55*sc]){ const x=p.x+dx*L, z=p.z+dz*L; p.x+=clampX(x,0.18)-x; p.z+=clampZ(z,0.18)-z; } }\n"
    "function collide(){")
rep("  for(let iter=0;iter<2;iter++){\n    const air=", "  for(let iter=0;iter<3;iter++){\n    const air=")
# (6) a booping / licking pair that starts too close backs off quickly instead of at a crawl
rep("p.x+=ux*0.8*dt; p.z+=uz*0.8*dt; c.speed=0.2;", "const bk=clamp((want-d)*5,0.8,2.4); p.x+=ux*bk*dt; p.z+=uz*bk*dt; c.speed=0.2;")
rep("__wm={thClamp,", "__wm={thClamp,LK,freeSpot,")
open(P, 'w', encoding='utf-8').write(s)
print('v328 applied')
