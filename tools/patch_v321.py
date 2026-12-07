"""v321: after the welcome card closes, the camera follows the stray (or the mama and kittens) through the gate for a few
seconds - easing in, then easing to a stop - so they don't walk out of frame."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("$('#mOk').onclick=()=>{ if(meetCur)(meetCur.kits||[meetCur.c]).forEach(strayIn);",
    "$('#mOk').onclick=()=>{ if(meetCur){ const ks=(meetCur.kits||[meetCur.c]); if(ks.some(k=>k.gateWait))cam.sf={cats:ks.slice(),t:0,dur:4.5}; ks.forEach(strayIn); }")
rep("  if(cam.meet){ const fp=cam.meet.g.position; const fx=cam.target.x-camera.position.x,",
    "  if(cam.sf){ const k=cam.sf, cs=k.cats.filter(c=>W.cats.includes(c)&&!c.carried); k.t+=dt; /* walk in with the new stray */\n"
    "    if(!cs.length||camUser()||cam.meet||lessonOn()||k.t>k.dur)cam.sf=null;\n"
    "    else { let x=0,z=0; for(const c of cs){ x+=c.g.position.x; z+=c.g.position.z; } x/=cs.length; z/=cs.length;\n"
    "      const ein=Math.min(1,k.t/1.2), eout=Math.min(1,(k.dur-k.t)/1.8), w=ein*ein*eout*eout*(3-2*eout); /* slow start, gradual stop */\n"
    "      cam.target.x=lerp(cam.target.x,x,Math.min(1,dt*3.2*w)); cam.target.z=lerp(cam.target.z,z,Math.min(1,dt*3.2*w)); clampTarget(); } }\n"
    "  if(cam.meet){ const fp=cam.meet.g.position; const fx=cam.target.x-camera.position.x,")
open(P, 'w', encoding='utf-8').write(s)
print('v321 applied')
