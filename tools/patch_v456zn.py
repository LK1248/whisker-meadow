import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("navObst().concat(...items.filter(i=>PARTS[i.kind]&&i.kind!=='nip'&&Math.hypot(i.pos.x-x,i.pos.z-z)<4).map(partsOf))","navObst()")
rep("0.98*sc:0.35)||inPond(x,z,0.45))return false;","0.98*sc:Math.max(0.35,0.45*sc))||inPond(x,z,0.45)||![0.72,-0.55].every(L=>inB(x+sh*L*sc,z+ch*L*sc,0.17)))return false;")
rep("  peopleSolid(); takeBack(cs,fixed);\n","""  peopleSolid(); takeBack(cs,fixed);
  for(const m of helpers){ const p=m.g.position, deep=()=>{ let b=0; for(const c of cs)if(m.rubBy!==c&&!(m.task&&m.task.cat===c)&&!(c.hopT>0)&&dist2(c.g.position,p)<1.6)for(const q of catCircles(c))b=Math.max(b,q[2]+0.2-Math.hypot(q[0]-p.x,q[1]-p.z)); return b; }, q=m.okP; /* helpers too: no squeezing past a cat that's staying put */
    if(q&&Math.hypot(p.x-q[0],p.z-q[1])<0.4){ const d=deep(); if(d>0.04){ const x=p.x, z=p.z; p.x=q[0]; p.z=q[1]; if(deep()>=d-0.004){ p.x=x; p.z=z; } else m.speed=(m.speed||0)*0.7; } } (m.okP=m.okP||[])[0]=p.x; m.okP[1]=p.z; }
""")
io.open(P,'w',encoding='utf-8',newline='').write(s)
