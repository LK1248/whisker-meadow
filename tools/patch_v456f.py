import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
i=s.index("      for(const ca of catCircles(a))for(const cb of catCircles(b)){ const dx=cb[0]-ca[0]"); j=s.index("    for(const c of cs){ if(c.pinP){ c.g.position.x=c.pinP.x;",i)
s=s[:i]+"""      let top=0, sx=0, sz=0; for(const ca of catCircles(a))for(const cb of catCircles(b)){ const dx=cb[0]-ca[0], dz=cb[1]-ca[1], d=Math.hypot(dx,dz)||0.001, k=(ca[2]+cb[2])*(kiss?0.8:1)-d; if(k>0){ top=Math.max(top,k); sx+=dx/d*k; sz+=dz/d*k; } }
      if(top<1e-3)continue; busy=true; let nx=sx, nz=sz, L=Math.hypot(sx,sz); if(L<top*0.6){ /* head and tail push opposite ways: slide apart sideways */ const h=a.heading, qx=Math.cos(h), qz=-Math.sin(h), o=(b.g.position.x-a.g.position.x)*qx+(b.g.position.z-a.g.position.z)*qz, sg=Math.abs(o)>0.03?Math.sign(o):a.id>b.id?1:-1; nx=qx*sg; nz=qz*sg; L=1; } nx/=L; nz/=L;
      let wa=a.pinP||fixed(a)?0:a.state==='boop'&&b.state!=='boop'?0.25:heavy(a), wb=b.pinP||fixed(b)?0:b.state==='boop'&&a.state!=='boop'?0.25:heavy(b); if(!wa&&!wb){ if(a.pinP&&!fixed(a))wa=1; else if(b.pinP&&!fixed(b))wb=1; else continue; } const pa=top*wa/(wa+wb), pb=top*wb/(wa+wb); a.g.position.x-=nx*pa; a.g.position.z-=nz*pa; b.g.position.x+=nx*pb; b.g.position.z+=nz*pb;
      if(a.pinP&&wa){ a.pinP.x=a.g.position.x; a.pinP.z=a.g.position.z; } if(b.pinP&&wb){ b.pinP.x=b.g.position.x; b.pinP.z=b.g.position.z; }
      for(const [c,o] of [[a,b],[b,a]]){ if(fixed(c)||passing(c))continue; const p=c.g.position, x0=p.x, z0=p.z; fence(c); const ex=p.x-x0, ez=p.z-z0; if((ex||ez)&&!o.pinP&&!fixed(o)){ o.g.position.x+=ex; o.g.position.z+=ez; } } }
"""+s[j:]
rep("  for(let iter=0;iter<5;iter++){\n","  let busy=true; for(let iter=0;iter<14&&(iter<5||busy);iter++){ busy=false;\n")
# leaving cats: always through the opening, never across the fence
rep("...(k.g.position.z>-h+0.9?planTo(k,gx,-h+0.75):[])","...(inB(k.g.position.x,k.g.position.z,0)?planTo(k,gx,-h+0.75):[])")
rep("st=(c.lastDt||0.016)*(back?0.25:0.9+(c.speed||0)*1.2);","st=iter<5?(c.lastDt||0.016)*(back?0.25:0.9+(c.speed||0)*1.2):0;")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
