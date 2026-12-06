"""v296: boop lesson card. Until the player has booped back twice, a small animated card floats above a cat that's
slow-blinking at them (in the boop lesson and the next natural invitation): the same cat slow-blinks, a hand reaches in
and boops its nose, a heart pops up."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep('<div id="demo" hidden></div>', '<div id="demo" hidden></div><div id="boopDemo" class="dp" hidden><canvas></canvas></div>')
rep("#demo .bad{right:calc(50% + 5px)",
    "#boopDemo{position:fixed;left:0;top:0;z-index:6;pointer-events:none;width:min(210px,40vw);aspect-ratio:4/3;border-radius:20px;overflow:hidden;background:radial-gradient(120% 95% at 50% 18%,#fffdf8 0%,#f7ead8 70%,#efdcc2 100%);box-shadow:0 10px 24px rgba(30,20,45,.35),inset 0 0 0 3px rgba(255,255,255,.7);opacity:0;transition:opacity .45s}"
    "#boopDemo.on{opacity:1}#boopDemo canvas{position:absolute;inset:0;width:100%;height:100%;display:block}"
    "#demo .bad{right:calc(50% + 5px)")

rep("function demoShow(){",
    "/* ---- boop card: the cat slow-blinks, a hand boops its nose, a heart ---- */\n"
    "const BD_PER=4.6;\n"
    "function demoBoop(D,dt){ const k=D.k, t=D.t=D.t+dt, ph=t%BD_PER; demoReset(D);\n"
    "  const b=(ph-0.3)/1.6, eye=b<0||b>1?1:b<0.35?1-b/0.35*0.92:b<0.6?0.08:0.08+(b-0.6)/0.4*0.92; /* the slow blink */\n"
    "  const touch=2.45, near=dSeg(ph,1.55,touch)*(1-dSeg(ph,touch+0.25,3.45)), h=D.h; h.visible=ph>1.45&&ph<3.6;\n"
    "  const nose=k.head.position.clone().add(new THREE.Vector3(0,-0.07,0.25)), dir=new THREE.Vector3(0.96,0.1,0.26).normalize(); /* in from the side, so the pointing finger shows */\n"
    "  const tip=0.27, pos=nose.clone().addScaledVector(dir,tip+0.5*(1-near)); pos.y+=0.12*(1-near);\n"
    "  if(h.visible){ demoPlaceHand(D,pos,new THREE.Vector3(0.15,1,0.05),dir.clone().negate(),0.3,0); /* palm down, pointing at the nose */\n"
    "    h.fingers.forEach((f,i)=>{ const pt=i===1; f.rotation.x=pt?-0.05:1.55; f.j.rotation.x=pt?0.05:1.45; }); h.thumb.rotation.x=0.9; }\n"
    "  const hit=ph-touch, rx=hit>0&&hit<0.7?Math.sin(Math.min(1,hit/0.7)*Math.PI)*0.16:0; k.head.rotation.x=-rx; /* the little nod back */\n"
    "  const happy=hit>0.15&&hit<1.6?Math.sin(Math.min(1,(hit-0.15)/1.45)*Math.PI)*0.55:0; k.eyes.forEach(e=>e.scale.y=Math.min(eye,1-happy));\n"
    "  if(hit>0.05&&D.hp!==Math.floor(t/BD_PER)){ D.hp=Math.floor(t/BD_PER); k.core.updateMatrixWorld(true); const w=k.core.localToWorld(nose.clone()); w.y+=0.18; demoHeart(D,w); demoHeart(D,w.clone().add(new THREE.Vector3(0.12,0.08,0))); }\n"
    "  demoTail(k,t,0.22,false,0.12*Math.sin(t*1.3)); demoFx(D,dt); }\n"
    "const BD={D:null,c:null};\n"
    "function boopDemoCat(){ if(W.stat.blinkBack>=2||!W.started||W.paused)return null; if(bt.c)return bt.t>0.6?bt.c:null; if(intro.c||pl.a||br.c)return null;\n"
    "  return active().find(c=>c.iconKind==='blink'&&c.iconT>0&&c.gaze>0&&!c.carried)||null; }\n"
    "function boopDemoTick(dt){ const el=$('#boopDemo'), c=boopDemoCat(); let p=null; if(c){ p=toScreen(headOf(c)); if(!p.ok)p=null; }\n"
    "  if(!p){ el.classList.remove('on'); if(!el.hidden&&!BD.hideT)BD.hideT=setTimeout(()=>{ el.hidden=true; BD.hideT=0; },500); return; }\n"
    "  if(BD.hideT){ clearTimeout(BD.hideT); BD.hideT=0; } if(el.hidden){ el.hidden=false; void el.offsetWidth; } el.classList.add('on');\n"
    "  try{ if(!DM.ren){ DM.ren=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true}); DM.ren.setClearColor(0x000000,0); DM.ren.shadowMap.enabled=true; DM.ren.shadowMap.type=THREE.PCFSoftShadowMap; }\n"
    "    if(BD.c!==c||!BD.D){ BD.c=c; BD.D=demoScene('boop',c); BD.D.cam.position.set(0.38,0.9,2.05); BD.D.cam.lookAt(0,0.67,0.32); BD.D.h.scale.setScalar(0.95); BD.D.ctx=el.querySelector('canvas').getContext('2d'); }\n"
    "  }catch(e){ return; }\n"
    "  const D=BD.D, r=el.getBoundingClientRect(), x=clamp(p.x-r.width/2,8,innerWidth-r.width-8), y=clamp(p.y-r.height-70,8,innerHeight-r.height-8); el.style.transform=`translate(${x.toFixed(0)}px,${y.toFixed(0)}px)`; /* floats above the cat */\n"
    "  demoBoop(D,dt); const pr=Math.min(2,devicePixelRatio||1), w=Math.round(r.width*pr), h=Math.round(r.height*pr); if(!w||!h)return; const cv=el.querySelector('canvas');\n"
    "  if(cv.width!==w||cv.height!==h){ cv.width=w; cv.height=h; } const sz=DM.ren.getSize(new THREE.Vector2()); if(sz.x!==w||sz.y!==h)DM.ren.setSize(w,h,false);\n"
    "  D.cam.aspect=w/h; D.cam.updateProjectionMatrix(); DM.ren.render(D.sc,D.cam); D.ctx.clearRect(0,0,w,h); D.ctx.drawImage(DM.ren.domElement,0,0); }\n"
    "function demoShow(){")
rep("updateIntro(dt); updateBlinkTut(dt);", "updateIntro(dt); updateBlinkTut(dt); boopDemoTick(dt);")
s = s.replace("window.__wm={", "window.__wm={BD,boopDemoTick,demoBoop,startBlinkTut,bt,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v296 applied')
