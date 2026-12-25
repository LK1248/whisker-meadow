import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("if(c.vtT>0.6){ c.vtT=0; if(c.state==='walk'){","if(c.vtT>(c.state==='walk'?0.6:3)){ c.vtT=0; if(c.state==='walk'){")
io.open(P,'w',encoding='utf-8',newline='').write(s)
