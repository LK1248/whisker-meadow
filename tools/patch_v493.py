"""v493: while placing the treehouse, a yellow disk on the ring turns it, up to 70 degrees clockwise"""
import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --- every treehouse has its own angle
rep("return OAK_R+OAK_H[k];","return oakR(it)+OAK_H[k];")
rep("H=OAK_R+OAK_H[L.k]","H=oakR(L.oak)+OAK_H[L.k]")
i=s.index("OAK_R=0.65;")+len("OAK_R=0.65;"); s=s[:i]+re.sub(r"\bOAK_R\b","oakR(it)",s[i:])
rep("const OAK_K=1.1,","const OAK_TURN=70*Math.PI/180, oakR=it=>OAK_R-(it.turn||0); /* turned clockwise, seen from above */\nconst OAK_K=1.1,")
rep("dirt:i.dirt,sz:i.size}))","dirt:i.dirt,sz:i.size,turn:i.turn?+i.turn.toFixed(3):undefined}))")
rep("i.sz!=null?{size:i.sz}:null);","i.sz!=null?{size:i.sz}:i.turn?{turn:clamp(+i.turn||0,0,OAK_TURN)}:null);")
rep("const x=g.pos.x, z=g.pos.z; oakPlaceEnd(); W.money-=cost;","const x=g.pos.x, z=g.pos.z, turn=OPL.turn||0; oakPlaceEnd(); W.money-=cost;")
rep("const it=addItem('oak',new V3(x,0,z)); tidyRound(it);","const it=addItem('oak',new V3(x,0,z),{turn}); tidyRound(it);")
# --- the disk
rep("function oakPlaceAt(x,z){","""const DISK_R=3.6, DISK_V=new THREE.Vector3();
function oakDisk(){ const g=new THREE.Group(), cv=document.createElement('canvas'); cv.width=cv.height=256; const x=cv.getContext('2d'); x.beginPath(); x.arc(128,128,124,0,7); x.fillStyle='#fff6d8'; x.fill(); x.beginPath(); x.arc(128,128,108,0,7); x.fillStyle='#ffc933'; x.fill(); /* a bent arrow both ways */
  x.strokeStyle=x.fillStyle='#7a4a12'; x.lineWidth=20; x.beginPath(); x.arc(128,-12,150,Math.PI/2-0.36,Math.PI/2+0.36); x.stroke(); for(const m of [1,-1]){ x.save(); x.translate(128+m*53,-12+150*Math.cos(0.36)); x.rotate(-m*0.36); x.scale(m,1); x.beginPath(); x.moveTo(34,0); x.lineTo(-6,-32); x.lineTo(-6,32); x.closePath(); x.fill(); x.restore(); }
  const t=new THREE.CanvasTexture(cv); t.anisotropy=4; const d=new THREE.Mesh(new THREE.CircleGeometry(1.2,48),new THREE.MeshBasicMaterial({map:t,transparent:true,depthTest:false,depthWrite:false})), arc=new THREE.Mesh(new THREE.RingGeometry(3.05,3.3,30,1,OAK_R-OAK_TURN-Math.PI/2,OAK_TURN),new THREE.MeshBasicMaterial({color:0xffc933,transparent:true,opacity:0.85,depthWrite:false}));
  for(const o of [d,arc]){ o.rotation.x=-Math.PI/2; o.raycast=()=>{}; g.add(o); } arc.position.y=0.012; d.position.y=0.03; d.renderOrder=6; g.disk=d; return g; }
function oakDiskAt(e){ /* is the finger on the disk? a fingertip's room at least */ const it=OPL.it, d=OPL.ring.dial.disk; if(!it)return false; d.getWorldPosition(DISK_V); const a=toScreen(DISK_V.clone()), b=toScreen(DISK_V.clone().setX(DISK_V.x+1.2)); return Math.hypot(e.clientX-a.x,e.clientY-a.y)<Math.max(30,Math.hypot(a.x-b.x,a.y-b.y)*1.1); }
function oakTurnTo(e){ const it=OPL.it, p=it&&groundAt(e,tmp); if(!p)return; const mid=OAK_R-OAK_TURN/2, a=angDiff(mid,Math.atan2(p.x-it.pos.x,p.z-it.pos.z)+(OPL.off||0)); OPL.turn=clamp(OAK_TURN/2-a,0,OAK_TURN); OPL.used=true; }
function oakTurnTick(dt){ const it=OPL.it, d=OPL.ring.dial.disk; it.turn=lerp(it.turn||0,OPL.turn,Math.min(1,dt*14)); it.mesh.rotation.y=oakR(it); const a=oakR(it), hold=P.mode==='oakTurn'; d.position.set(Math.sin(a)*DISK_R,0.03,Math.cos(a)*DISK_R); d.rotation.z=a; const k=hold?1.14:OPL.used?1:1+0.07*Math.sin(OPL.t*4); d.scale.setScalar(lerp(d.scale.x,k,Math.min(1,dt*12))); }
function oakPlaceAt(x,z){""")
rep("R.mats=[m,f]; scene.add(R); }","R.mats=[m,f]; R.add(R.dial=oakDisk()); scene.add(R); } OPL.turn=0; OPL.used=false;")
rep("it.pos.y=0.28+0.09*Math.sin(OPL.t*2.6); const R=OPL.ring;","it.pos.y=0.28+0.09*Math.sin(OPL.t*2.6); oakTurnTick(dt); const R=OPL.ring;")
rep("if(P.mode==='oakDrag')P.mode=null; }","if(P.mode==='oakDrag'||P.mode==='oakTurn')P.mode=null; }")
rep("  if(OPL.it){ const p=oakGrab(e)","  if(OPL.it&&oakDiskAt(e)){ const p=groundAt(e,tmp), it=OPL.it; if(p){ P.mode='oakTurn'; OPL.off=angDiff(Math.atan2(p.x-it.pos.x,p.z-it.pos.z),oakR(it)); W.oakCam=null; handVis(); return; } }\n  if(OPL.it){ const p=oakGrab(e)")
rep("  else if(P.mode==='oakDrag'){ const p=P.moved","  else if(P.mode==='oakTurn')oakTurnTo(e);\n  else if(P.mode==='oakDrag'){ const p=P.moved")
rep("  if(OPL.it&&(P.mode==='pan'||P.mode==='oakDrag')){","  if(P.mode==='oakTurn'){ S.cat=null; P.mode=null; handVis(); return; }\n  if(OPL.it&&(P.mode==='pan'||P.mode==='oakDrag')){")
# --- hanging toys settle quickly next to a helper, who also stands further off
rep("function swingTick(it,dt){ for(const t of it.toys){ const w=toyW(t),","function swingTick(it,dt){ const near=helpers.some(h=>h.task&&h.task.kind==='pet'&&h.task.cat.useItem===it&&dist2(h.g.position,it.pos)<4.5); for(const t of it.toys){ if(near){ const q=Math.exp(-3.5*dt); t.vx*=q; t.vz*=q; } const w=toyW(t),")
rep("else hv+=Math.max(0,0.8-d)*3;","else hv+=Math.max(0,0.9-d)*9;")
# --- the laser at night: seen from further away, sleepers wake up for it, and everybody plays on for longer
rep("  if(laser.active&&W.time>(c.laserCD||0)&&(LASER_SEE.includes(c.state)","  const lzN=laser.active&&(W.night||0)>0.3, lzOk=!lzN||laserRoom(); if(lzN&&lzOk&&c.state==='sleep'&&!weather.raining&&W.time>(c.laserCD||0)&&c.away<=0&&!c.outside&&!c.leaving&&!c.carried&&c.age>0.1&&!(c.petT>0)&&!c.helped&&!lessonCat(c)&&dist2(c.g.position,laser.pos)<45&&Math.random()<dt/2.5)setState(c,'idle',rand(1,1.8)); /* up it gets, then it sees the dot */ if(lzN&&lzOk&&c.state==='walk'&&c.after==='bed'&&!c.lure&&!lessonCat(c)&&dist2(c.g.position,laser.pos)<45&&Math.random()<dt)setState(c,'idle',rand(1,1.8));\n  if(laser.active&&W.time>(c.laserCD||0)&&(LASER_SEE.includes(c.state)")
rep("&&dist2(c.g.position,laser.pos)<30&&Math.random()<dt*(c.s.fun>=95?0.8:3.2))laserGo(c);","&&dist2(c.g.position,laser.pos)<(lzN?45:30)&&lzOk&&Math.random()<dt*(c.s.fun>=95&&!lzN?0.8:3.2))laserGo(c);")
rep("setState(c,'laser',c.s.fun>=95?rand(5,8):rand(12,20));","setState(c,'laser',(W.night||0)>0.3?rand(14,24):c.s.fun>=95?rand(5,8):rand(12,20));")
rep("dist2(p,laser.pos)<30){ laserGo(c); return; }","dist2(p,laser.pos)<((W.night||0)>0.3?45:30)&&((W.night||0)<=0.3||laserRoom())){ laserGo(c); return; }")
rep("c.laserCD=W.time+(s.fun>=95?rand(3,6):rand(0.6,1.5));","c.laserCD=W.time+(s.fun>=95&&!((W.night||0)>0.3)?rand(3,6):rand(0.6,1.5));")
rep("if((W.night||0)>0.5&&c.age>0.2&&Math.random()<0.6&&!weather.raining){","if((W.night||0)>0.5&&c.age>0.2&&Math.random()<0.6&&!weather.raining&&!laser.active){")
# --- the patch of sun on the rock garden goes when the sun does
rep("g.add(mesh(new THREE.CircleGeometry(2.1,32),new THREE.MeshBasicMaterial({color:0xffe9a0,transparent:true,opacity:0.32,depthWrite:false}),{","W.sunSpot=new THREE.MeshBasicMaterial({color:0xffe9a0,transparent:true,opacity:0.32,depthWrite:false}); g.add(mesh(new THREE.CircleGeometry(2.1,32),W.sunSpot,{")
rep(" W.night=n;"," W.night=n; if(W.sunSpot)W.sunSpot.opacity=0.32*Math.max(0,1-n*1.6-dusk*0.4)*(1-0.8*weather.k);")
rep("function laserGo(c){","function laserRoom(){ let n=0, all=0; for(const c of W.cats){ if(c.outside||c.away>0)continue; all++; if(c.state==='laser')n++; } return n<Math.max(4,Math.round(all*0.65)); } // at night: about twice as many as it used to draw, never the whole meadow\nfunction laserGo(c){")
rep("window.__wm={","window.__wm={oakR,oakDiskAt,OAK_TURN,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
