"""v216:
- Lesson cards: just the hand (no forearm/sleeve); the fingers point toward the cat's head while it strokes head-to-tail.
- Stray arrival card: only the new cat's stats (no roster of everyone), and a large picture above it of the new cat
  peeking out of a cardboard box, front paws on the rim, like the game's thumbnail art.
- The brush no longer does butt taps (taps on the rump with the brush do nothing special).
- Butt taps: 7 chime steps up the pentatonic scale instead of 5 (6 taps each, about the same taps in total), the same
  total love (5 x 1.2 = 7 x 6/7), each chime very slightly louder: the 7th is about 3 dB above the 1st, which keeps
  today's volume."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- lesson hand: palm only, fingers toward the head ----
rep("const arm=new THREE.Group(); arm.position.set(0,0.03,-0.13); g.add(arm); g.arm=arm;",
    "const arm=new THREE.Group(); arm.position.set(0,0.03,-0.13); g.add(arm); g.arm=arm; arm.visible=false; /* just the hand */")
rep("new THREE.Vector3(0.5,dz,-1),0.32+press*2", "new THREE.Vector3(0.5,-dz,1),0.32+press*2")

# ---- butt taps: 7 steps, same total love, slowly louder ----
rep("const BUTT_TAPS=8, BUTT_LOVE=1.2, BUTT_RINGS=5, BUTT_RESET=10; // 8 taps per small reward, 5 rewards per session",
    "const BUTT_TAPS=6, BUTT_LOVE=6/7, BUTT_RINGS=7, BUTT_RESET=10; // 6 taps per small reward, 7 rewards per session (same total love as 5 x 1.2)")
rep("step(i){ if(!this.ac)return; const P5=[0,2,4,7,9], k=Math.max(0,i|0), f=784*Math.pow(2,(P5[k%5]+12*Math.floor(k/5))/12), t=this.ac.currentTime; this.note(f,t,0.08,0.4,'sine'); this.note(f*2,t,0.015,0.25,'sine'); },",
    "step(i){ if(!this.ac)return; const P5=[0,2,4,7,9], k=Math.max(0,i|0), f=784*Math.pow(2,(P5[k%5]+12*Math.floor(k/5))/12), t=this.ac.currentTime, g=Math.pow(10,0.15*Math.min(k,6)/6); /* +3 dB by the 7th step */ this.note(f,t,0.08*g,0.4,'sine'); this.note(f*2,t,0.015*g,0.25,'sine'); },")

# ---- no butt taps with the brush ----
rep("else if(P.zone==='rump'&&!(c.blinkBackT>0)){ buttTap(c);", "else if(P.zone==='rump'&&W.tool!=='brush'&&!(c.blinkBackT>0)){ buttTap(c);")

# ---- stray arrival: new cat only + peeking-from-a-box picture ----
rep("{ const fe=$('#mFam'), im=m.origin==='born'?famPhoto(m.parents.filter(p=>p.g.parent),kits):null;",
    "{ const fe=$('#mFam'), im=m.origin==='born'?famPhoto(m.parents.filter(p=>p.g.parent),kits):boxPhoto(m.c); $('#meet').classList.toggle('box',m.origin!=='born');")
rep("$('#mRoster').innerHTML=W.cats.map(c=>`<div class=\"rc ${kits.includes(c)?'new':''}\">",
    "$('#mRoster').innerHTML=(m.origin==='born'?W.cats:kits).map(c=>`<div class=\"rc ${kits.includes(c)?'new':''}\">")
rep("#mFam img{display:block;width:min(254px,59.4vw,31.8vh);",
    "#meet.box #mFam img{width:min(330px,78vw,40vh);animation:boxPeek 2.6s ease-in-out infinite}@keyframes boxPeek{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-4px) rotate(-1.2deg)}}#meet.box .roster{grid-template-columns:minmax(150px,220px);justify-content:center}"
    "#mFam img{display:block;width:min(254px,59.4vw,31.8vh);")
rep("function famPhoto(par,kits){",
    "// a new stray peeking out of a cardboard box, front paws on the rim (like the game's thumbnail art)\n"
    "function boxPhoto(c){ try{ if(!pRen)portrait(c); const sc=c.g.scale.x, sv={parent:c.g.parent,pos:c.g.position.clone(),rot:c.g.rotation.y,hd:c.heading,st:c.state,stT:c.stT,sit:c.sit,iv:c.icon.visible,go:c.glow.material.opacity};\n"
    "  const bx=new THREE.Group(), geo=[], mat=[], BM=(col)=>{ const m=new THREE.MeshToonMaterial({color:col,gradientMap:gradTex}); mat.push(m); return m; }, cb=BM(0xb57a3e), ci=BM(0x7d5128), cf=BM(0xc48a4c), tp=BM(0xdcc092);\n"
    "  const B=(p,w,h,d,m,pos,rx,rz)=>{ const g=new THREE.BoxGeometry(w,h,d); geo.push(g); const o=new THREE.Mesh(g,m); o.position.set(...pos); const q=new THREE.Group(); q.add(o); if(rx)q.rotation.x=rx; if(rz)q.rotation.z=rz; p.add(q); return q; };\n"
    "  const W2=0.52, D2=0.5, H=0.64, T=0.035;\n"
    "  B(bx,2*W2,H,T,cb,[0,H/2,D2]); B(bx,2*W2,H,T,ci,[0,H/2,-D2]); B(bx,T,H,2*D2,cb,[W2,H/2,0]); B(bx,T,H,2*D2,ci,[-W2,H/2,0]); B(bx,2*W2,T,2*D2,ci,[0,T/2,0]);\n"
    "  B(bx,0.22,0.11,0.01,tp,[0,H-0.05,D2+0.021]); /* tape */\n"
    "  { const f=B(bx,2*W2,0.012,0.28,cf,[0,0,-0.14],0.5); f.position.set(0,H,-D2); f.rotation.x=-1.15; }\n"
    "  { const f=B(bx,0.26,0.012,2*D2-0.02,cf,[0.13,0,0],0,-0.5); f.position.set(W2,H,0); } { const f=B(bx,0.26,0.012,2*D2-0.02,cf,[-0.13,0,0],0,0.5); f.position.set(-W2,H,0); }\n"
    "  bx.scale.setScalar(sc*1.05); pScene.add(bx); pScene.add(c.g); c.icon.visible=false; c.glow.material.opacity=0;\n"
    "  c.g.position.set(0,0,-0.2*sc); cardPose(c,'idle',true,0); c.g.position.y=0.05*sc;\n"
    "  const C=COATS[c.coat.base], pw=(['tuxedo','socks','calico'].includes(c.coat.pattern))?0xffffff:(c.coat.pattern==='calico'?0xfaf6ef:C.body), pm=BM(pw), paws=[];\n"
    "  for(const sx of [1,-1]){ const p=new THREE.Mesh(G.sph,pm); p.scale.set(0.095*sc,0.065*sc,0.12*sc); p.position.set(0.22*sx*sc,(H+0.035)*1.05*sc,(D2+0.05)*1.05*sc); p.rotation.x=0.35; pScene.add(p); paws.push(p); }\n"
    "  pCam.fov=30; pCam.position.set(0.6*sc,1.35*sc,3.15*sc); pCam.lookAt(0,0.6*sc,0); pCam.aspect=1; pCam.updateProjectionMatrix(); pRen.setSize(440,440,false); pRen.render(pScene,pCam);\n"
    "  const cv=document.createElement('canvas'); cv.width=cv.height=360; const x=cv.getContext('2d');\n"
    "  { const gg=x.createRadialGradient(180,150,20,180,186,166); gg.addColorStop(0,'#fffaf2'); gg.addColorStop(1,'#f3e2c8'); x.fillStyle=gg; } x.beginPath(); x.arc(180,186,166,0,7); x.fill(); x.fillStyle='rgba(200,149,90,.18)'; x.beginPath(); x.ellipse(180,300,130,26,0,0,7); x.fill();\n"
    "  x.save(); x.beginPath(); x.arc(180,186,166,0,7); x.clip(); x.drawImage(pRen.domElement,0,6,360,360); x.restore();\n"
    "  pScene.remove(bx); paws.forEach(p=>pScene.remove(p)); geo.forEach(g=>g.dispose()); mat.forEach(m=>m.dispose());\n"
    "  sv.parent.add(c.g); c.g.position.copy(sv.pos); c.g.rotation.y=sv.rot; c.heading=sv.hd; c.state=sv.st; c.stT=sv.stT; c.sit=sv.sit; c.icon.visible=sv.iv; c.glow.material.opacity=sv.go; c.bat=0;\n"
    "  pCam.aspect=4/3; pCam.updateProjectionMatrix(); pRen.setSize(320,240,false);\n"
    "  return cv.toDataURL('image/png'); }catch(e){ return null; } }\n"
    "function famPhoto(par,kits){")
rep("window.__wm={DM,demoShow,", "window.__wm={DM,demoShow,boxPhoto,arriveStray,")
open(P, 'w', encoding='utf-8').write(s)
print('v216 applied')
