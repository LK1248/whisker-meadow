"""v307: the camera eases into a cat instead of jumping: when it starts framing a cat it pans (and zooms) very slowly at
first and builds up to its normal speed over about a second and a half, so the hand stays on the cat."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("  if(cam.focusT>0&&cam.focus&&!cam.meet&&!camUser()){ cam.focusT-=dt; const fp=cam.focus.g.position; cam.target.x=lerp(cam.target.x,fp.x,Math.min(1,dt*4)); cam.target.z=lerp(cam.target.z,fp.z,Math.min(1,dt*4)); }",
    "  { const f=cam.focusT>0&&cam.focus&&!cam.meet&&!camUser()?cam.focus:null; if(f!==cam.rampFor){ cam.rampFor=f; cam.ramp=0; } if(f)cam.ramp=Math.min(1,(cam.ramp||0)+dt/1.5); } /* a new cat to frame: start slow */\n"
    "  const rk=cam.rampFor?Math.max(0.04,cam.ramp*cam.ramp):1; /* ease in: crawl at first, normal speed after ~1.5 s */\n"
    "  if(cam.focusT>0&&cam.focus&&!cam.meet&&!camUser()){ cam.focusT-=dt; const fp=cam.focus.g.position; cam.target.x=lerp(cam.target.x,fp.x,Math.min(1,dt*4*rk)); cam.target.z=lerp(cam.target.z,fp.z,Math.min(1,dt*4*rk)); }")
rep("  cam.dist=lerp(cam.dist,cam.want,Math.min(1,dt*4));\n  const t=cam.target;",
    "  cam.dist=lerp(cam.dist,cam.want,Math.min(1,dt*4*rk));\n  const t=cam.target;")
rep("const fp=c.g.position, kp=Math.min(1,dt*0.9);", "const ez=Math.min(1,(PZ.t-1)/1.5), fp=c.g.position, kp=Math.min(1,dt*0.9*Math.max(0.04,ez*ez)); /* eases in too */")
rep("if(cam.want>goal){ cam.want=Math.max(goal,cam.want*(1-0.12*dt));", "if(cam.want>goal){ cam.want=Math.max(goal,cam.want*(1-0.12*dt*Math.min(1,(PZ.t-1)/1.5)));")
open(P, 'w', encoding='utf-8').write(s)
print('v307 applied')
