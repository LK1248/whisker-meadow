import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("{ if(h>0.12&&h<1&&c.state","{ if(h>0.12&&dur!==0.72/* the leap over the fence */&&c.state")
rep("(c.state==='sleep'&&it.kind==='bed')){ const p=c.g.position; p.x+=Math.sin(c.heading)*0.8; p.z+=Math.cos(c.heading)*0.8; } }",
"""(c.state==='sleep'&&it.kind==='bed')){ const p=c.g.position; let q=null; /* out on a side with room */
      if(c.state!=='perch'&&c.g.parent===scene)for(const r of [0.8,1,1.25,1.6]){ for(const a of [0,0.5,-0.5,1,-1,1.6,-1.6,2.3,-2.3,3.1]){ const X=it.pos.x+Math.sin(c.heading+a)*r, Z=it.pos.z+Math.cos(c.heading+a)*r; if(Math.hypot(X-it.pos.x,Z-it.pos.z)>itemR(it)+0.2&&clearAt(c,X,Z)){ q=new V3(X,0,Z); break; } } if(q)break; }
      if(q&&!c.carried&&['idle','walk'].includes(st)){ c.landFrom=p.clone(); c.landLo=false; c.landHi=false; c.landTo=q; c.landK=0; c.landD=0.3; hop(c,0.14,0.36); } else if(q){ p.x=q.x; p.z=q.z; } else { p.x+=Math.sin(c.heading)*0.8; p.z+=Math.cos(c.heading)*0.8; } } }""")
rep("!['idle','laser','chase','watch','groom','boop','itch','romp'].includes(c.state)","!['idle','laser','chase','watch','groom','boop','itch','romp','rub','flop','pet'].includes(c.state)")
rep("c.useItem===it||c.afterData===it&&c.after)continue; if(PARTS","c.useItem===it||c.afterData===it&&['walk','nip','scratch','play'].includes(c.state))continue; if(PARTS")
rep("  for(const o of W.decoObst||[])put(o[0],o[1],o[2]); for","  if(!passing(c)&&!(c.hopT>0)){ const F=bnd(); for(const b of B)m=Math.max(m,F.x0-b[0]+b[2]*0.8,b[0]+b[2]*0.8-F.x1,F.z0-b[1]+b[2]*0.8,b[1]+b[2]*0.8-F.z1); }\n  for(const o of W.decoObst||[])put(o[0],o[1],o[2]); for")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
