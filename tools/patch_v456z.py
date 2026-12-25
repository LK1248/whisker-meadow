import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("c.vtOff=W.time+0.5;","c.vtOff=W.time+0.1;")
rep("hr=0.28*s*(1+0.36*(1-c.age))","hr=0.3*s*(1+0.36*(1-c.age))")
rep("const q=slipSpot(c); if(q){ c.unj=q; c.unjT=W.time+0.45; } c.jamN=0; }","const q=slipSpot(c); if(q){ c.unj=q; c.unjT=W.time+0.45; c.noWay=0; } else if((c.noWay=(c.noWay||0)+1)>2){ /* boxed in: one hop to open grass */ c.noWay=0; const k=clearSpot(c,p.x,p.z); const d=Math.hypot(k.x-p.x,k.z-p.z); if(d>0.05&&d<3.2){ c.pinP=null; c.landFrom=p.clone(); c.landLo=false; c.landHi=true; c.landTo=new V3(k.x,0,k.z); c.landK=0; c.landD=clamp(d*0.3,0.3,0.6); hop(c,0.6,c.landD+0.08); } } c.jamN=0; }")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
