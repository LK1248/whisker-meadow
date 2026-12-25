import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("function clearSpot(c,x,z,h=c.heading,way=true){ const T=tallObst(), p0=c.g.position, sc=c.g.scale.x, ok=(X,Z)=>{ if(!clearAt(c,X,Z,h))return false; if(!way)return true; const dx",
"""/* how deep a cat standing here would be in anything around it */
function deepAt(c,x,z){ let m=0; const p=c.g.position, B=catCircles(c).map(q=>[q[0]-p.x+x,q[1]-p.z+z,q[2]]), put=(X,Z,r)=>{ for(const b of B)m=Math.max(m,r+b[2]-Math.hypot(X-b[0],Z-b[1])); };
  for(const o of W.cats)if(o!==c&&!(o.away>0)&&!o.carried&&o.g.visible&&Math.hypot(o.g.position.x-x,o.g.position.z-z)<2.4)for(const q of catCircles(o))put(q[0],q[1],q[2]);
  for(const it of items){ if(Math.hypot(it.pos.x-x,it.pos.z-z)>3.5||it.kind==='ball'&&it.tier===1||it.kind==='nip')continue; if(PARTS[it.kind])for(const q of partsOf(it))put(q[0],q[1],q[2]); else if(it.posts)for(const [a,b] of it.posts)put(it.pos.x+a,it.pos.z+b,0.1); else if(itemR(it))put(it.pos.x,it.pos.z,itemR(it)); }
  for(const q of people())put(q.g.position.x,q.g.position.z,0.22); return m; }
/* nearest free spot it can slide to without going deeper into anything on the way */
function slipSpot(c){ const p=c.g.position, d0=deepAt(c,p.x,p.z); if(d0<0.05)return null; for(let r=0.15;r<2.2;r+=0.15)for(let i=0,n=Math.round(8+r*8);i<n;i++){ const a=i/n*6.283+r*3, X=p.x+Math.cos(a)*r, Z=p.z+Math.sin(a)*r; if(!clearAt(c,X,Z))continue; let ok=true; for(let q=0.12;q<r&&ok;q+=0.12)ok=deepAt(c,p.x+(X-p.x)*q/r,p.z+(Z-p.z)*q/r)<=Math.max(0.04,d0*(1-q/r)+0.03); if(ok)return {x:X,z:Z}; } return null; }
function clearSpot(c,x,z,h=c.heading){ const T=tallObst(), p0=c.g.position, sc=c.g.scale.x, ok=(X,Z)=>{ if(!clearAt(c,X,Z,h))return false; const dx""")
rep("let q=clearSpot(c,p.x,p.z); if(Math.hypot(q.x-p.x,q.z-p.z)>1.6||q.x===p.x&&q.z===p.z)q=clearSpot(c,p.x,p.z,c.heading,false); if(Math.hypot(q.x-p.x,q.z-p.z)<2.2){ c.unj=q; c.unjT=W.time+0.35; }","const q=slipSpot(c); if(q){ c.unj=q; c.unjT=W.time+0.45; }")
rep("if(c.jamN>=2){ const p=c.g.position; const q","if(c.jamN>=2){ const q")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
