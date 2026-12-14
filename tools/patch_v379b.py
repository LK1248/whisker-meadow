"""v379b: the camera drifts after the laser dot when it nears the screen edge (zoom stays free; a pan pauses it for 2 s)"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep("if(p&&P.moved&&!cam.ad){ cam.userT=W.time; cam.target.x+=P.grab.x-p.x;","if(p&&P.moved&&!cam.ad){ cam.userT=W.time; cam.panT=W.time; cam.target.x+=P.grab.x-p.x;")
rep("function updateCamera(dt){ snapFlyTick(dt); lessonCamTick(dt); lessonFrame(dt); petZoom(dt);",
"function updateCamera(dt){ snapFlyTick(dt); lessonCamTick(dt); lessonFrame(dt); petZoom(dt); laserCam(dt);")
rep("function updateLaser(t){",
"""function laserCam(dt){ /* the camera drifts after the laser dot once it nears the edge of the screen: big meadows stay close-up while the cats chase */
  let e=0; if(W.tool==='laser'&&laser.active&&W.started&&!W.paused&&!cam.meet&&!SF.on&&!lessonOn()&&!cam.ad&&!cam.tapG&&W.time-(cam.panT??-99)>2){ const s=toScreen(laser.pos);
    if(!s.ok)e=1; else { const nx=Math.abs(s.x/innerWidth-0.5)*2, ny=Math.abs(s.y/innerHeight-0.5)*2; e=Math.min(1,Math.hypot(Math.max(0,nx-0.3),Math.max(0,ny-0.25))*2.2); } }
  laser.camK=lerp(laser.camK||0,e,Math.min(1,dt*2.5)); /* eases in and out */
  if(laser.camK>0.01){ const k=Math.min(1,dt*2.2*laser.camK); cam.target.x=lerp(cam.target.x,laser.pos.x,k); cam.target.z=lerp(cam.target.z,laser.pos.z,k); clampTarget(); } }
function updateLaser(t){""")
open(p,'w',encoding='utf-8').write(s); print('patched v379b')
