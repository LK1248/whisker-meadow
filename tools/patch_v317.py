"""v317: right-drag camera rotation is limited to about 45 degrees either side of the usual view (the camera can't swing
round behind the meadow any more); the bonding lesson's turn stays inside the same range."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("else if(P.mode==='rotate'){ cam.theta-=dx*0.008;", "else if(P.mode==='rotate'){ cam.theta=thClamp(cam.theta-dx*0.008);")
rep("function angDiff(a,b){", "const CAM_TH0=0.55, CAM_THR=0.8; function thClamp(t){ return CAM_TH0+clamp(angDiff(CAM_TH0,t),-CAM_THR,CAM_THR); } /* rotation stays near the usual view */\nfunction angDiff(a,b){")
rep("want=Math.abs(angDiff(pl.th0,t1))<Math.abs(angDiff(pl.th0,t2))?t1:t2;", "want=thClamp(Math.abs(angDiff(pl.th0,t1))<Math.abs(angDiff(pl.th0,t2))?t1:t2);")
s = s.replace("window.__wm={", "window.__wm={thClamp,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v317 applied')
