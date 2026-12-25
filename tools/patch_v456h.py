import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("hr=0.275*s*(1+0.28*(1-c.age));","hr=0.28*s*(1+0.36*(1-c.age));")
# people: things and cats in the same solve
i=s.index("  { const O=navObst(); for(let i=0;i<helpers.length;i++){ const hp=helpers[i]"); j=s.index("/* helpers don't walk through things either */",i); blk=s[i:j]; s=s[:i]+"  peopleSolid();"+s[j+len("/* helpers don't walk through things either */"):]
rep("let jamIt=0, jamBusy=false;","function peopleSolid(){\n"+blk.rstrip()+" }\nlet jamIt=0, jamBusy=false;")
rep("jamIt=iter; for(const c of cs)bounds(c);\n","jamIt=iter; peopleSolid(); for(const c of cs)bounds(c);\n")
rep("if(k>0){ hp0.x+=dx/d*k*kc;","if(k>0){ if(k>1e-3)busy=true; hp0.x+=dx/d*k*kc;")
rep("hp0=c.g.position; if(!(c.hopT>0&&hp0.y>0.5))","hp0=c.g.position; if(!(c.hopT>0&&hp0.y>0.8))")
# pairs that stay jammed: slide around each other, and in the end even a petted cat gives way
rep("nx/=L; nz/=L;\n      let wa=","nx/=L; nz/=L; if(iter>7){ const B=bnd(), mv=a.pinP||fixed(a)?b:a, sd=mv===b?1:-1, mx=(B.x0+B.x1)/2-mv.g.position.x, mz=(B.z0+B.z1)/2-mv.g.position.z, sg=(-nz*mx+nx*mz)*sd>=0?1:-1, tx=-nz*sg, tz=nx*sg; nx=nx*0.6+tx*0.8; nz=nz*0.6+tz*0.8; top=Math.max(top,0.04); }\n      let wa=")
rep("else if(b.pinP&&!fixed(b))wb=1; else continue; } const pa=","else if(b.pinP&&!fixed(b))wb=1; else continue; } if(iter>11){ if(a.pinP&&!fixed(a))wa=0.5; if(b.pinP&&!fixed(b))wb=0.5; } const pa=")
rep("c.after!=='perch'&&lowCeil(c.g.position))h=0.12;","c.after!=='perch'&&(lowCeil(c.g.position)||c.speed>1&&[0.7,1.4,2.1].some(q=>lowCeil({x:c.g.position.x+Math.sin(c.heading)*q,z:c.g.position.z+Math.cos(c.heading)*q}))))h=0.12;")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
P='tools/sim/collide_bot.js'; s=io.open(P,encoding='utf-8').read()
rep("()=>at(a)+COL.why+","()=>at(a)+COL.why+' solver '+(it.posts?it.posts.map(q=>[it.pos.x+q[0],it.pos.z+q[1],0.1]):partsOf(it)||[]).map(o=>Math.max(...catCircles(a).map(q=>q[2]+o[2]-Math.hypot(q[0]-o[0],q[1]-o[1]))).toFixed(2))+' it'+jamIt+(COL.jam||0)+' hop'+a.hopT.toFixed(2)+")
rep("COL.tag(a),'fence',()=>at(a)","COL.tag(a),'fence',()=>at(a)+(W.runaway&&W.runaway.c===a?' R out'+W.runaway.jOut+' J'+W.runaway.jump.x.toFixed(1)+','+W.runaway.jump.z.toFixed(1)+' jo'+W.runaway.jo.x.toFixed(1)+','+W.runaway.jo.z.toFixed(1)+' t'+W.runaway.t.toFixed(1):' noR')+' path '+(a.path||[]).map(q=>q.x.toFixed(1)+','+q.z.toFixed(1)).join(' ')")
io.open(P,'w',encoding='utf-8',newline='').write(s)
