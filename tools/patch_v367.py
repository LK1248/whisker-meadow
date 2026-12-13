"""v367: picked-up cats stay upright but are held with no hands shown, chest patch tucked in so it does not cover the face, chin up; frantic petting wears love down a little at a time"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("if(c.carried){ carryHands[0].position.copy(c.core.localToWorld(new V3(0,0.3,0.3))); carryHands[0].visible=true; carryHands[0].rotation.set(0,c.heading,0); carryHands[1].visible=false; }",
  "{ const ch=c.chestM||(c.chestM=c.core.children.find(o=>o.isMesh&&o.position.z>0.38&&Math.abs(o.position.y)<0.12)); if(ch){ if(!ch.userData.s0)ch.userData.s0=ch.scale.clone(); const k=c.carried?0.62:1; ch.scale.copy(ch.userData.s0).multiplyScalar(k); ch.position.z=c.carried?0.34:0.42; } } /* held upright: no hands shown; the chest patch tucks in so it doesn't cover the face */")
open(p,'w',encoding='utf-8').write(s); print('patched v367')
s=open(p,encoding='utf-8').read()
rep("rx=(kit?-1.25:-1.15)+sw2*0.07; rz=sw*0.13; hx=0.55;","rx=(kit?-1.25:-1.15)+sw2*0.07; rz=sw*0.13; hx=-0.2; /* chin up, so the face clears the chest ruff */")
rep("if(c.fastM>0.8&&now>(c.hgT||0)){ c.hgT=now+1.1;","if(c.fastM>0.8&&now>(c.hgT||0)){ c.hgT=now+1.1; c.s.aff=Math.max(0,c.s.aff-(c.fastM>2.6?1.0:0.5)); /* frantic petting wears love down, a little at a time */")
open(p,'w',encoding='utf-8').write(s); print('frantic love loss')
