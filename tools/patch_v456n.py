import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
# a dropped cat comes down gradually, sideways first
rep("c.g.position.y=st==='perch'&&c.climb?c.climb.y:","c.g.position.y=st==='perch'&&c.climb?c.climb.y:c.landTo&&c.landFrom?c.landFrom.y*(1-c.landK*(c.landHi?c.landK*c.landK:1)):")
rep("c.landFrom=p.clone(); c.landTo=","c.landFrom=p.clone(); c.landHi=!!near&&!lowCeil(p); c.landTo=")
rep("{ const f=clamp(dx*sh+dz*ch,-0.2,0.8*c.g.scale.x); c.hF=Math.max(f,(c.hF??f)-(c.lastDt||0.016)*(c.speed>1.5?0.5:3)); }","{ const f=clamp(dx*sh+dz*ch,-0.2,0.8*c.g.scale.x); c.hF=c.speed>1.5?Math.max(f,(c.hF??f)-(c.lastDt||0.016)*0.5):f; }")
rep("return [[p.x+fx,p.z+fz,0.3*s],[p.x-fx,p.z-fz,0.3*s]","const br=(c.state==='rub'?0.35:0.3)*s; return [[p.x+fx,p.z+fz,br],[p.x-fx,p.z-fz,br]")
rep("function above(x,y){ return x.g.position.y>0.7*y.g.scale.y; }","function above(x,y){ return x.g.position.y>0.95*y.g.scale.y; }")
rep("if(back&&!hit)c.offIt=null; continue; }","if(hit&&iter>10){ const dx=c.g.position.x-it.pos.x, dz=c.g.position.z-it.pos.z, d=Math.hypot(dx,dz)||1; c.g.position.x+=dx/d*0.05; c.g.position.z+=dz/d*0.05; } /* caught in a nook: straight out */ if(back&&!hit)c.offIt=null; continue; }")
rep("for(let iter=0;iter<16&&","for(let iter=0;iter<22&&")
rep("if(f<0.08||f>0.92)continue;","if(f<0.08||f>0.92)continue; if(TO.some(([ox,oz,r])=>{ const al=clamp(-((ox-x)*nx+(oz-z)*nz),0,1.2); return Math.hypot(x-nx*al-ox,z-nz*al-oz)<r+0.45; }))continue; /* room to jump */")
rep("function runJumpSpot(){ const B=bnd()","function runJumpSpot(){ const TO=tallObst(), B=bnd()")
rep("PARTS={tree:[null,[[0,0,0.2,1]],[[0,0,0.2,1],[0.5,0,0.35]","PARTS={tree:[null,[[0,0,0.22,1]],[[0,0,0.22,1],[0.5,0,0.35]")
rep("[[0,0,0.2,1],[-0.52,0,0.35],[0.52,0,0.2]","[[0,0,0.22,1],[-0.52,0,0.35],[0.52,0,0.28]")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
