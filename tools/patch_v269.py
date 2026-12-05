"""v269: Adoption Day
- New shop item 'Adoption Day' ($1,000; free with a ticket - every 5th home found earns one). Available once the
  first cat has found a home, and not while one is running.
- It lasts one full day (420 s, the length of a day-night cycle). Families keep coming one after another (a new one a
  few seconds after the last leaves) as long as a cat is ready for a home - after dark too.
- Goal: 4 homes during the day. Reaching it pays $500, a ribbon, confetti, and counts toward a new badge
  ('Adoption Day', 1 / 3 / 10 goals met). A small pill under the top bar shows homes so far and the time left.
  If the day ends with fewer homes, nothing is lost - the goal was just missed.
- While it runs: bunting with little lights along the cottage eaves and along the fence either side of the gate,
  and an 'Adoption Day' banner over the cottage door. After dark the bulbs glow and two warm lights wash over the
  banner and the gate. Cars now have headlight beams at night (always, not just on Adoption Day)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- shop item ----
rep("  {id:'helper',name:()=>'Helper',",
    "  {id:'aday',name:()=>'Adoption Day',desc:'Families all day · 4 homes: +$500',cost:()=>W.stat.adayTix>0?0:ADAY_COST,avail:()=>!W.stat.aday&&W.homes.length>=1,buy(){ if(W.stat.adayTix>0)W.stat.adayTix--; startAday(); }},\n"
    "  {id:'helper',name:()=>'Helper',")
rep("!starOk?`★${need} needed`:!hOk?`${hn} homes needed`:`$${cost}`;",
    "!starOk?`★${need} needed`:!hOk?`${hn} homes needed`:cost===0&&it.id==='aday'?'Free':`$${cost}`;")
rep("const IC={", "const IC={aday:'<path d=\"M3 11L12 4l9 7v9H3z\" fill=\"#ff8fb1\"/><path d=\"M12 18s-3.6-2.3-3.6-4.8a1.9 1.9 0 0 1 3.6-1 1.9 1.9 0 0 1 3.6 1c0 2.5-3.6 4.8-3.6 4.8z\" fill=\"#fff\"/><path d=\"M2 6l3 2 3-2 3 2 3-2 3 2 3-2 3 2\" stroke=\"#f6c443\" stroke-width=\"1.4\" fill=\"none\"/>',")

# ---- families keep coming, also after dark ----
rep("&&!W.runaway&&(W.night||0)<0.55&&!tutQuiet()&&!tutAny()){ visitT-=dt*(W.homes.length?(rdy?1:0.6):3);",
    "&&!W.runaway&&(W.stat.aday||(W.night||0)<0.55)&&!tutQuiet()&&!tutAny()){ if(W.stat.aday&&rdy)visitT=Math.min(visitT,5); /* Adoption Day: one family after another */ visitT-=dt*(W.homes.length?(rdy?1:0.6):3);")
rep("function famDue(){ return !W.family&&visitT<=0&&(W.night||0)<0.55&&",
    "function famDue(){ return !W.family&&visitT<=0&&(W.stat.aday||(W.night||0)<0.55)&&")

# ---- count homes, tickets ----
rep("if(!W.homes[W.homes.length-1].noCard)W.postQ.push({i:W.homes.length-1,t:W.time+35}); strayT=Math.min(strayT,rand(30,50)); hud(); saveGame(); }",
    "if(!W.homes[W.homes.length-1].noCard)W.postQ.push({i:W.homes.length-1,t:W.time+35}); strayT=Math.min(strayT,rand(30,50));\n"
    "  adayHome(); if(W.homes.length%5===0){ W.stat.adayTix=(W.stat.adayTix||0)+1; setTimeout(()=>toast(`${hIco(IC.aday,22)} Free Adoption Day in the shop!`,'badge',3600),2500); }\n"
    "  hud(); saveGame(); }")

# ---- badge ----
rep("['belly','Belly Rub Legend','Trusted belly rubs',()=>W.stat.belly,[3,20,60]],",
    "['belly','Belly Rub Legend','Trusted belly rubs',()=>W.stat.belly,[3,20,60]],['aday','Adoption Day','Adoption Day goals met',()=>W.stat.adayWins||0,[1,3,10]],")

# ---- HUD pill ----
rep("<button id=\"goalStrip\" class=\"pill\" hidden aria-label=\"Goals\"></button>",
    "<button id=\"goalStrip\" class=\"pill\" hidden aria-label=\"Goals\"></button>\n"
    "<div id=\"adayPill\" class=\"pill\" hidden aria-label=\"Adoption Day\"><svg viewBox=\"0 0 24 24\"></svg><b id=\"adayN\">0/4</b><i class=\"bar\"><i id=\"adayBar\"></i></i></div>")
rep("#goalStrip{display:none!important}",
    "#goalStrip{display:none!important}"
    "#adayPill{position:fixed;top:64px;left:50%;transform:translateX(-50%);z-index:6;display:flex;align-items:center;gap:8px;padding:5px 14px 5px 8px;font:800 16px var(--body);color:var(--ink);pointer-events:none}"
    "#adayPill[hidden]{display:none}#adayPill svg{width:26px;height:26px}#adayPill .bar{width:70px;height:8px;border-radius:4px;background:#efe5d8;overflow:hidden;display:block}"
    "#adayPill .bar i{display:block;height:100%;background:#ff8fb1;border-radius:4px}#adayPill.won{box-shadow:0 0 0 3px #f6c443}")

# ---- logic + decorations ----
rep("function finishAdoption(c){",
    "// ---- Adoption Day ----\n"
    "const ADAY_LEN=420, ADAY_GOAL=4, ADAY_COST=1000; let adayG=null, adayH=null, adayGlows=[], adayLights=[], adayPT=0;\n"
    "function startAday(){ W.stat.aday={t:ADAY_LEN,n:0,goal:ADAY_GOAL,won:false}; visitT=Math.min(visitT,4); adayDecor(true); closeModal(); toast(`${hIco(IC.aday,24)} Adoption Day!`,'badge',3600); Snd.chime(); rec('aday','start'); adayPill(); saveGame(); }\n"
    "function adayHome(){ const A=W.stat.aday; if(!A)return; A.n++;\n"
    "  if(A.n>=A.goal&&!A.won){ A.won=true; W.money+=500; W.earned+=500; W.ribbons++; W.stat.adayWins=(W.stat.adayWins||0)+1; updateAch(); Snd.chime(); spawnFx('spark',new V3(0,2.5,-LV().half-2),24,2); toast(`${hIco(IC.aday,24)} Adoption Day goal! +$500`,'badge',4200); rec('aday','goal'); } adayPill(); }\n"
    "function endAday(){ const A=W.stat.aday; if(!A)return; rec('aday',`end ${A.n}/${A.goal}`); W.stat.aday=null; adayDecor(false); adayPill(); if(!A.won)toast(`${hIco(IC.aday,22)} Adoption Day is over · ${A.n}/${A.goal} homes`,'',3600); saveGame(); }\n"
    "function adayPill(){ const el=$('#adayPill'), A=W.stat.aday; if(!el)return; el.hidden=!A; if(!A)return; if(!el.dataset.ic){ el.querySelector('svg').innerHTML=IC.aday; el.dataset.ic=1; }\n"
    "  $('#adayN').textContent=`${A.n}/${A.goal}`; $('#adayBar').style.width=Math.round(clamp(A.t/ADAY_LEN,0,1)*100)+'%'; el.classList.toggle('won',!!A.won); }\n"
    "function adayTick(dt){ const A=W.stat.aday; if(!A)return; if(!adayG||adayH!==LV().half)adayDecor(true); A.t-=dt; if(A.t<=0&&!W.family){ endAday(); return; }\n"
    "  if((adayPT-=dt)<=0){ adayPT=0.5; adayPill(); } const n=W.night||0; for(const g of adayGlows)g.material.opacity=n*0.95; for(const L of adayLights)L.intensity=n*1.1; }\n"
    "function bunting(grp,a,b,sag,n){ const cols=[0xff8fb1,0xf6c443,0x7fd1c2,0x9ab7ff,0xffffff]; if(!G.flag){ const sh=new THREE.Shape(); sh.moveTo(-0.09,0); sh.lineTo(0.09,0); sh.lineTo(0,-0.2); sh.lineTo(-0.09,0); G.flag=new THREE.ShapeGeometry(sh); }\n"
    "  const P=t=>new V3(lerp(a.x,b.x,t),lerp(a.y,b.y,t)-Math.sin(t*Math.PI)*sag,lerp(a.z,b.z,t)), pts=[]; for(let i=0;i<=24;i++)pts.push(P(i/24));\n"
    "  grp.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts),new THREE.LineBasicMaterial({color:0x6e4a33})));\n"
    "  const yaw=Math.atan2(b.x-a.x,b.z-a.z)-Math.PI/2;\n"
    "  for(let i=1;i<n;i++){ const t=i/n, p=P(t); if(i%2){ const f=new THREE.Mesh(G.flag,new THREE.MeshBasicMaterial({color:cols[(i>>1)%cols.length],side:THREE.DoubleSide})); f.position.copy(p); f.rotation.y=yaw; grp.add(f); }\n"
    "    else { grp.add(mesh(G.sphLo,0xfff3c4,{p:[p.x,p.y-0.03,p.z],s:[0.035,0.045,0.035],cast:false})); const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:iconTexture('glowY'),transparent:true,depthWrite:false,opacity:0,blending:THREE.AdditiveBlending})); sp.position.set(p.x,p.y-0.03,p.z); sp.scale.setScalar(0.55); grp.add(sp); adayGlows.push(sp); } } }\n"
    "function adayBanner(){ const cv=document.createElement('canvas'); cv.width=768; cv.height=192; const x=cv.getContext('2d'); x.fillStyle='#ff8fb1'; x.beginPath(); x.moveTo(0,0); x.lineTo(768,0); x.lineTo(740,96); x.lineTo(768,192); x.lineTo(0,192); x.lineTo(28,96); x.closePath(); x.fill();\n"
    "  x.fillStyle='#fff'; x.textAlign='center'; x.textBaseline='middle'; x.font='700 92px Fredoka, sans-serif'; x.fillText(T('Adoption Day'),384,100); const t=new THREE.CanvasTexture(cv); t.anisotropy=4; return t; }\n"
    "function adayDecor(on){ if(adayG){ scene.remove(adayG); adayG.traverse(o=>{ if(o.material&&o.material.map&&o.material.map!==iconTexture('glowY'))o.material.map.dispose(); }); adayG=null; } adayGlows=[]; adayLights=[]; if(!on)return;\n"
    "  const h=LV().half; adayH=h; adayG=new THREE.Group(); const hz=-h-4.4; /* cottage front is at hz+1.21 */\n"
    "  bunting(adayG,new V3(-1.78,2.19,hz+1.32),new V3(1.78,2.19,hz+1.32),0.05,18);\n"
    "  bunting(adayG,new V3(-0.62,1.38,-h-0.04),new V3(-3.4,0.98,-h-0.04),0.16,14); bunting(adayG,new V3(0.62,1.38,-h-0.04),new V3(3.4,0.98,-h-0.04),0.16,14);\n"
    "  const bn=new THREE.Mesh(new THREE.PlaneGeometry(1.5,0.37),new THREE.MeshBasicMaterial({map:adayBanner(),transparent:true})); bn.position.set(0,1.7,hz+1.25); adayG.add(bn);\n"
    "  for(const [x,y,z] of [[0,2.6,hz+2.6],[0,2.2,-h-0.8]]){ const L=new THREE.PointLight(0xffd9a0,0,7,1.6); L.position.set(x,y,z); adayG.add(L); adayLights.push(L); }\n"
    "  scene.add(adayG); }\n"
    "function finishAdoption(c){")
# tick it from the family update
rep("function updateFamilyMeshes(dt,t){ updateCars(dt);", "function updateFamilyMeshes(dt,t){ updateCars(dt); if(!W.paused)adayTick(dt);")

# ---- headlights ----
rep("  for(const sx of [-0.3,0.3])g.add(mesh(G.sph,0xfff3c4,{p:[sx,0.42,0.96],s:[0.08,0.06,0.03],cast:false}));\n  return {g,wheels}; }",
    "  for(const sx of [-0.3,0.3])g.add(mesh(G.sph,0xfff3c4,{p:[sx,0.42,0.96],s:[0.08,0.06,0.03],cast:false}));\n"
    "  if(!G.beam){ G.beam=new THREE.ConeGeometry(0.55,2.6,14,1,true); G.beam.translate(0,-1.3,0); G.beam.rotateX(-Math.PI/2); } /* apex at the lamp, opening forward */\n"
    "  const beams=[]; for(const sx of [-0.3,0.3]){ const b=new THREE.Mesh(G.beam,new THREE.MeshBasicMaterial({color:0xfff1b0,transparent:true,opacity:0,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide})); b.position.set(sx,0.42,0.98); b.rotation.x=0.12; b.raycast=()=>{}; g.add(b); beams.push(b); }\n"
    "  return {g,wheels,beams}; }")
rep("  for(const w of c.wheels)w.rotation.x+=c.speed*dt*4; } }",
    "  for(const w of c.wheels)w.rotation.x+=c.speed*dt*4; if(c.beams){ const o=(W.night||0)*0.28; for(const b of c.beams)b.material.opacity=o; } } }")

# restore on load: a saved running day rebuilds its decorations through adayTick; the pill comes back with hud
rep("function hud(){", "function hud(){ adayPill();")
open(P, 'w', encoding='utf-8').write(s)
print('v269 applied')
s = s.replace("window.__wm={", "window.__wm={startAday,endAday,adayHome,", 1)
open(P, 'w', encoding='utf-8').write(s)
