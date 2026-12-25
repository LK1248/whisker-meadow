import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("&&c.speed<0.3?0.6*c.g.scale.x:0.38;","&&c.speed<0.3?0.45*c.g.scale.x:0.38;")
rep("Math.min(solidR(kind)+0.76,","Math.min(solidR(kind)+0.88,")
rep("if(Math.abs(x)<1&&z<-LV().half+1.2)continue;","if(Math.abs(x)<1&&z<-LV().half+(kind&&LV().half>3?1.7:1.2))continue;")
rep("  for(const c of cs){ if((c.jamC=(c.jamC||0)+1)<2)continue;","""  for(const c of cs)if(c.landTo&&c.landK<0.75&&!((c.relT||0)>W.time)){ const L=c.landTo, sc=c.g.scale.x; if(W.cats.some(o=>o!==c&&!(o.away>0)&&!o.carried&&o.g.visible&&!(o.g.position.y>0.5)&&!(c.state==='boop'&&c.boopP===o)&&catCircles(o).some(q=>Math.hypot(q[0]-L.x,q[1]-L.z)<q[2]+0.28*sc))){ /* somebody walked in under it: comes down beside them */ c.relT=W.time+0.25; const q=clearSpot(c,L.x,L.z); if(Math.hypot(q.x-L.x,q.z-L.z)>0.05){ c.landFrom=c.g.position.clone(); c.landTo=new V3(q.x,0,q.z); c.landK=0; c.landD=0.3; c.landHi=true; c.hopT=Math.max(c.hopT,0.36); } } }
  for(const c of cs){ if((c.jamC=(c.jamC||0)+1)<2)continue;""")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
