# v414 (part 2): the carry swing hinges on the level axis pointing toward the camera (the cat swings left and right
# on screen, from the scruff), driven by the hand's sideways movement on screen; it used to twist around the up axis
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:70])
    s = s.replace(old, new)


# the pendulum: one angle (q.z) about the camera-facing level axis, driven by acceleration across the view
rep("        const h=c.g.rotation.y, af=ax*Math.sin(h)+az*Math.cos(h), ar=ax*Math.cos(h)-az*Math.sin(h), W0=30, D=2.4, K=0.03, M=0.24;\n"
    "        q.vz+=(-W0*q.z-D*q.vz+ar*K*W0/3)*dt; q.z+=q.vz*dt; q.vx+=(-W0*q.x-D*q.vx-af*K*W0/3)*dt; q.x+=q.vx*dt;\n"
    "        if(Math.abs(q.z)>M){ q.z=Math.sign(q.z)*M; q.vz*=-0.3; } if(Math.abs(q.x)>M){ q.x=Math.sign(q.x)*M; q.vx*=-0.3; } }",
    "        let dx=cam.target.x-camera.position.x, dz=cam.target.z-camera.position.z; const dl=Math.hypot(dx,dz)||1; dx/=dl; dz/=dl; q.dx=dx; q.dz=dz; /* the view direction, laid flat */\n"
    "        const lat=ax*dz-az*dx, W0=30, D=2.4, K=0.01, M=0.24; /* sideways on screen */\n"
    "        q.vz+=(-W0*q.z-D*q.vz-lat*K*W0)*dt; q.z+=q.vz*dt; if(Math.abs(q.z)>M){ q.z=Math.sign(q.z)*M; q.vz*=-0.3; } }")
rep("    rx=(kit?-1.25:-1.15)+sw2*0.04+c.swP.x; rz=sw*0.06+c.swP.z;", "    rx=(kit?-1.25:-1.15)+sw2*0.04; rz=sw*0.06;")

# apply it on top of the eased body pose, hinged at the scruff; take it off again before the next frame's easing
rep("  c.core.rotation.x=gal?rx:lerp(c.core.rotation.x,rx,k); c.core.rotation.z=lerp(c.core.rotation.z,rz,Math.min(1,dt*(c.carried?14:5)));",
    "  if(c.swB){ c.core.rotation.copy(c.swB.r); c.core.position.x=c.swB.p.x; c.core.position.z=c.swB.p.z; c.core.position.y+=c.swB.p.y-c.swB.y1; if(!c.carried)c.swB=null; } /* the swing from last frame comes off first */\n"
    "  c.core.rotation.x=gal?rx:lerp(c.core.rotation.x,rx,k); c.core.rotation.z=lerp(c.core.rotation.z,rz,Math.min(1,dt*(c.carried?14:5)));\n"
    "  if(c.carried&&c.swP&&c.swP.dx!=null){ const B=c.swB||(c.swB={r:new THREE.Euler(),p:new THREE.Vector3(),y1:0}); B.r.copy(c.core.rotation); B.p.copy(c.core.position);\n"
    "    const h=c.g.rotation.y, ax=new THREE.Vector3(c.swP.dx*Math.cos(h)-c.swP.dz*Math.sin(h),0,c.swP.dx*Math.sin(h)+c.swP.dz*Math.cos(h)).normalize(), qq=new THREE.Quaternion().setFromAxisAngle(ax,c.swP.z);\n"
    "    const sp=new THREE.Vector3(0,0.05,0.42).applyEuler(c.core.rotation), sp2=sp.clone().applyQuaternion(qq); /* the scruff stays put: the hinge */\n"
    "    c.core.quaternion.premultiply(qq); c.core.position.sub(sp2.sub(sp)); B.y1=c.core.position.y; }")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
