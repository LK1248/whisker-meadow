# v337: mice caught inside the fence (after the meadow grows) run back out instead of freezing in place; mice keep off pond water
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("for(const m of mice){ const p=m.g.position; m.flee=Math.max(0,m.flee-dt);",
"""for(const m of mice){ const p=m.g.position; m.flee=Math.max(0,m.flee-dt);
    if(inB(p.x,p.z,-0.4)){ if(!m.esc){ const B=bnd(), o=[[p.x,B.z0-1.2,p.z-B.z0],[p.x,B.z1+1.2,B.z1-p.z],[B.x0-1.2,p.z,p.x-B.x0],[B.x1+1.2,p.z,B.x1-p.x]].sort((a,b)=>a[2]-b[2])[0]; m.esc=true; m.tgt={x:o[0],z:o[1]}; m.wait=0; } } else m.esc=false; /* inside the fence (the meadow grew round it): scurry straight back out */""")
rep("if(nc){ m.flee=1.2;","if(nc&&!m.esc){ m.flee=1.2;")
rep("if(inB(p.x,p.z,-0.4)){ p.x-=Math.sin(m.h)*sp*dt*2; p.z-=Math.cos(m.h)*sp*dt*2; m.tgt=null; }",
"""if(!m.esc&&inB(p.x,p.z,-0.4)){ p.x-=Math.sin(m.h)*sp*dt*2; p.z-=Math.cos(m.h)*sp*dt*2; m.tgt=null; }
    for(const [px,pz,r] of ponds()){ const dx=p.x-px, dz=p.z-pz, d=Math.hypot(dx,dz)||0.01, R2=r+0.25; if(d<R2){ const k=Math.min(R2-d,dt*4); p.x+=dx/d*k; p.z+=dz/d*k; } } /* mice don't wade into ponds */""")
io.open(p,'w',encoding='utf8').write(s); print('ok')
# collisions: the head circle follows where the head really is (lying on the side it drops sideways, grooming tucks it in)
s=io.open(p,encoding='utf8').read()
rep("return [[p.x+fx,p.z+fz,0.3*s],[p.x-fx,p.z-fz,0.3*s],[p.x+sh*0.58*s,p.z+ch*0.58*s,hr]]; }",
"const ho=c.hOff, hf=ho?ho[0]:0.58*s, hs=ho?ho[1]:0;\n  return [[p.x+fx,p.z+fz,0.3*s],[p.x-fx,p.z-fz,0.3*s],[p.x+sh*hf+ch*hs,p.z+ch*hf-sh*hs,hr]]; }")
rep("if(!Number.isFinite(c.heading))c.heading=0; }",
"""if(!Number.isFinite(c.heading))c.heading=0;
    /* where the head is, from the last drawn pose (both matrices from the same frame), in the cat's own frame */
    const e=c.g.matrixWorld.elements, he=c.head&&c.head.matrixWorld.elements, gx=e[12], gz=e[14];
    if(he&&Number.isFinite(he[12]+he[14])&&Math.hypot(gx-p.x,gz-p.z)<0.3&&(gx||gz)){ const dx=he[12]-gx, dz=he[14]-gz, sh=Math.sin(c.heading), ch=Math.cos(c.heading); c.hOff=[clamp(dx*sh+dz*ch,-0.2,0.8*c.g.scale.x),clamp(dx*ch-dz*sh,-0.5,0.5)]; } else c.hOff=null; }""")
io.open(p,'w',encoding='utf8').write(s); print('ok3')
# collisions: a cat being petted next to a cat that just settled into a litter box / bed / perch gets nudged aside (both were immovable, so they stayed inside each other)
s=io.open(p,encoding='utf8').read()
rep("if(d<m){ const wa=a.pinP||fixed(a)?0:1, wb=b.pinP||fixed(b)?0:1; if(!wa&&!wb)continue; const pa=(m-d)*wa/(wa+wb), pb=(m-d)*wb/(wa+wb), nx=dx/d, nz=dz/d; a.g.position.x-=nx*pa; a.g.position.z-=nz*pa; b.g.position.x+=nx*pb; b.g.position.z+=nz*pb;",
"if(d<m){ let wa=a.pinP||fixed(a)?0:1, wb=b.pinP||fixed(b)?0:1; if(!wa&&!wb){ if(a.pinP&&!fixed(a))wa=1; else if(b.pinP&&!fixed(b))wb=1; else continue; } const pa=(m-d)*wa/(wa+wb), pb=(m-d)*wb/(wa+wb), nx=dx/d, nz=dz/d; a.g.position.x-=nx*pa; a.g.position.z-=nz*pa; b.g.position.x+=nx*pb; b.g.position.z+=nz*pb;\n          if(a.pinP&&wa){ a.pinP.x=a.g.position.x; a.pinP.z=a.g.position.z; } if(b.pinP&&wb){ b.pinP.x=b.g.position.x; b.pinP.z=b.g.position.z; }")
io.open(p,'w',encoding='utf8').write(s); print('ok4')
# collisions: a cat walking into a booping pair mostly gives way (the boop pulls its pair back together, so equal pushing kept them inside each other)
s=io.open(p,encoding='utf8').read()
rep("let wa=a.pinP||fixed(a)?0:1, wb=b.pinP||fixed(b)?0:1;","let wa=a.pinP||fixed(a)?0:a.state==='boop'&&b.state!=='boop'?0.25:1, wb=b.pinP||fixed(b)?0:b.state==='boop'&&a.state!=='boop'?0.25:1;")
io.open(p,'w',encoding='utf8').write(s); print('ok5')
