import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
# the middle of the body counts too, and scenery
rep("B=catCircles(c).map(q=>[q[0]-p.x+x,q[1]-p.z+z,q[2]]), put","B=catCircles(c).concat([[p.x,p.z,0.3*c.g.scale.x]]).map(q=>[q[0]-p.x+x,q[1]-p.z+z,q[2]]), put")
rep("  for(const q of people())put(q.g.position.x,q.g.position.z,0.22); return m; }","  for(const o of W.decoObst||[])put(o[0],o[1],o[2]); for(const q of people())put(q.g.position.x,q.g.position.z,0.22); return m; }")
rep("put(it.pos.x+a,it.pos.z+b,0.1);","put(it.pos.x+a,it.pos.z+b,0.12);")
rep("[it.pos.x+x,it.pos.z+z,it.kind==='spa'?0.07:0.1]","[it.pos.x+x,it.pos.z+z,it.kind==='spa'?0.09:0.13]")
rep("a.state===k||b.state===k)?0.04:0)","a.state===k||b.state===k)?0.05:kiss?0:0.03)")
rep("k==='bed'?0.55:k==='bowl'","k==='bed'?0.72:k==='bowl'")
# in the gateway the way is narrow enough already
rep("c.unj||c.swimT>0||!c.okP||","c.unj||c.swimT>0||!c.okP||passing(c)&&Math.abs(c.g.position.z+LV().half)<1.3||")
# two that meet head-on: both bear right and go round each other
rep("const p=c.g.position; (c.okP=c.okP||[])[0]=p.x;","""const p=c.g.position;
    const wp=c.state==='path'?c.path&&c.path[0]:c.state==='walk'?c.target:null; if(wp&&!(c.hopT>0)&&!c.landTo){ const d=Math.hypot(wp.x-p.x,wp.z-p.z); if(c.pgX!==wp.x||c.pgZ!==wp.z||d<c.pgD-0.12){ c.pgX=wp.x; c.pgZ=wp.z; c.pgD=d; c.pgT=0; } else if((c.pgT+=dt)>0.5){ c.pgT=0; if(W.cats.some(o=>o!==c&&!(o.away>0)&&!o.carried&&dist2(o.g.position,p)<1.5)||people().some(m=>dist2(m.g.position,p)<1.1)){ c.sideN=W.time-(c.sideT||-9)<1.5?(c.sideN||0)+1:0; c.sideT=W.time+0.6; } } } else c.pgX=null;
    (c.okP=c.okP||[])[0]=p.x;""")
rep("function steerAround(c,dx,dz,d){ let want=Math.atan2(dx,dz);","function steerAround(c,dx,dz,d){ let want=Math.atan2(dx,dz); if((c.sideT||0)>W.time&&!c.carried)return want-1.25*((c.sideN||0)%4<2?1:-1);")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
