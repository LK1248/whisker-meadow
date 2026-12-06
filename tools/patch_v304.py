"""v304: boop card - a gentle boop instead of a poke. The hand drifts in slowly and slows to a hover just above the nose,
finger tilted a little upward; the fingertip taps down onto the top of the nose, lifts, and the hand eases back a little."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("  const ap=clamp((ph-1.55)/(touch-1.55),0,1), hit0=ph-touch; /* speeds up into the nose, then jumps back the instant it touches */\n"
    "  const off=hit0<0?0.5*Math.cos(ap*Math.PI/2):hit0<0.16?0.1*(1-(1-hit0/0.16)*(1-hit0/0.16)):hit0<0.75?0.1:0.1+0.4*dSeg(ph,touch+0.75,3.45);\n"
    "  const pos=nose.clone().addScaledVector(dir,BD_TIP+off); pos.y+=0.24*Math.max(0,off-0.1);\n",
    "  /* drift in and slow to a hover just above the nose; the fingertip taps down onto it and lifts; ease back a little; leave */\n"
    "  const ap=dSeg(ph,1.55,2.2), in0=1-(1-ap)*(1-ap)*(1-ap), dn=ph<2.2?0:ph<touch?Math.pow((ph-2.2)/(touch-2.2),2):1-dSeg(ph,touch,touch+0.14);\n"
    "  const back=0.07*dSeg(ph,touch+0.1,touch+0.45)+0.45*dSeg(ph,3.05,3.45), off=0.45*(1-in0)+back;\n"
    "  const top=nose.clone().add(new THREE.Vector3(0,BD_TOP,0)).addScaledVector(dir,0.012); /* fingertip pad on the top of the nose */\n"
    "  const tipP=top.addScaledVector(dir,off+0.03*(1-dn)); tipP.y+=(ph<touch?0.035:0.02)*(1-dn)+0.06*off; /* hovers ~3 cm up, dips onto it, lifts a little less */\n"
    "  const fwd=dir.clone().negate().add(new THREE.Vector3(0,BD_UP*(1-0.5*dn),0)).normalize(); /* finger tilted a little upward; tips down for the tap */\n"
    "  const pos=tipP.clone().addScaledVector(fwd,-BD_TIP);\n")
rep("demoPlaceHand(D,pos,new THREE.Vector3(0.15,1,0.05),dir.clone().negate(),0.3,0); /* palm down, pointing at the nose */",
    "const up=new THREE.Vector3(0.15,1,0.05); up.addScaledVector(fwd,-up.dot(fwd)).normalize(); demoPlaceHand(D,pos,up,fwd,0.3,0); /* palm down, finger angled up toward the nose */")
rep("h.fingers.forEach((f,i)=>{ const pt=i===1; f.rotation.x=pt?-0.05:1.55; f.j.rotation.x=pt?0.05:1.45; }); h.thumb.rotation.x=0.9; }",
    "h.fingers.forEach((f,i)=>{ const pt=i===1; f.rotation.x=pt?-0.05:1.55; f.j.rotation.x=pt?0.05:1.45; }); h.thumb.rotation.x=0.9;\n"
    "    h.updateMatrixWorld(true); if(!D.pad){ const v=new THREE.Vector3(), inv=new THREE.Matrix4().copy(h.matrixWorld).invert(); let bs=-9; /* the underside of the fingertip, in the hand's own frame */\n"
    "      h.fingers[1].traverse(o=>{ if(o.isMesh){ const P=o.geometry.attributes.position; for(let i=0;i<P.count;i++){ v.fromBufferAttribute(P,i).applyMatrix4(o.matrixWorld).applyMatrix4(inv); const sc=v.z-0.6*v.y; if(sc>bs){ bs=sc; D.pad=v.clone(); } } } }); }\n"
    "    h.position.copy(tipP).sub(D.pad.clone().multiply(h.scale).applyQuaternion(h.quaternion)); } /* that pad goes exactly where the tip should be */")
rep("BD_NOSE=[0,-0.035,0.268];", "BD_NOSE=[0,-0.035,0.268], BD_TOP=0.03, BD_UP=0.3;")
s = s.replace("window.__wm={", "window.__wm={setBD2:(a,b,c)=>{ BD_TOP=a; BD_UP=b; if(c)BD_TIP=c; },", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v304 applied')
