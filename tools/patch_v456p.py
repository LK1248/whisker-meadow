import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("+(c.speed>2.5?0.07:0);","+(c.speed>1.5||c.state==='nip'?0.07:0);")
rep("m=['flop','sleep','pet','nip','idle','groom'].includes(c.state)&&c.speed<0.3?0.6*c.g.scale.x:0.38;","m=c.state==='flop'?0.82*c.g.scale.x:['sleep','pet','nip','idle','groom'].includes(c.state)&&c.speed<0.3?0.6*c.g.scale.x:0.38;")
rep("<0.85&&Math.abs(y-S.y)<0.75)return false;","<0.85&&Math.abs(y-S.y)<0.95)return false;")
rep("  solO=null; jamIt=0; for(const c of cs)bounds(c);","""  solO=null; jamIt=0;
  /* pushed from all sides and nowhere to go: slip to the nearest free spot */
  if(busy||jamBusy)for(const c of cs){ if(c.jamT!==W.time||passing(c)||c.hopT>0||c.landTo||(c.unjT||0)>W.time)continue; c.jamN=W.time-(c.jamL??-9)<0.12?(c.jamN||0)+1:1; c.jamL=W.time; if(c.jamN>=2){ const p=c.g.position, q=clearSpot(c,p.x,p.z); if(Math.hypot(q.x-p.x,q.z-p.z)<1.6){ c.unj=q; c.unjT=W.time+0.35; } c.jamN=0; } }
  for(const c of cs)if(c.unj){ const p=c.g.position, dx=c.unj.x-p.x, dz=c.unj.z-p.z, d=Math.hypot(dx,dz), k=Math.min(d,(c.lastDt||0.016)*5); if(d<0.02||(c.unjT||0)<=W.time||passing(c)||c.hopT>0){ c.unj=null; continue; } p.x+=dx/d*k; p.z+=dz/d*k; if(c.pinP){ c.pinP.x=p.x; c.pinP.z=p.z; } }
  for(const c of cs)bounds(c);""")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
