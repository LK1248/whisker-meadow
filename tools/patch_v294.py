"""v294: the petting lesson hand glides over the nape instead of dipping into it."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# the palm rides over the dip between head and back: a rolling-ball envelope of the fur instead of the raw surface
rep("function demoH(k,x,z){", "function demoHs(k,x,z){ let a=0, n=0; for(let i=-6;i<=6;i++){ const wt=7-Math.abs(i); a+=demoHd(k,x,z+i*0.022)*wt; n+=wt; } return a/n; } /* and softened, so it tips gradually */\nfunction demoHd(k,x,z){ const R=0.2; let m=-1; for(let i=-8;i<=8;i++){ const o=R*i/8, v=demoH(k,x,z+o)+Math.sqrt(R*R-o*o)-R; if(v>m)m=v; } return m; }\nfunction demoH(k,x,z){")
rep("y=demoH(k,x,z), e=0.012,", "y=demoHs(k,x,z), e=0.03,", 2)
rep("demoH(k,x,z-e)-demoH(k,x,z+e)", "demoHs(k,x,z-e)-demoHs(k,x,z+e)", 2)
rep("demoH(k,x-e,z)-demoH(k,x+e,z)", "demoHs(k,x-e,z)-demoHs(k,x+e,z)", 2)
s = s.replace("window.__wm={", "window.__wm={DM,demoShow,demoH,demoSurf,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v294 applied')
