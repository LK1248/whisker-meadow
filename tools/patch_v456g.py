import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("function spinePush(c,ox,oz,r,max=9){","let jamIt=0, jamBusy=false; /* the solver's round, and whether anything still moved */\nfunction spinePush(c,ox,oz,r,max=9){")
rep("  if(!bk)return false; const k=Math.min(bk,max); p.x+=bx*k; p.z+=bz*k; return true; }",
"""  if(bk<1e-3)return false; jamBusy=true; if(jamIt>4){ /* still stuck between things: slide around, toward the open meadow */ const B=bnd(), mx=(B.x0+B.x1)/2-p.x, mz=(B.z0+B.z1)/2-p.z, sg=(-bz*mx+bx*mz)>=0?1:-1, tx=-bz*sg, tz=bx*sg; bx=bx*0.6+tx*0.8; bz=bz*0.6+tz*0.8; bk=Math.max(bk,0.04); }
  const k=Math.min(bk,max); p.x+=bx*k; p.z+=bz*k; return true; }
/* the fence, and the gate opening for the ones on their way through */
function bounds(c){ const p=c.g.position, x0=p.x, z0=p.z; if(!passing(c))fence(c); else if(!(c.hopT>0)){ const h=LV().half; if(c.pathEnd==='hide'){ if(c.state==='path'&&W.runaway&&W.runaway.c===c&&!W.runaway.jOut&&inB(p.x,p.z,-0.2))fence(c); } else if(c.state==='path'&&['home','out'].includes(c.pathEnd)&&inB(p.x,p.z,-0.3)){ const g=gate2Hinge&&Math.abs(p.x-GATE2_X)<Math.abs(p.x)?GATE2_X:0; if(p.z>-h+0.95||Math.abs(p.x-g)>=1.6)fence(c); else if(p.z<-h+0.45)p.x=clamp(p.x,g-0.35,g+0.35); } }
  if(Math.hypot(p.x-x0,p.z-z0)>1e-3)jamBusy=true; if(c.pinP){ c.pinP.x=p.x; c.pinP.z=p.z; } }""")
i=s.index("  for(const c of cs){ if(!passing(c)){ fence(c); continue; }"); j=s.index("\n",i); s=s[:i]+"  jamIt=0; for(const c of cs)bounds(c);"+s[j:]
rep("for(let iter=0;iter<14&&(iter<5||busy);iter++){ busy=false;\n","jamBusy=false; for(let iter=0;iter<16&&(iter<5||busy||jamBusy);iter++){ busy=false; jamBusy=false; jamIt=iter; for(const c of cs)bounds(c);\n")
rep("st=iter<5?(c.lastDt||0.016)*(back?0.25:0.9+(c.speed||0)*1.2):0;","st=(c.lastDt||0.016)*(iter>4?0.6:back?0.25:0.9+(c.speed||0)*1.2);")
a=s.index("if(kd==='low'&&air(c))continue; for(const cc of catCircles(c)){"); b=s.index("\n",a); print(s[a:b]); s=s[:a]+"if(kd==='low'&&air(c))continue; spinePush(c,px,pz,r); }"+s[b:]
rep("(ca[2]+cb[2])*(kiss?0.8:1)-d;","(ca[2]+cb[2])*(kiss?0.88:1)+(fixed(a)||fixed(b)?0.04:0)-d;")
# carried and dropped cats keep off posts as well
rep("for(const it of items)if(it.kind==='tree'||it.kind==='gym')for(const q of partsOf(it))spinePush(c,q[0],q[1],Math.max(q[2],q[3]?0.46:0),0.4);","for(const it of items){ if(it.kind==='tree'||it.kind==='gym')for(const q of partsOf(it))spinePush(c,q[0],q[1],Math.max(q[2],q[3]?0.46:0),0.4); else if(it.posts)for(const [x,z] of it.posts)spinePush(c,it.pos.x+x,it.pos.z+z,0.1,0.4); }")
rep("function clearSpot(c,x,z,h=c.heading){ if(clearAt(c,x,z,h))return {x,z};","function clearSpot(c,x,z,h=c.heading){ const T=tallObst(), p0=c.g.position, sc=c.g.scale.x, ok=(X,Z)=>{ if(!clearAt(c,X,Z,h))return false; const dx=X-p0.x, dz=Z-p0.z, L2=dx*dx+dz*dz||1e-6; return T.every(([ox,oz,r])=>{ const t=clamp(((ox-p0.x)*dx+(oz-p0.z)*dz)/L2,0,1); return t<=0||Math.hypot(p0.x+dx*t-ox,p0.z+dz*t-oz)>r+0.36*sc; }); }; if(ok(x,z))return {x,z};")
rep("if(clearAt(c,X,Z,h))return {x:X,z:Z}; } return {x,z}; }","if(ok(X,Z))return {x:X,z:Z}; } return {x,z}; }")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
