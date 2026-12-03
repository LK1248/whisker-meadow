"""v214: the first petting lesson's two demo cards are live 3D scenes.
- Each card renders a real 3D cat built like the lesson's cat, lit like the game, and a 3D hand (palm, jointed
  fingers, thumb, sleeved forearm). The hand rides the cat's actual body: it follows the curve of head, neck and back,
  presses in a little mid-stroke, lifts off at the tail and comes back through the air.
- Gentle card (right, green check): three slow strokes; the cat's eyes close, it leans its head up into the hand,
  the tail curls up and a purr bubble shows; then it rolls onto its side and the hand rubs its belly in slow circles
  while hearts rise.
- Rushed card (left, red X): the hand rubs fast back and forth; the cat crouches, ears go flat, the tail lashes, it
  turns and swipes at the hand (scratch marks flash), the hand jerks away, the cat runs off and a big X flashes.
- Cards are larger (up to 300 px wide each, side by side under the top bar); the heart sits below them with no
  background."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- CSS: replace the v213 demo block ----
a = s.index("#demo{position:fixed;inset:0;pointer-events:none;z-index:6;transition:opacity .8s}")
m = "@keyframes dbX{"
b = s.index("}}", s.index(m)) + 2
s = s[:a] + (
    "#demo{position:fixed;inset:0;pointer-events:none;z-index:6;transition:opacity .8s}"
    "#demo .dp{position:absolute;top:calc(62px + env(safe-area-inset-top,0px));width:min(300px,46vw);aspect-ratio:4/3;border-radius:22px;overflow:hidden;"
    "background:radial-gradient(120% 95% at 50% 18%,#fffdf8 0%,#f7ead8 70%,#efdcc2 100%);box-shadow:0 10px 26px rgba(30,20,45,.38),inset 0 0 0 3px rgba(255,255,255,.7)}"
    "#demo .bad{right:calc(50% + 5px)}#demo .good{left:calc(50% + 5px)}"
    "#demo .dp canvas{position:absolute;inset:0;width:100%;height:100%;display:block}"
    "#demo .badge{position:absolute;right:10px;top:10px;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;box-shadow:0 2px 6px rgba(0,0,0,.25);z-index:2}"
    "#demo .good .badge{background:#5fb35a}#demo .bad .badge{background:#e2574c}#demo .badge svg{width:20px;height:20px}"
    "#demo .ov{position:absolute;inset:0;opacity:0;z-index:1}#demo .ov svg{width:100%;height:100%;display:block}"
    "#demo .veil{position:absolute;inset:0;opacity:0;z-index:1;background:radial-gradient(120% 95% at 50% 18%,#fffdf8 0%,#f7ead8 70%,#efdcc2 100%)}"
    "body.demoOn #pips{top:calc(76px + min(300px,46vw)*.75 + env(safe-area-inset-top,0px))}"
) + s[b:]
rep("#pips>svg.big{width:50px;height:50px;", "#pips>svg.big{width:54px;height:54px;")

# ---- JS: replace the SVG demo with the 3D one ----
a = s.index("// first petting lesson: two wordless picture stories above the cat (gentle = right, rushed = left)")
b = s.index("const intro={c:null,t:0,g0:0};")
JS = r"""// first petting lesson: two wordless 3D stories above the cat (rushed = left, gentle = right)
const DEMO_OK='<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const DEMO_NO='<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/></svg>';
const DEMO_X='<svg viewBox="0 0 100 75"><path d="M28 12L72 63M72 12L28 63" stroke="#e2574c" stroke-width="10" stroke-linecap="round" fill="none" opacity=".92"/></svg>';
const DEMO_SCR='<svg viewBox="0 0 100 75"><g stroke="#d81e3a" stroke-width="2.6" stroke-linecap="round" fill="none"><path d="M44 10 L62 34"/><path d="M50 7 L68 31"/><path d="M56 5 L74 28"/></g></svg>';
const DM={ren:null,cards:[],shadowTex:null};
const dS=x=>x*x*(3-2*x), dSeg=(t,a,b)=>dS(clamp((t-a)/(b-a),0,1));
function demoHand(){ const g=new THREE.Group(), sk=M(0xe9b08a), sk2=M(0xf2cdb8), sl=M(0x5fb0d6), cuff=M(0xf4f0e8);
  const add=(p,geo,mat,pos,sc,rot)=>{ const m=new THREE.Mesh(geo,mat); m.position.set(...pos); m.scale.set(...sc); if(rot)m.rotation.set(...rot); p.add(m); return m; };
  add(g,G.sph,sk,[0,0.012,0.0],[0.125,0.05,0.14]); add(g,G.sph,sk,[0,0.02,-0.075],[0.105,0.048,0.085]); /* palm + heel */
  g.fingers=[]; [[-0.078,0.88,0.15],[-0.027,1.0,0.17],[0.025,0.97,0.17],[0.074,0.8,0.15]].forEach(([x,len,z])=>{ const f=new THREE.Group(); f.position.set(x,0.012,z-0.035); g.add(f);
    add(f,G.sph,sk,[0,0,0.045*len],[0.027,0.025,0.06*len]); const j=new THREE.Group(); j.position.set(0,0,0.095*len); f.add(j); add(j,G.sph,sk,[0,0,0.038*len],[0.024,0.022,0.05*len]); add(j,G.sph,sk2,[0,0.012,0.07*len],[0.012,0.006,0.014]);
    f.j=j; g.fingers.push(f); });
  const th=new THREE.Group(); th.position.set(0.105,0.012,-0.05); th.rotation.set(0,0.75,0); g.add(th); add(th,G.sph,sk,[0,0,0.05],[0.032,0.03,0.07]); g.thumb=th;
  const arm=new THREE.Group(); arm.position.set(0,0.03,-0.13); g.add(arm); g.arm=arm;
  add(arm,G.cyl,sk,[0,0,-0.07],[0.07,0.16,0.06],[Math.PI/2,0,0]); add(arm,G.cyl,cuff,[0,0,-0.16],[0.088,0.05,0.078],[Math.PI/2,0,0]); add(arm,G.cyl,sl,[0,0,-0.95],[0.09,1.6,0.08],[Math.PI/2,0,0]);
  g.scale.setScalar(1.3); g.traverse(o=>{ if(o.isMesh)o.castShadow=false; }); return g; }
function demoCatMesh(src){ const k={coat:src.coat,age:1}; buildCatMesh(k); k.icon.visible=false; k.glow.material=k.glow.material.clone(); k.glow.material.opacity=0; k.g.remove(k.glow);
  k.len=k.bodyM.scale.z/0.58; k.head0=k.head.position.clone(); k.leg0=k.legs.map(L=>L.position.clone()); k.legS=k.legs.map(L=>L.scale.y); return k; }
function demoShadow(){ if(!DM.shadowTex){ const c=document.createElement('canvas'); c.width=c.height=64; const x=c.getContext('2d'), gr=x.createRadialGradient(32,32,2,32,32,31); gr.addColorStop(0,'rgba(90,60,40,.42)'); gr.addColorStop(1,'rgba(90,60,40,0)'); x.fillStyle=gr; x.fillRect(0,0,64,64); DM.shadowTex=new THREE.CanvasTexture(c); }
  const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:DM.shadowTex,transparent:true,depthWrite:false})); m.rotation.x=-Math.PI/2; m.position.y=0.005; m.scale.set(1.25,1.9,1); return m; }
function demoScene(kind,src){ const sc=new THREE.Scene(); sc.add(new THREE.HemisphereLight(0xfff4e6,0xb08d6a,0.5)); const d=new THREE.DirectionalLight(0xffe2bd,0.8); d.position.set(2.6,4,2.4); sc.add(d);
  const k=demoCatMesh(src); sc.add(k.g); const sh=demoShadow(); sc.add(sh); const h=demoHand(); k.core.add(h);
  const cam=new THREE.PerspectiveCamera(33,4/3,0.1,50); cam.position.set(2.75,1.55,1.05); cam.lookAt(0,0.42,-0.06);
  return {kind,sc,k,h,sh,cam,t:0,fx:[],fxT:0,purr:null}; }
// the cat's top surface (core space): body and head ellipsoids blended, so the hand follows head, neck and back
function demoTop(k,z){ const rz=0.58*k.len, bz=clamp(z/rz,-1,1), yb=0.33*Math.sqrt(Math.max(0,1-bz*bz)), hz=(z-k.head0.z)/0.27, yh=Math.abs(hz)<1?k.head0.y+0.27*Math.sqrt(1-hz*hz):-1, kk=0.07, hh=clamp(0.5+0.5*(yh-yb)/kk,0,1); return lerp(yb,yh,hh)+kk*hh*(1-hh); }
const DV=[new THREE.Vector3(),new THREE.Vector3(),new THREE.Vector3(),new THREE.Vector3()], DMx=new THREE.Matrix4();
function demoPlaceHand(D,pos,up,fwd,curl){ const h=D.h, u=DV[0].copy(up).normalize(), f=DV[1].copy(fwd).addScaledVector(u,-fwd.dot(u)).normalize(), r=DV[2].crossVectors(u,f);
  DMx.makeBasis(r,u,f); h.quaternion.setFromRotationMatrix(DMx); h.position.copy(pos); for(const fg of h.fingers){ fg.rotation.x=curl; fg.j.rotation.x=curl*0.9; } h.thumb.rotation.x=curl*0.6;
  /* the wrist bends: the forearm always reaches back toward the person's shoulder, whatever the palm is doing */
  D.k.core.updateMatrixWorld(true); const d=D.k.core.worldToLocal(DV[3].copy(DSH)).sub(pos).normalize().applyQuaternion(DQ.copy(h.quaternion).invert()); h.arm.quaternion.setFromUnitVectors(DZ,d); }
const DSH=new THREE.Vector3(1.15,1.85,-0.45) /* world space, up and toward the viewer */, DZ=new THREE.Vector3(0,0,-1), DQ=new THREE.Quaternion();
// stroke along the back: u 0 = top of the head, 1 = base of the tail; lift raises the hand off the fur
function demoStrokeAt(D,u,lift,press){ const k=D.k, z0=k.head0.z+0.05, z1=-0.42*k.len, z=lerp(z0,z1,u), y=demoTop(k,z), e=0.01, dy=0.6*clamp((demoTop(k,z-e)-demoTop(k,z+e))/(2*e),-1.6,1.6);
  const up=DV[3].set(0,1,dy).normalize(), pos=new THREE.Vector3(0.02,y,z).addScaledVector(up,0.062+lift-press);
  demoPlaceHand(D,pos,up,new THREE.Vector3(0,dy,-1),0.32+press*2-lift*0.4); }
function demoTail(k,t,curl,lash,sway){ let p=new THREE.Vector3(), pitch=-0.35, yaw=0; for(let i=0;i<k.tail.length;i++){ pitch+=curl; yaw=Math.sin(t*(lash?15:1.3)-i*0.45)*(lash?0.28:0.06)*(i/8)+(sway||0)*i/8;
  const cp=Math.cos(pitch); p.add(new THREE.Vector3(Math.sin(yaw)*cp,Math.sin(pitch),-Math.cos(yaw)*cp).multiplyScalar(0.07)); k.tail[i].position.copy(p); } }
function demoReset(D){ const k=D.k; k.g.position.set(0,0,0); k.g.rotation.set(0,0,0); k.g.visible=true; k.core.position.set(0,0.46,0); k.core.rotation.set(0,0,0); k.core.scale.setScalar(1);
  k.head.position.copy(k.head0); k.head.rotation.set(0,0,0); k.legs.forEach((L,i)=>{ L.position.copy(k.leg0[i]); L.rotation.set(0,0,0); L.scale.y=k.legS[i]; });
  k.ears.forEach((e,i)=>{ e.rotation.set(0,0,i?0.35:-0.35); }); k.eyes.forEach(e=>e.scale.set(1,1,1)); D.sh.position.set(0,0.005,0); D.sh.scale.set(1.25,1.9,1); D.sh.material.opacity=1; }
function demoHeart(D,pos){ const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:iconTexture('h'),transparent:true,depthWrite:false})); sp.position.copy(pos); sp.scale.setScalar(0.16); D.sc.add(sp); D.fx.push({sp,life:1.6,vx:rand(-0.12,0.12)}); }
function demoFx(D,dt){ for(let i=D.fx.length-1;i>=0;i--){ const f=D.fx[i]; f.life-=dt; f.sp.position.y+=dt*0.42; f.sp.position.x+=f.vx*dt; f.sp.material.opacity=clamp(f.life/1.6*1.6,0,1); f.sp.scale.setScalar(0.16+0.06*(1-f.life/1.6)); if(f.life<=0){ D.sc.remove(f.sp); f.sp.material.dispose(); D.fx.splice(i,1); } } }
const DG_T=14.5, DB_T=6.4;
function demoGood(D,dt){ const k=D.k, t=D.t=(D.t+dt)%DG_T; demoReset(D);
  // 0.6-8.1 s: three slow strokes, 1.9 s on the fur and 0.6 s back through the air
  const roll=dSeg(t,8.3,9.4)*(1-dSeg(t,13.2,14.2)), calm=dSeg(t,1,6);
  if(t<8.3){ const tt=t-0.6, per=2.5, ph=tt<0?-1:(tt%per), n=Math.floor(Math.max(0,tt)/per);
    if(tt<0){ demoStrokeAt(D,0,0.5*(1-dSeg(t,0,0.6))+0.06,0); }
    else if(n>=3){ demoStrokeAt(D,1,0.12+0.5*dSeg(t,8.1,8.6),0); }
    else if(ph<1.9){ const u=dS(ph/1.9)*0.9+ph/1.9*0.1, press=0.022*Math.sin(Math.PI*ph/1.9); demoStrokeAt(D,u*0.98,Math.max(0,0.05-ph*0.25),press);
      k.head.rotation.x=-0.28*Math.max(0,1-u*3)*(0.6+0.4*calm); k.core.position.y+=0.018*Math.sin(Math.PI*u); }
    else { const r=(ph-1.9)/0.6, e=dS(r); demoStrokeAt(D,1-e,0.06+Math.sin(Math.PI*r)*0.22,0); }
    k.eyes.forEach(e=>e.scale.y=1-0.68*calm); demoTail(k,t,0.2+0.08*calm,false); k.core.scale.setScalar(1+0.006*Math.sin(t*22)*calm); }
  else { // roll onto the side, belly to the viewer, then a slow belly rub
    k.core.rotation.z=1.75*roll; k.core.position.y=lerp(0.46,0.38,roll); k.head.rotation.z=-1.05*roll; k.head.rotation.y=0.35*roll; k.head.rotation.x=0.15*roll;
    const st=0.5-0.5*Math.cos(t*2.1); k.legs.forEach((L,i)=>{ const f=i<2; L.rotation.x=lerp(0,f?-1.0-0.35*st:0.95+0.3*st,roll); L.position.z=k.leg0[i].z+(f?0.08:-0.06)*roll; });
    k.eyes.forEach(e=>e.scale.y=lerp(0.32,0.18,roll)); demoTail(k,t,0.03,false,0.4*roll); D.sh.scale.set(lerp(1.25,1.6,roll),1.9,1); D.sh.position.x=-0.12*roll;
    const rub=dSeg(t,9.6,10.1)*(1-dSeg(t,12.6,13.1)), a=t*4.2, hp=new THREE.Vector3(0.02+0.05*Math.cos(a),-0.385-0.6*(1-rub),0.02+0.1*Math.sin(a*0.5)+0.05*Math.sin(a));
    demoPlaceHand(D,hp,new THREE.Vector3(0,-1,0),new THREE.Vector3(0.2,0,1),0.28);
    D.fxT-=dt; if(rub>0.6&&D.fxT<=0){ D.fxT=0.42; demoHeart(D,k.core.localToWorld(new THREE.Vector3(0,-0.3,0.05))); }
    k.core.scale.setScalar(1+0.008*Math.sin(t*22)); }
  // purr bubble over the head while it relaxes
  if(!D.purr){ D.purr=new THREE.Sprite(new THREE.SpriteMaterial({map:iconTexture('purr'),transparent:true,depthWrite:false})); D.purr.scale.setScalar(0.38); D.sc.add(D.purr); }
  const po=dSeg(t,3,3.6)*(1-dSeg(t,12.8,13.4)); D.purr.material.opacity=po; D.purr.visible=po>0.01; D.purr.position.set(0.1,1.42+0.03*Math.sin(t*3)-0.25*roll,0.55-0.3*roll);
  demoFx(D,dt); D.veil=dSeg(t,DG_T-0.6,DG_T)+(1-dSeg(t,0,0.4)); }
function demoBad(D,dt){ const k=D.k, t=D.t=(D.t+dt)%DB_T; demoReset(D); D.x=0; D.scr=0;
  const ang=dSeg(t,0.9,2.0), swipe=t>=3.0&&t<3.5, run=dSeg(t,3.5,4.8);
  k.core.position.y=0.46-0.05*ang*(1-run); k.ears.forEach((e,i)=>{ const sx=i?1:-1; e.rotation.z=sx*(0.35+0.95*ang)*(1-run*0.5); e.rotation.x=0.55*ang; });
  k.eyes.forEach(e=>{ e.scale.y=1+0.12*ang; e.scale.x=1-0.15*ang; }); k.head.rotation.y=0.9*dSeg(t,1.8,2.6)*(1-run); k.head.rotation.x=0.12*ang;
  demoTail(k,t,0.06,ang>0.3&&run<1);
  if(t<0.4){ demoStrokeAt(D,0.3,0.5*(1-dSeg(t,0,0.4))+0.05,0); }
  else if(t<3.05){ const u=0.25+0.3*(0.5+0.5*Math.sin((t-0.4)*Math.PI*2*2.9)); demoStrokeAt(D,u,0.015*Math.abs(Math.sin((t-0.4)*Math.PI*5.8)),0.03); }
  else { const r=dSeg(t,3.05,3.45); demoStrokeAt(D,0.4,0.05+0.9*r,0); D.h.position.z-=0.4*r; D.h.position.x+=0.35*r; }
  if(swipe||t>=2.85&&t<3.6){ const sw=Math.sin(Math.PI*clamp((t-2.85)/0.6,0,1)); k.legs[0].rotation.x=-2.1*sw; k.legs[0].rotation.z=0.65*sw; k.head.rotation.x=-0.1; }
  D.scr=dSeg(t,3.0,3.1)*(1-dSeg(t,3.5,3.8));
  if(run>0){ k.g.rotation.y=-1.7*dSeg(t,3.5,3.9); const go=Math.max(0,t-3.8)*3.4; k.g.position.set(-Math.sin(1.7)*go,0.06*Math.abs(Math.sin(t*16))*(go>0?1:0),-Math.cos(1.7)*go*0.3);
    if(go>0)k.legs.forEach((L,i)=>{ L.rotation.x=Math.sin(t*17+(i<2?0:Math.PI)+(i%2)*0.5)*0.9; }); D.sh.position.copy(k.g.position).setY(0.005); D.sh.rotation.z=-1.7*dSeg(t,3.5,3.9); D.sh.material.opacity=1-dSeg(t,4.3,4.9); }
  else D.sh.rotation.z=0;
  { const xp=t-4.0; D.x=xp<0?0:xp<0.25?xp/0.25:xp<1.8?(Math.floor(xp/0.3)%2?0.35:1):Math.max(0,1-(xp-1.8)/0.3); }
  D.veil=dSeg(t,DB_T-0.45,DB_T)+(1-dSeg(t,0,0.35)); }
function demoShow(){ const d=$('#demo'), src=intro.c||W.cats[0]; if(!src)return;
  d.innerHTML=`<div class="dp bad"><canvas></canvas><div class="ov scr">${DEMO_SCR}</div><div class="ov bx">${DEMO_X}</div><div class="veil"></div><div class="badge">${DEMO_NO}</div></div>`
    +`<div class="dp good"><canvas></canvas><div class="veil"></div><div class="badge">${DEMO_OK}</div></div>`;
  d.style.opacity=0; d.hidden=false; document.body.classList.add('demoOn');
  try{ if(!DM.ren){ DM.ren=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true}); DM.ren.setClearColor(0x000000,0); }
    DM.cards=[['bad',demoBad],['good',demoGood]].map(([kd,fn])=>{ const el=d.querySelector('.'+kd), D=demoScene(kd,src); D.fn=fn; D.el=el; D.cv=el.querySelector('canvas'); D.ctx=D.cv.getContext('2d'); return D; });
  }catch(e){ DM.cards=[]; } }
function demoHide(){ const d=$('#demo'); d.hidden=true; d.innerHTML=''; document.body.classList.remove('demoOn');
  for(const D of DM.cards){ D.sc.traverse(o=>{ if(o.isSprite)o.material.dispose(); }); } DM.cards=[]; }
function demoTick(dt){ if(!DM.ren||!DM.cards.length||$('#demo').hidden)return; const pr=Math.min(2,devicePixelRatio||1);
  for(const D of DM.cards){ D.fn(D,dt); const w=Math.round(D.el.clientWidth*pr), h=Math.round(D.el.clientHeight*pr); if(!w||!h)continue;
    if(D.cv.width!==w||D.cv.height!==h){ D.cv.width=w; D.cv.height=h; } const sz=DM.ren.getSize(new THREE.Vector2()); if(sz.x!==w||sz.y!==h)DM.ren.setSize(w,h,false);
    D.cam.aspect=w/h; D.cam.updateProjectionMatrix(); DM.ren.render(D.sc,D.cam); D.ctx.clearRect(0,0,w,h); D.ctx.drawImage(DM.ren.domElement,0,0);
    const v=D.el.querySelector('.veil'); if(v)v.style.opacity=clamp(D.veil||0,0,1).toFixed(2);
    if(D.kind==='bad'){ D.el.querySelector('.bx').style.opacity=(D.x||0).toFixed(2); D.el.querySelector('.scr').style.opacity=(D.scr||0).toFixed(2); } } }
"""
s = s[:a] + JS + s[b:]

# drive it from the lesson loop
rep("  const s=c.g.scale.x, h=toScreen(headOf(c)), b=toScreen(new V3(p.x-Math.sin(c.heading)*0.45*s,0.62*s,p.z-Math.cos(c.heading)*0.45*s)); if(!h.ok)return;",
    "  demoTick(dt);\n  const s=c.g.scale.x, h=toScreen(headOf(c)), b=toScreen(new V3(p.x-Math.sin(c.heading)*0.45*s,0.62*s,p.z-Math.cos(c.heading)*0.45*s)); if(!h.ok)return;")
rep("window.__wm={birth,", "window.__wm={DM,demoShow,birth,")
open(P, 'w', encoding='utf-8').write(s)
print('v214 applied')
