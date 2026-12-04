"""v253: while petting or brushing, the camera keeps easing in (to 4.4) and keeps gliding to centre the cat -- not just
until the zoom is done, and toward the cat itself rather than the finger."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("  const goal=4.4; if(cam.want<=goal)return; const nw=Math.max(goal,cam.want*(1-0.12*dt)), k=1-nw/cam.want;\n"
    "  setRay({clientX:P.hx,clientY:P.hy}); const gp=ray.ray.intersectPlane(PZ_PLANE,PZ_V); if(gp){ cam.target.x+=(gp.x-cam.target.x)*k; cam.target.z+=(gp.z-cam.target.z)*k; clampTarget(); }\n"
    "  cam.want=nw; cam.dist=Math.min(cam.dist,cam.want+0.05); }",
    "  const goal=4.4; if(cam.want>goal){ cam.want=Math.max(goal,cam.want*(1-0.12*dt)); cam.dist=Math.min(cam.dist,cam.want+0.05); } /* slowly in... */\n"
    "  const fp=c.g.position, kp=Math.min(1,dt*0.9); cam.target.x+=(fp.x-cam.target.x)*kp; cam.target.z+=(fp.z-cam.target.z)*kp; clampTarget(); } /* ...and gently centred on the cat the whole time */")
open(P, 'w', encoding='utf-8').write(s)
print('v253 applied')
