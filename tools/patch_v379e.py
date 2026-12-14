"""v379e: the found runaway turns to you before its first hop, then each hop rears up at you: chest up, head tilted up to the player"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep("c.reunion={n:0,t:0,hopT:0.35,meowT:0.15,tut:!W.stat.reuTut}; setState(c,'reunion'); c.speed=0; }",
    "c.reunion={n:0,t:0,hopT:0.35,meowT:0.15,tut:!W.stat.reuTut}; setState(c,'reunion'); c.speed=0; { const p=c.g.position; c.heading=Math.atan2(camera.position.x-p.x,camera.position.z-p.z); } /* straight at you */ }")
rep("U.hopT-=dt; if(!U.petted&&U.hopT<=0&&!(c.hopT>0)){",
    "U.hopT-=dt; if(!U.petted&&U.hopT<=0&&!(c.hopT>0)&&Math.abs(angDiff(c.heading,Math.atan2(cp.x-c.g.position.x,cp.z-c.g.position.z)))<0.3){")
rep("  else if(st==='greet'||st==='bye'){ rx=-0.45;",
"""  else if(st==='reunion'){ const f=c.hopT>0&&c.hopDur?Math.sin(Math.PI*clamp(1-c.hopT/c.hopDur,0,1)):0, p=c.g.position; /* found: each hop rears up at the player, chest high, looking up at you */
    rx=-0.12-0.5*f; hx=-0.35-0.35*f; hy=clamp(angDiff(c.heading,Math.atan2(camera.position.x-p.x,camera.position.z-p.z)),-0.9,0.9); hz=0; eye=1; tailUp=0.6+0.5*f; swish=0.12; earOut=0.2; }
  else if(st==='greet'||st==='bye'){ rx=-0.45;""")
open(p,'w',encoding='utf-8').write(s); print('patched v379e')
