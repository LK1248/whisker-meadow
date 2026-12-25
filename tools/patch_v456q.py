import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("litter:0.7,bed:0.65,","litter:0.85,bed:0.95,")
rep("(roof?1.65:minD>=2.4?1.6:0.95)","(roof?1.65:minD>=2.4?1.6:kind==='bed'||kind==='litter'?1.2:0.95)")
rep("baseY=1.05; coreY=0.46;","baseY=lowCeil(c.g.position)?0.4:1.05; /* lower under a roof or a perch */ coreY=0.46;")
rep("function laneTick(dt){","function laneTick(dt){ for(const c of W.cats)c.lastDt=dt;")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
