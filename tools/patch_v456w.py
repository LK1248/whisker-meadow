import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("<=Math.max(0.04,d0*(1-q/r)+0.03);","<=(q<r*0.5?d0+0.03:Math.max(0.05,d0*2*(1-q/r)+0.02));")
rep("ok=(X,Z)=>{ if(!clearAt(c,X,Z,h))return false; const dx","ok=(X,Z)=>{ if(!clearAt(c,X,Z,h)||!low0&&lowCeil({x:X,z:Z}))return false; const dx")
rep("const T=tallObst(), p0=c.g.position, sc=c.g.scale.x, ok=","const T=tallObst(), p0=c.g.position, low0=lowCeil(p0), sc=c.g.scale.x, ok=")
rep("&&c.state!=='perch'&&!c.climb&&c.after!=='perch'&&(lowCeil","&&c.state!=='perch'&&!c.climb&&!(c.after==='perch'&&c.state==='walk')&&(lowCeil")
rep("&&['home','out'].includes(c.pathEnd)&&inB(p.x,p.z,-0.3)){","&&c.gateWait)p.z=Math.min(p.z,-h-0.75); else if(c.state==='path'&&['home','out'].includes(c.pathEnd)&&inB(p.x,p.z,-0.3)){")
rep("litter:0.85,bed:0.95,","litter:0.95,bed:1.15,")
rep("g=Math.min(g,Math.hypot(a[0]-b[0],a[1]-b[1])-a[2]-b[2]-0.72); return g; }","g=Math.min(g,Math.hypot(a[0]-b[0],a[1]-b[1])-a[2]-b[2]-0.72); for(const it of items)if((it.kind==='shelter')!==(kind==='shelter'))g=Math.min(g,Math.hypot(it.pos.x-x,it.pos.z-z)-1.75-solidR(kind==='shelter'?it.kind:kind)); return g; }")
rep("  for(const c of cs)bounds(c);\n  peopleSolid();\n","""  for(const c of cs)bounds(c);
  peopleSolid(); takeBack(cs,fixed);
""")
rep("function collide(){\n","""/* a step that would leave a cat inside something is taken back */
function takeBack(cs,fixed){ const skip=c=>fixed(c)||c.hopT>0||c.landTo||c.unj||c.swimT>0||!c.okP||(c.vtOff||0)>W.time;
  for(const c of cs)c.vtN=0;
  for(let r=0;r<3;r++){ let any=false; for(const c of cs){ if(skip(c))continue; const p=c.g.position, q=c.okP, mv=Math.hypot(p.x-q[0],p.z-q[1]), h=c.heading; if(mv>0.4||mv<1e-4&&Math.abs(h-q[2])<1e-3)continue; const d=deepAt(c,p.x,p.z); if(d<0.05)continue; const x=p.x, z=p.z; p.x=q[0]; p.z=q[1]; c.heading=q[2]; if(deepAt(c,p.x,p.z)<d-0.004){ c.vtN=1; any=true; if(c.pinP){ c.pinP.x=p.x; c.pinP.z=p.z; } } else { p.x=x; p.z=z; c.heading=h; } } if(!any)break; }
  for(const c of cs){ const dt=c.lastDt||0.016; if(c.vtN){ c.speed*=0.7; c.vtT=(c.vtT||0)+dt; if(c.vtT>0.6){ c.vtT=0; if(c.state==='walk'){ setState(c,'idle',rand(0.6,1.4)); } else c.vtOff=W.time+0.5; } } else c.vtT=Math.max(0,(c.vtT||0)-dt*0.5); const p=c.g.position; (c.okP=c.okP||[])[0]=p.x; c.okP[1]=p.z; c.okP[2]=c.heading; } }
function collide(){
""")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
