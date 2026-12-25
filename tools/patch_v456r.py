import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("function clearSpot(c,x,z,h=c.heading){","function clearSpot(c,x,z,h=c.heading,way=true){")
rep("if(!clearAt(c,X,Z,h))return false; const dx=X-p0.x","if(!clearAt(c,X,Z,h))return false; if(!way)return true; const dx=X-p0.x")
rep("if(c.jamT!==W.time||passing(c)||c.hopT>0||c.landTo||(c.unjT||0)>W.time)continue;","if(c.jamT!==W.time||passing(c)&&!inB(c.g.position.x,c.g.position.z,0.6)||c.hopT>0||c.landTo||(c.unjT||0)>W.time||cs.some(o=>o!==c&&o.unj&&dist2(o.g.position,c.g.position)<2.2))continue;")
rep("const p=c.g.position, q=clearSpot(c,p.x,p.z); if(Math.hypot(q.x-p.x,q.z-p.z)<1.6){","const p=c.g.position; let q=clearSpot(c,p.x,p.z); if(Math.hypot(q.x-p.x,q.z-p.z)>1.6||q.x===p.x&&q.z===p.z)q=clearSpot(c,p.x,p.z,c.heading,false); if(Math.hypot(q.x-p.x,q.z-p.z)<2.2){")
rep("(c.unjT||0)<=W.time||passing(c)||c.hopT>0){ c.unj=null;","(c.unjT||0)<=W.time||c.hopT>0){ c.unj=null;")
rep("if(kind==='gym')edge=Math.min(2.2,LV().half*0.45);","if(kind==='gym')edge=Math.min(2.4,LV().half*0.45); else if(kind==='tree')edge=1.45;")
rep("Math.abs(a.g.position.z+LV().half)<1.2){","Math.abs(a.g.position.z+LV().half)<0.8){")
# nobody turns sideways in the gate opening
rep("if(c.carried||d<0.6&&!pth||pth&&c.hopT>0)return want;","if(c.carried||d<0.6&&!pth||pth&&c.hopT>0)return want; if(pth&&Math.abs(c.g.position.z+LV().half)<0.75&&(Math.abs(c.g.position.x)<0.8||gate2Hinge&&Math.abs(c.g.position.x-GATE2_X)<0.8))return want;")
# a runaway never strolls along inside the fence line
rep("&&!W.runaway.jOut&&inB(p.x,p.z,-0.2))fence(c); }","&&!W.runaway.jOut&&inB(p.x,p.z,-0.2))fence(c); else if(c.state==='path'&&inB(p.x,p.z,-0.75)&&!inB(p.x,p.z,0.8)){ const B=bnd(), e=[[p.x-B.x0,'x',B.x0-0.75],[B.x1-p.x,'x',B.x1+0.75],[p.z-B.z0,'z',B.z0-0.75],[B.z1-p.z,'z',B.z1+0.75]].sort((a,b)=>a[0]-b[0])[0]; if(p.y<0.2)p[e[1]]+=clamp(e[2]-p[e[1]],-0.12,0.12); } }")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
