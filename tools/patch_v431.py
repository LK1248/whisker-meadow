# v431: the jingle ball bounces off bushes, trees, flower beds, benches and furniture; one already inside rolls out
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("s:[rand(.35,.6),rand(.3,.45),rand(.35,.55)]})); W.decoObst.push([q.x,q.z,0.55,'big',0]); }",
    "s:[rand(.35,.6),rand(.3,.45),rand(.35,.55)]})); W.decoObst.push([q.x,q.z,0.75,'big',0,'bush']); }")
rep("p.z=pz+dz/d*(r+0.15); it.vel.x*=-0.6; it.vel.z*=-0.6; } } }", "p.z=pz+dz/d*(r+0.15); it.vel.x*=-0.6; it.vel.z*=-0.6; } } if(!it.moving)ballWalls(it,dt); }")
rep("function ballCall(it,by,n=3){", """function ballWalls(b,dt){ /* solid things in the meadow: bounce off, and roll out if inside */ const p=b.pos, hit=(x,z,r)=>{ const dx=p.x-x, dz=p.z-z, d=Math.hypot(dx,dz)||0.01, m=r+0.14; if(d>=m)return; const nx=dx/d, nz=dz/d, k=Math.min(m-d,dt*5), v=b.vel.x*nx+b.vel.z*nz; p.x+=nx*k; p.z+=nz*k;
    if(v<0){ b.vel.x-=1.6*v*nx; b.vel.z-=1.6*v*nz; if(v<-1&&b.jT<=0){ Snd.jingle(); b.jT=0.4; } } };
  for(const o of W.decoObst||[])hit(o[0],o[1],o[2]+(o[5]==='bush'?0.15:0));
  for(const i of items){ if(i===b||i.moving||i.kind==='nip'||(i.kind==='ball'&&i.tier===1))continue; if(i.kind==='gym'){ for(const [x,z] of trunks(i))hit(x,z,0.5); continue; } const r=itemR(i); if(r)hit(i.pos.x,i.pos.z,r); } }
function ballCall(it,by,n=3){""")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
