"""v272: move things around the meadow.
- With the hand, press and hold a toy, bowl, litter box, bed, cat tree or rain roof for 2.5 s (a cat takes 1 s) - the
  same pink ring fills up - and it lifts off the ground and follows your finger. Let go to set it down.
- A ring on the ground under it shows green where it fits and red where it doesn't (in a pond, on top of something
  else, in front of the gate, against the fence). Letting go on red puts it back where it was.
- Things a cat is using right now (eating, napping, on the litter box, up the cat tree) can't be picked up until the
  cat is done. Cats that were on their way to it simply rethink. The new spot is saved."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- logic ----
rep("function landGlide(c,dt){",
    "/* ---------- moving items (long press with the hand) ---------- */\n"
    "const ITEM_MS=2500; let moveRing=null;\n"
    "function itemFoot(it){ return it.kind==='shelter'?1.25:Math.max(itemR(it),it.kind==='ball'?0.3:0.35); }\n"
    "function itemBusy(it){ return W.cats.some(c=>c.useItem===it&&['eat','sleep','litter','perch','shelter','play'].includes(c.state))||(it.occ||[]).some(Boolean); }\n"
    "function itemSpotOk(it,x,z){ const r=itemFoot(it), B=bnd(); if(x<B.x0+r*0.6||x>B.x1-r*0.6||z<B.z0+r*0.6||z>B.z1-r*0.6)return false; if(Math.abs(x)<1.1&&z<-LV().half+1.3)return false;\n"
    "  if(inPond(x,z,r*0.8))return false; if((W.decoObst||[]).some(([ox,oz,orr])=>Math.hypot(x-ox,z-oz)<orr+r*0.8))return false;\n"
    "  for(const o of items){ if(o===it)continue; if(Math.hypot(o.pos.x-x,o.pos.z-z)<itemFoot(o)+r+0.05)return false; } return true; }\n"
    "function startItemMove(it){ $('#ring').hidden=true; if(itemBusy(it)){ P.mode='none'; return; } P.mode='itemMove'; P.item=it; it.from=it.pos.clone(); it.moving=true; it.pos.y=0.2; if(it.vel)it.vel.set(0,0,0);\n"
    "  for(const c of W.cats)if(c.useItem===it||c.afterData===it||c.nextPlay===it){ c.useItem=null; c.nextPlay=null; if(!c.carried&&['walk','path','play','idle'].includes(c.state))setState(c,'idle',rand(0.5,1.5)); }\n"
    "  if(!moveRing){ moveRing=new THREE.Mesh(new THREE.RingGeometry(0.9,1,40),new THREE.MeshBasicMaterial({color:0x7ed99a,transparent:true,opacity:0.75,depthWrite:false})); moveRing.rotation.x=-Math.PI/2; moveRing.raycast=()=>{}; scene.add(moveRing); }\n"
    "  moveRing.visible=true; moveItemTo(it,it.pos.x,it.pos.z); Snd.pop(); rec('itemMove',it.kind); handVis(); }\n"
    "function moveItemTo(it,x,z){ const B=bnd(); x=clamp(x,B.x0+0.2,B.x1-0.2); z=clamp(z,B.z0+0.2,B.z1-0.2); it.pos.x=x; it.pos.z=z; const ok=itemSpotOk(it,x,z); it.okSpot=ok;\n"
    "  if(moveRing){ const r=itemFoot(it)+0.08; moveRing.position.set(x,0.03,z); moveRing.scale.setScalar(r); moveRing.material.color.setHex(ok?0x7ed99a:0xff7a7a); } }\n"
    "function dropItem(it,keep=true){ if(!it||!it.moving)return; it.moving=false; if(moveRing)moveRing.visible=false;\n"
    "  if(!(keep&&it.okSpot)){ it.pos.copy(it.from); } it.pos.y=0; it.from=null; if(P.item===it&&P.mode==='itemMove')P.mode=null; Snd.pop(); saveGame(); handVis(); }\n"
    "function landGlide(c,dt){")
# long press timer
rep("    if(e>PICK_MS)startCarry(P.cat); }\n",
    "    if(e>PICK_MS)startCarry(P.cat); }\n"
    "  if(P.mode==='item'&&!P.moved&&W.tool==='hand'&&!tutLock()&&!itemBusy(P.item)){ const e=performance.now()-P.t0, r=$('#ring');\n"
    "    if(e>PICK_SHOW*2){ r.hidden=false; r.style.transform=`translate(${P.hx}px,${P.hy}px)`; r.style.setProperty('--p',clamp((e-PICK_SHOW*2)/(ITEM_MS-PICK_SHOW*2),0,1)); }\n"
    "    if(e>ITEM_MS)startItemMove(P.item); }\n")
# drag
rep("  else if(P.mode==='carry'){ const p=groundAt(e,tmp); if(p){ P.cat.g.position.x=clampX(p.x,0.35); P.cat.g.position.z=clampZ(p.z,0.35); } }",
    "  else if(P.mode==='carry'){ const p=groundAt(e,tmp); if(p){ P.cat.g.position.x=clampX(p.x,0.35); P.cat.g.position.z=clampZ(p.z,0.35); } }\n"
    "  else if(P.mode==='itemMove'){ const p=groundAt(e,tmp); if(p)moveItemTo(P.item,p.x,p.z); }")
# drop
rep("  else if(P.mode==='carry')dropCat(P.cat);\n  else if(P.mode==='item'&&!P.moved)useItem(P.item);",
    "  else if(P.mode==='carry')dropCat(P.cat);\n  else if(P.mode==='itemMove')dropItem(P.item);\n  else if(P.mode==='item'&&!P.moved)useItem(P.item);")
# second finger: put it back
rep("if(P.pointers.size===2){ if(P.mode==='carry')dropCat(P.cat);",
    "if(P.pointers.size===2){ if(P.mode==='carry')dropCat(P.cat); if(P.mode==='itemMove')dropItem(P.item,false);")
open(P, 'w', encoding='utf-8').write(s)
print('v272 applied')
s = s.replace("window.__wm={", "window.__wm={P,pickAt,items,startItemMove,moveItemTo,dropItem,itemSpotOk,", 1)
open(P, 'w', encoding='utf-8').write(s)
