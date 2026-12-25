import io,re
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("sg=(-bz*mx+bx*mz)>=0?1:-1, tx=-bz*sg","sg=jamSide(c,-bz*mx+bx*mz), tx=-bz*sg")
rep("sg=(-nz*mx+nx*mz)*sd>=0?1:-1, tx=-nz*sg","sg=jamSide(mv,(-nz*mx+nx*mz)*sd)*sd, tx=-nz*sg")
rep("function spinePush(","/* which way round a stuck cat slides: chosen once, kept until it's free, so it never dithers */\nfunction jamSide(c,lat){ if(W.time-(c.jamT??-9)>0.5)c.jamS=Math.abs(lat)>0.4?Math.sign(lat):c.id%2?1:-1; c.jamT=W.time; return c.jamS; }\nfunction spinePush(")
rep("nx/=L; nz/=L; if(iter>7){","nx/=L; nz/=L; if(passing(a)&&passing(b)&&!kiss&&Math.abs(a.g.position.z+LV().half)<1.2){ const dz=b.g.position.z-a.g.position.z; nx*=0.2; nz=(Math.abs(dz)>0.02?Math.sign(dz):a.id>b.id?1:-1); } /* single file through the gate */ else if(iter>7){")
rep("else if(p.z<-h+0.45)p.x=clamp(p.x,g-0.35,g+0.35);","else { const m=0.3+Math.max(0,p.z+h-0.1)*0.9; p.x=clamp(p.x,g-m,g+m); }")
rep("c.hOff=[clamp(dx*sh+dz*ch,-0.2,0.8*c.g.scale.x),","{ const f=clamp(dx*sh+dz*ch,-0.2,0.8*c.g.scale.x); c.hF=Math.max(f,(c.hF??f)-(c.lastDt||0.016)*(c.speed>1.5?0.5:3)); } /* a galloping head swings: keep its longest reach for a moment */ c.hOff=[c.hF,")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
