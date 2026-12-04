"""v245: the camera zooms and pans toward a tapped or petted cat together.
- Tapping a cat (or the cats button) right after moving the camera used to zoom without panning for up to 3 s (the
  'player is steering the camera' guard blocked the pan but not the zoom). Choosing a cat now ends that guard.
- Petting: starting a stroke also ends the guard, and the gentle zoom toward the petting spot starts after 1 s of
  petting (was 3 s) and closes in a little faster."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function focusClose(c){ if(!cam.close)", "function focusClose(c){ cam.userT=-99; /* a cat was chosen: pan to it now, together with the zoom */ if(!cam.close)")
rep("const c=cs[camCycle]; cam.focus=c; cam.focusT=1.6;", "const c=cs[camCycle]; cam.userT=-99; cam.focus=c; cam.focusT=1.6;")
rep("function beginStroke(c,now){", "function beginStroke(c,now){ cam.userT=-99; /* petting takes over from camera steering */")
rep("if(PZ.t<3||!(P.mode==='stroke'", "if(PZ.t<1||!(P.mode==='stroke'")
rep("cam.want*(1-0.08*dt)", "cam.want*(1-0.12*dt)")
open(P, 'w', encoding='utf-8').write(s)
print('v245 applied')
s = open(P, encoding='utf-8').read()
s = s.replace("window.__wm={LV,", "window.__wm={updateCamera,camUser,LV,", 1)
open(P, 'w', encoding='utf-8').write(s)
