# v414: a carried cat swings like a pendulum when you move it (lags behind when you start, swings past when you stop,
# settles), at most about 14 degrees; the small idle sway stays, gentler
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:70])
    s = s.replace(old, new)


rep("    const sw=Math.sin(t*1.7+c.id), sw2=Math.sin(t*1.3+c.id*2);\n"
    "    rx=(kit?-1.25:-1.15)+sw2*0.07; rz=sw*0.13;",
    "    const sw=Math.sin(t*1.7+c.id), sw2=Math.sin(t*1.3+c.id*2);\n"
    "    { const p=c.g.position; let q=c.swP; if(!q)q=c.swP={x:0,z:0,vx:0,vz:0,px:p.x,pz:p.z,ux:0,uz:0}; /* pendulum: driven by how the hand moves */\n"
    "      if(dt>0&&dt<0.1){ const rvx=(p.x-q.px)/dt, rvz=(p.z-q.pz)/dt, k=Math.min(1,dt*18), ux=q.ux+(rvx-q.ux)*k, uz=q.uz+(rvz-q.uz)*k, ax=(ux-q.ux)/dt, az=(uz-q.uz)/dt; q.ux=ux; q.uz=uz;\n"
    "        const h=c.g.rotation.y, af=ax*Math.sin(h)+az*Math.cos(h), ar=ax*Math.cos(h)-az*Math.sin(h), W0=30, D=2.4, K=0.03, M=0.24;\n"
    "        q.vz+=(-W0*q.z-D*q.vz+ar*K*W0/3)*dt; q.z+=q.vz*dt; q.vx+=(-W0*q.x-D*q.vx-af*K*W0/3)*dt; q.x+=q.vx*dt;\n"
    "        if(Math.abs(q.z)>M){ q.z=Math.sign(q.z)*M; q.vz*=-0.3; } if(Math.abs(q.x)>M){ q.x=Math.sign(q.x)*M; q.vx*=-0.3; } }\n"
    "      q.px=p.x; q.pz=p.z; }\n"
    "    rx=(kit?-1.25:-1.15)+sw2*0.04+c.swP.x; rz=sw*0.06+c.swP.z;")
rep("function startCarry(c){ $('#ring').hidden=true;", "function startCarry(c){ $('#ring').hidden=true; c.swP=null;")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
