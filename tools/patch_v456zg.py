import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("addItem('litter',new V3(1.9,0,-1.6))","addItem('litter',new V3(1.6,0,-1.55))")
rep("if(!inB(x,z,0.35)||inPond(x,z,0.45))return false; for(const o of W.cats)","if(!inB(x,z,c.state==='flop'?0.98*sc:0.35)||inPond(x,z,0.45))return false; for(const o of W.cats)")
rep("if(!passing(c))fence(c); else if(!(c.hopT>0)){","if(!passing(c)||['greet','bye'].includes(c.state)&&inB(p.x,p.z,0.05))fence(c); else if(!(c.hopT>0)){")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
