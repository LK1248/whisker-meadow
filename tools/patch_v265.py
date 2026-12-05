"""v265: the pond reacts to taps.
- Tap a koi: it darts away across the pond (tail beating fast), with a little ripple and a soft plop.
- Tap a lily pad: it bobs down and wobbles, its flower nods, a ripple spreads, and any koi under it scoots off.
Both go through the same tap handler as butterflies, birds and owls."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# sound
rep("  pop(){ if(!this.ac)return; const t=this.ac.currentTime; this.note(660,t,0.15,0.12,'sine'); },",
    "  pop(){ if(!this.ac)return; const t=this.ac.currentTime; this.note(660,t,0.15,0.12,'sine'); },\n"
    "  plop(){ if(!this.ac)return; const ac=this.ac, t=ac.currentTime, o=ac.createOscillator(), g=ac.createGain(); o.type='sine'; o.frequency.setValueAtTime(rand(820,980),t); o.frequency.exponentialRampToValueAtTime(240,t+0.13);\n"
    "    g.gain.setValueAtTime(0.0001,t); g.gain.exponentialRampToValueAtTime(0.11,t+0.01); g.gain.exponentialRampToValueAtTime(0.0001,t+0.2); o.connect(g); g.connect(this.sfx); o.start(t); o.stop(t+0.25); },")

# pads become groups we can animate; remember them
rep("const pondFish=[];", "const pondFish=[], pondPads=[], ripples=[];")
rep("  pondFish.length=0;\n", "  pondFish.length=0; pondPads.length=0; ripples.length=0;\n")
rep("    for(let i=0;i<Math.round(r*2.6);i++){ const a=rand(0,6.28), d=rand(0.15,0.72)*r, lx=Math.cos(a)*d, lz=Math.sin(a)*d, sz=rand(0.17,0.27);\n"
    "      pg.add(mesh(new THREE.CircleGeometry(sz,16,0.35,5.6),i%2?0x6db657:0x5fa84c,{r:[-Math.PI/2,0,rand(0,6.28)],p:[lx,0.042,lz],cast:false}));\n"
    "      if(i%3===0){ const fl=new THREE.Group(); fl.position.set(lx+rand(-.05,.05),0.05,lz+rand(-.05,.05)); pg.add(fl);",
    "    for(let i=0;i<Math.round(r*2.6);i++){ const a=rand(0,6.28), d=rand(0.15,0.72)*r, lx=Math.cos(a)*d, lz=Math.sin(a)*d, sz=rand(0.17,0.27);\n"
    "      const lg=new THREE.Group(); lg.position.set(lx,0,lz); pg.add(lg); pondPads.push({g:lg,pg,x:lx,z:lz,sz,bob:0,ph:0,fl:null});\n"
    "      lg.add(mesh(new THREE.CircleGeometry(sz,16,0.35,5.6),i%2?0x6db657:0x5fa84c,{r:[-Math.PI/2,0,rand(0,6.28)],p:[0,0.042,0],cast:false}));\n"
    "      if(i%3===0){ const fl=new THREE.Group(); fl.position.set(rand(-.05,.05),0.05,rand(-.05,.05)); lg.add(fl); pondPads[pondPads.length-1].fl=fl;")

# animation: pads bob, ripples spread
rep("function updateFish(dt){ for(const f of pondFish){ const p=f.g.position;",
    "function ripple(pg,x,z,sz=1){ if(!G.ring)G.ring=new THREE.RingGeometry(0.85,1,32); const m=new THREE.Mesh(G.ring,new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0.65,depthWrite:false}));\n"
    "  m.rotation.x=-Math.PI/2; m.position.set(x,0.046,z); m.scale.setScalar(0.04); m.raycast=()=>{}; pg.add(m); ripples.push({m,pg,t:0,sz}); }\n"
    "function updatePond(dt){ for(let i=ripples.length-1;i>=0;i--){ const R=ripples[i]; R.t+=dt; const k=R.t/1.1; R.m.scale.setScalar((0.04+k*0.5)*R.sz); R.m.material.opacity=0.65*(1-k); if(k>=1){ R.pg.remove(R.m); R.m.material.dispose(); ripples.splice(i,1); } }\n"
    "  for(const L of pondPads){ if(L.bob<=0)continue; L.bob=Math.max(0,L.bob-dt); L.ph+=dt*9; const k=L.bob/1.6, w=Math.sin(L.ph)*k;\n"
    "    L.g.position.y=-0.01*k*Math.abs(Math.sin(L.ph*0.45)); L.g.rotation.x=w*0.09; L.g.rotation.z=Math.cos(L.ph*0.8)*k*0.07; L.g.position.x=L.x+Math.sin(L.ph*0.5)*0.03*k; L.g.position.z=L.z+Math.cos(L.ph*0.5)*0.03*k;\n"
    "    if(L.fl)L.fl.rotation.z=w*0.35; if(L.bob===0){ L.g.position.set(L.x,0,L.z); L.g.rotation.set(0,0,0); if(L.fl)L.fl.rotation.z=0; } } }\n"
    "// a startled koi darts to the far side of its pond\n"
    "function scareFish(f){ const p=f.g.position, a=Math.atan2(p.z,p.x)+Math.PI+rand(-0.7,0.7), d=rand(0.55,0.75)*f.r; f.tgt={x:Math.cos(a)*d,z:Math.sin(a)*d}; f.flee=1.6; f.tease=0; }\n"
    "function updateFish(dt){ updatePond(dt); for(const f of pondFish){ const p=f.g.position;")
# the fish should keep fleeing until it gets there (a reached target would pick a calm new one)
rep("    if(!f.tgt||Math.hypot(f.tgt.x-p.x,f.tgt.z-p.z)<0.08){ const a=rand(0,6.28), d=rand(0.1,0.7)*f.r; f.tgt={x:Math.cos(a)*d,z:Math.sin(a)*d}; f.tease=0; }",
    "    if(!f.tgt||Math.hypot(f.tgt.x-p.x,f.tgt.z-p.z)<0.08){ const a=rand(0,6.28), d=rand(0.1,0.7)*f.r; f.tgt={x:Math.cos(a)*d,z:Math.sin(a)*d}; f.tease=0; f.flee=Math.min(f.flee,0.3); }")

# taps
rep("  for(const o of owls){ if(!o.g.visible||o.gone||o.fly||o.k<0.9)continue;",
    "  { let best=null, bd=40; for(const f of pondFish){ const sc=toScreen(f.g.getWorldPosition(new V3())); if(!sc.ok)continue; const d=Math.hypot(sc.x-e.clientX,sc.y-e.clientY); if(d<bd){ bd=d; best=f; } }\n"
    "    if(best){ const p=best.g.position; ripple(best.g.parent,p.x,p.z,0.6); scareFish(best); Snd.plop(); return true; } }\n"
    "  { let best=null, bd=46; for(const L of pondPads){ const sc=toScreen(L.g.getWorldPosition(new V3())); if(!sc.ok)continue; const d=Math.hypot(sc.x-e.clientX,sc.y-e.clientY); if(d<bd){ bd=d; best=L; } }\n"
    "    if(best){ best.bob=1.6; best.ph=0; ripple(best.pg,best.x,best.z,best.sz*3.2); Snd.plop(); for(const f of pondFish)if(f.g.parent===best.pg&&Math.hypot(f.g.position.x-best.x,f.g.position.z-best.z)<best.sz+0.35)scareFish(f); return true; } }\n"
    "  for(const o of owls){ if(!o.g.visible||o.gone||o.fly||o.k<0.9)continue;")
open(P, 'w', encoding='utf-8').write(s)
print('v265 applied')
s = s.replace("window.__wm={", "window.__wm={showIcon,pondPads,tapWildlife,toScreen,", 1)
open(P, 'w', encoding='utf-8').write(s)
