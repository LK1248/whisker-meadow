import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("c.heading+=d*Math.min(1,dt*3); } }","const h0=c.heading; c.heading+=d*Math.min(1,dt*3); if(Math.abs(d)>0.02&&!c.landTo){ const p=c.g.position, d1=deepAt(c,p.x,p.z); if(d1>0.03){ const h1=c.heading; c.heading=h0; if(deepAt(c,p.x,p.z)>=d1)c.heading=h1; } } /* turns only as far as there's room */ } }")
rep("['pet','boop'].some(k=>a.state","['pet','boop','nip'].some(k=>a.state")
rep("k<(kind?700:240)","k<(kind?1200:240)")
rep("if(kind&&k<500&&W.cats","if(kind&&k<1150&&W.cats")
rep("c.jamN=(c.jamN||0)+1; if(","c.jamN=(c.jamN||0)+(deepAt(c,p.x,p.z)>0.2?2:1); if(")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
