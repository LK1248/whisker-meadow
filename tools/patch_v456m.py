import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("hr=0.28*s*(1+0.36*(1-c.age));","hr=0.28*s*(1+0.36*(1-c.age))+(c.speed>2.5?0.07:0);")
rep("if(spinePush(c,q[0],q[1],q[2],st))hit=true;","if(spinePush(c,q[0],q[1],q[3]&&(c.hopT>0||c.state==='laser')&&it.kind==='tree'?0.42:q[2],st))hit=true; /* no pouncing under a perch */")
rep("k=cc[2]+0.2-d; if(k>0){ if(k>0.015)","k=cc[2]+0.25-d; if(k>0){ if(k>0.015)")
s=s.replace("-r-0.62)","-r-(it.kind==='bed'||it.kind==='litter'?0.85:0.62))"); s=s.replace("-F0-0.62)","-F0-(kind==='bed'||kind==='litter'?0.85:0.62))")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
