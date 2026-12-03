"""v219: petting-lesson cards.
- The hand is turned 90 degrees: it lies across the back with the fingers pointing away from the viewer (over the spine).
- Both cards stroke the whole length, head to rump. The gentle stroke is 30% slower (2.47 s on the fur, was 1.9 s);
  the rushed one is a full-length stroke 30% faster than the old scrub's hand speed (0.44 s per pass).
- A gamified progress bar under each story fills in time with the hand on the fur (striped, glowing, shimmering; green
  and calm on the right, red-orange and frantic on the left), flashes as each stroke completes, then resets."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# hand across the back, fingers away from the viewer; palm sits on the near shoulder of the back
rep("z=lerp(z0,z1,u), x=0.1, y=demoH(k,x,z), e=0.012,", "z=lerp(z0,z1,u), x=0.16, y=demoH(k,x,z), e=0.012,")
rep("demoPlaceHand(D,pos,up,new THREE.Vector3(0.5,-dz,1),0.32+press*2-lift*0.4,clamp(1-lift/0.07,0,1)); }",
    "demoPlaceHand(D,pos,up,new THREE.Vector3(-1,0,0),0.32+press*2-lift*0.4,clamp(1-lift/0.07,0,1)); D.lu=u; }")

# new stories
a = s.index("const DG_T=14.5, DB_T=6.4;")
b = s.index("function demoShow(){")
JS = r"""const DG_ON=2.47, DG_BK=0.78, DG_PER=DG_ON+DG_BK, DG_S0=0.6, DG_R0=DG_S0+3*DG_PER, DG_T=DG_R0+6.2;
const DB_ON=0.44, DB_BK=0.2, DB_PER=DB_ON+DB_BK, DB_T=6.4;
function demoFlash(t,t0){ const x=t-t0; return x<0||x>1.15?0:x<0.12?x/0.12:x<0.85?1:1-(x-0.85)/0.3; }
// progress bar state: fill follows the hand on the fur, holds full and flashes at the end of a stroke, then resets
function demoBar(D,onT,bkT,ph,u){ if(ph<onT){ D.prog=u; D.pa=1; D.pk=0; } else { const r=(ph-onT)/bkT; D.prog=1; D.pk=Math.max(0,1-r*2); D.pa=r<0.6?1:1-(r-0.6)/0.4; } }
function demoGood(D,dt){ const k=D.k, t=D.t=(D.t+dt)%DG_T; demoReset(D); D.pa=0; D.pk=0;
  // three slow strokes from the head all the way to the rump, then back through the air
  const R0=DG_R0, roll=dSeg(t,R0,R0+1.1)*(1-dSeg(t,R0+4.9,R0+5.9)), calm=dSeg(t,1,7);
  if(t<R0){ const tt=t-DG_S0, ph=tt<0?-1:(tt%DG_PER), n=Math.floor(Math.max(0,tt)/DG_PER);
    if(tt<0){ demoStrokeAt(D,0,0.5*(1-dSeg(t,0,DG_S0))+0.06,0); }
    else if(n>=3){ demoStrokeAt(D,1,0.12,0); }
    else if(ph<DG_ON){ const q=ph/DG_ON, u=dS(q)*0.85+q*0.15, press=0.022*Math.sin(Math.PI*q); demoStrokeAt(D,u,Math.max(0,0.05-ph*0.2),press); demoBar(D,DG_ON,DG_BK,ph,u);
      k.head.rotation.x=-0.28*Math.max(0,1-u*3)*(0.6+0.4*calm); k.core.position.y+=0.018*Math.sin(Math.PI*u); }
    else { const r=(ph-DG_ON)/DG_BK, e=dS(r); demoStrokeAt(D,1-e,0.06+Math.sin(Math.PI*r)*0.22,0); demoBar(D,DG_ON,DG_BK,ph,1); }
    k.eyes.forEach(e=>e.scale.y=1-0.68*calm); demoTail(k,t,0.2+0.08*calm,false); k.core.scale.setScalar(1+0.006*Math.sin(t*22)*calm); }
  else { // roll onto the side, belly to the viewer, then a slow belly rub
    k.core.rotation.z=1.75*roll; k.core.position.y=lerp(0.46,0.38,roll); k.head.rotation.z=-1.05*roll; k.head.rotation.y=0.35*roll; k.head.rotation.x=0.15*roll;
    const st=0.5-0.5*Math.cos(t*2.1); k.legs.forEach((L,i)=>{ const f=i<2; L.rotation.x=lerp(0,f?-1.0-0.35*st:0.95+0.3*st,roll); L.position.z=k.leg0[i].z+(f?0.08:-0.06)*roll; });
    k.eyes.forEach(e=>e.scale.y=lerp(0.32,0.18,roll)); demoTail(k,t,0.03,false,0.4*roll); D.sh.scale.set(lerp(1.25,1.6,roll),1.9,1); D.sh.position.x=-0.12*roll;
    const rub=dSeg(t,R0+1.3,R0+1.8)*(1-dSeg(t,R0+4.3,R0+4.8)), a=t*4.2, hp=new THREE.Vector3(0.02+0.05*Math.cos(a),-0.385-0.6*(1-rub),0.02+0.1*Math.sin(a*0.5)+0.05*Math.sin(a));
    demoPlaceHand(D,hp,new THREE.Vector3(0,-1,0),new THREE.Vector3(0.2,0,1),0.28,rub);
    D.fxT-=dt; if(rub>0.6&&D.fxT<=0){ D.fxT=0.42; demoHeart(D,k.core.localToWorld(new THREE.Vector3(0,-0.3,0.05))); }
    k.core.scale.setScalar(1+0.008*Math.sin(t*22)); }
  // purr bubble over the head while it relaxes
  if(!D.purr){ D.purr=new THREE.Sprite(new THREE.SpriteMaterial({map:iconTexture('purr'),transparent:true,depthWrite:false})); D.purr.scale.setScalar(0.38); D.sc.add(D.purr); }
  const po=dSeg(t,3,3.6)*(1-dSeg(t,R0+4.5,R0+5.1)); D.purr.material.opacity=po; D.purr.visible=po>0.01; D.purr.position.set(0.1,1.42+0.03*Math.sin(t*3)-0.25*roll,0.55-0.3*roll);
  D.x=Math.max(demoFlash(t,DG_S0+DG_ON+0.1),demoFlash(t,DG_S0+2*DG_PER+DG_ON+0.1),demoFlash(t,R0+3));
  demoFx(D,dt); D.veil=dSeg(t,DG_T-0.6,DG_T)+(1-dSeg(t,0,0.4)); }
function demoBad(D,dt){ const k=D.k, t=D.t=(D.t+dt)%DB_T; demoReset(D); D.x=0; D.scr=0; D.pa=0; D.pk=0;
  const ang=dSeg(t,0.9,2.0), swipe=t>=3.0&&t<3.5, run=dSeg(t,3.5,4.8);
  k.core.position.y=0.46-0.05*ang*(1-run); k.ears.forEach((e,i)=>{ const sx=i?1:-1; e.rotation.z=sx*(0.35+0.95*ang)*(1-run*0.5); e.rotation.x=0.55*ang; });
  k.eyes.forEach(e=>{ e.scale.y=1+0.12*ang; e.scale.x=1-0.15*ang; }); k.head.rotation.y=0.9*dSeg(t,1.8,2.6)*(1-run); k.head.rotation.x=0.12*ang;
  demoTail(k,t,0.06,ang>0.3&&run<1);
  // rushed: full-length passes, head to rump, over and over
  if(t<0.4){ demoStrokeAt(D,0,0.5*(1-dSeg(t,0,0.4))+0.05,0); }
  else if(t<3.05){ const ph=(t-0.4)%DB_PER;
    if(ph<DB_ON){ const u=ph/DB_ON; demoStrokeAt(D,u,0,0.03); demoBar(D,DB_ON,DB_BK,ph,u); }
    else { const r=(ph-DB_ON)/DB_BK; demoStrokeAt(D,1-dS(r),0.03+Math.sin(Math.PI*r)*0.1,0); demoBar(D,DB_ON,DB_BK,ph,1); } }
  else { const r=dSeg(t,3.05,3.45); demoStrokeAt(D,D.lu0??0.5,0.05+0.9*r,0); D.h.position.z-=0.4*r; D.h.position.x+=0.35*r; D.pa=Math.max(0,1-r*2); D.prog=1; }
  if(t<3.05)D.lu0=D.lu;
  if(swipe||t>=2.85&&t<3.6){ const sw=Math.sin(Math.PI*clamp((t-2.85)/0.6,0,1)); k.legs[0].rotation.x=-2.1*sw; k.legs[0].rotation.z=0.65*sw; k.head.rotation.x=-0.1; }
  D.scr=dSeg(t,3.0,3.1)*(1-dSeg(t,3.5,3.8));
  if(run>0){ k.g.rotation.y=-1.7*dSeg(t,3.5,3.9); const go=Math.max(0,t-3.8)*3.4; k.g.position.set(-Math.sin(1.7)*go,0.06*Math.abs(Math.sin(t*16))*(go>0?1:0),-Math.cos(1.7)*go*0.3);
    if(go>0)k.legs.forEach((L,i)=>{ L.rotation.x=Math.sin(t*17+(i<2?0:Math.PI)+(i%2)*0.5)*0.9; }); D.sh.position.copy(k.g.position).setY(0.005); D.sh.rotation.z=-1.7*dSeg(t,3.5,3.9); D.sh.material.opacity=1-dSeg(t,4.3,4.9); }
  else D.sh.rotation.z=0;
  D.x=demoFlash(t,3.05);
  D.veil=dSeg(t,DB_T-0.45,DB_T)+(1-dSeg(t,0,0.35)); }
"""
s = s[:a] + JS + s[b:]

# bars in the cards
rep("d.innerHTML=`<div class=\"dp bad\"><canvas></canvas><div class=\"ov scr\">${DEMO_SCR}</div><div class=\"veil\"></div>",
    "d.innerHTML=`<div class=\"dp bad\"><canvas></canvas><div class=\"ov scr\">${DEMO_SCR}</div><div class=\"pb\"><i></i></div><div class=\"veil\"></div>")
rep("+`<div class=\"dp good\"><canvas></canvas><div class=\"veil\"></div>",
    "+`<div class=\"dp good\"><canvas></canvas><div class=\"pb\"><i></i></div><div class=\"veil\"></div>")
rep("    if(D.kind==='bad')D.el.querySelector('.scr').style.opacity=(D.scr||0).toFixed(2); } }",
    "    { const pb=D.el.querySelector('.pb'); if(pb){ pb.style.opacity=clamp(D.pa||0,0,1).toFixed(2); const i=pb.firstChild, pk=D.pk||0; i.style.width=(clamp(D.prog||0,0,1)*100).toFixed(1)+'%'; i.style.filter=pk>0?`brightness(${(1+0.6*pk).toFixed(2)}) saturate(${(1+0.5*pk).toFixed(2)})`:''; pb.style.transform=pk>0?`scale(${(1+0.06*pk).toFixed(3)})`:''; } }\n"
    "    if(D.kind==='bad')D.el.querySelector('.scr').style.opacity=(D.scr||0).toFixed(2); } }")
rep("#demo .ov{position:absolute;inset:0;opacity:0;z-index:1}",
    "#demo .pb{position:absolute;left:9%;right:9%;bottom:10px;height:14px;border-radius:10px;background:rgba(74,52,38,.16);box-shadow:inset 0 2px 3px rgba(0,0,0,.22),0 1px 0 rgba(255,255,255,.8);overflow:hidden;opacity:0;z-index:1}"
    "#demo .pb i{position:absolute;left:0;top:0;bottom:0;width:0;border-radius:10px;"
    "background:linear-gradient(rgba(255,255,255,.55),rgba(255,255,255,0) 55%),repeating-linear-gradient(-45deg,rgba(255,255,255,.3) 0 6px,rgba(255,255,255,0) 6px 12px),linear-gradient(90deg,#b6ec7a,#4fbf4a);"
    "background-size:100% 100%,17px 17px,100% 100%;animation:pbS .7s linear infinite;box-shadow:0 0 10px rgba(120,220,90,.9)}"
    "#demo .pb i:after{content:'';position:absolute;right:0;top:0;bottom:0;width:18px;border-radius:10px;background:radial-gradient(circle at 70% 50%,#fff 0 25%,rgba(255,255,255,0) 70%)}"
    "#demo .bad .pb i{background:linear-gradient(rgba(255,255,255,.5),rgba(255,255,255,0) 55%),repeating-linear-gradient(-45deg,rgba(255,255,255,.3) 0 6px,rgba(255,255,255,0) 6px 12px),linear-gradient(90deg,#ffc06b,#e8453c);"
    "background-size:100% 100%,17px 17px,100% 100%;animation-duration:.22s;box-shadow:0 0 10px rgba(255,110,70,.9)}"
    "@keyframes pbS{to{background-position:0 0,17px 0,0 0}}"
    "#demo .ov{position:absolute;inset:0;opacity:0;z-index:1}")
open(P, 'w', encoding='utf-8').write(s)
print('v219 applied')
