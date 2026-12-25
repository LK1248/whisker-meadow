import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("cs.some(o=>o!==c&&o.unj&&dist2(","cs.some(o=>o!==c&&o.unj&&(o.unjT||0)>W.time&&dist2(")
rep("const ho=c.hOff, hf=ho?ho[0]:0.58*s,","const ho=c.hOff, up=['walk','path','stalk','chase','laser','trot'].includes(c.state)?0.55*s:-1, hf=ho?Math.max(ho[0],up):0.58*s,")
rep("if(inPond(x,z,0.3)||!inB(x,z,0.2)){ c.vaultCD=1.6;","if(lowCeil({x,z})){ c.vaultCD=1; return; } if(inPond(x,z,0.3)||!inB(x,z,0.2)){ c.vaultCD=1.6;")
rep("if(ok(X,Z)){ q=new V3(X,0,Z); break; } } if(q){ c.landFrom","if(ok(X,Z)&&[0.3,0.6,0.85].every(k=>deepAt(c,p.x+(X-p.x)*k,p.z+(Z-p.z)*k)<0.06)){ q=new V3(X,0,Z); break; } } if(q){ c.landFrom")
rep("it.kind==='spa'?0.09:0.13]","(it.kind==='spa'?0.09:0.13)+(c.speed>2.5?0.03:0)]")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
