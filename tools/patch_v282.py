"""v282: treats.
- New shop item 'Treats' ($10 for a bag of 10). Buying the first bag adds a fourth tool to the dock - an open hand
  holding a little fish treat - with a count badge, and switches to it.
- With the treat tool, tap a cat: it turns to you and nibbles a small fish treat on the ground in front of it, with a
  happy chirp. A treat fills it a little (more when it's hungry) and adds love - a lot more for shy cats (under 40
  love) than for cats who already adore you, so treats are the gentle way to win over a newcomer.
- Each cat can have one treat a minute; a cat that just had one shakes its head at another. Sleeping, carried or
  away cats can't take one. With the bag empty, tapping the tool opens the shop."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

TREAT_SVG = ('<path d="M3.5 14.5c1.6-1.1 3.1-1.3 4.6-.6l2.6 1.2c.9.4 1.2 1.3.8 2-.4.6-1.2.8-1.9.5l-1.7-.7" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M2.5 13.8l1.6 6.2h7.4l7.6-4.6c.9-.6 1-1.6.3-2.2-.6-.5-1.4-.4-2 0l-4 2.3" fill="currentColor" fill-opacity=".25" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M9.5 9.6c1.6-1.8 4.3-1.8 5.9 0-1.6 1.8-4.3 1.8-5.9 0zM15.4 9.6l2.2-1.5v3z" fill="#e8a25a" stroke="#a5672e" stroke-width=".9" stroke-linejoin="round"/>'
             '<circle cx="11.2" cy="9.3" r=".55" fill="#5a3a22"/>')

# ---- the tool button ----
rep('  <button class="tool locked" data-tool="laser"',
    '  <button class="tool" data-tool="treat" aria-label="Treats" hidden><span class="lock tcnt">0</span><svg viewBox="0 0 24 24">' + TREAT_SVG + '</svg>Treat</button>\n'
    '  <button class="tool locked" data-tool="laser"')
rep(".tool .lock{", ".tool .lock.tcnt{background:var(--pink);color:#fff}.tool[hidden]{display:none}\n.tool .lock{")
# ---- shop item + icon ----
rep("{id:'ball',", "{id:'treats',name:()=>'Treats',desc:'+10 · from your hand',cost:()=>10,buy(){ const first=!W.stat.treatsGot; W.stat.treats=(W.stat.treats||0)+10; W.stat.treatsGot=1; treatUI(); if(first){ closeModal(); setTool('treat'); } }},\n  {id:'ball',", 1)
rep("const IC={", "const IC={treats:'" + TREAT_SVG.replace("currentColor", "#4a3426").replace("currentColor", "#4a3426").replace("currentColor", "#4a3426") + "',")
# ---- tool switching: an empty bag opens the shop ----
rep("function setTool(t){ if(t==='laser'&&!W.laser){ lockTip(); return; }",
    "function setTool(t){ if(t==='laser'&&!W.laser){ lockTip(); return; } if(t==='treat'&&!(W.stat.treats>0)){ openShop(); return; }")
# ---- taps ----
rep("  if(W.tool==='wand'){ P.mode='wand'; wandDown(e); return; }",
    "  if(W.tool==='treat'){ if(!(hit&&hit.cat)){ const nc=nearCat(e,e.pointerType!=='mouse'); if(nc)hit=nc; } if(hit&&hit.cat){ P.mode='treat'; P.cat=hit.cat; return; } P.mode='pan'; groundAt(e,P.grab); handVis(); return; }\n"
    "  if(W.tool==='wand'){ P.mode='wand'; wandDown(e); return; }")
rep("  else if(P.mode==='wand')wandUp(e);",
    "  else if(P.mode==='wand')wandUp(e);\n  else if(P.mode==='treat'&&!P.moved)giveTreat(P.cat);")
# ---- the treat itself ----
rep("function landGlide(c,dt){",
    "/* ---------- treats ---------- */\n"
    "const TREAT_CD=60; const treatBits=[];\n"
    "function treatUI(){ const b=$('[data-tool=treat]'); if(!b)return; b.hidden=!W.stat.treatsGot; b.querySelector('.tcnt').textContent=W.stat.treats||0; if(W.tool==='treat'&&!(W.stat.treats>0))setTool('hand'); }\n"
    "function giveTreat(c){ if(!c||c.away>0||c.outside||c.leaving||c.carried)return; const top=c.g.position.clone().setY(1.25);\n"
    "  if(!(W.stat.treats>0)){ openShop(); return; }\n"
    "  if(['sleep','path','greet','bye','hiding','boop','litter','perch'].includes(c.state)){ showIcon(c,c.state==='sleep'?'zzz':'huff',1.2); return; }\n"
    "  if(W.time<(c.treatCD||0)){ setState(c,'idle',1.2); c.shake=0.5; showIcon(c,'huff',1.2); floatWorld(top,'Maybe later'); return; }\n"
    "  W.stat.treats--; W.stat.treatsGiven=(W.stat.treatsGiven||0)+1; c.treatCD=W.time+TREAT_CD; treatUI();\n"
    "  const p=c.g.position; c.heading=Math.atan2(camera.position.x-p.x,camera.position.z-p.z); setState(c,'treat',1.8); c.sit=false;\n"
    "  const s=c.s, hungry=s.full<50; s.full=Math.min(100,s.full+(hungry?20:10)); s.aff=Math.min(100,s.aff+(s.aff<40?7:s.aff<70?4:1.5)); /* shy cats warm up most */\n"
    "  const sc=c.g.scale.x, fx=Math.sin(c.heading), fz=Math.cos(c.heading), t=new THREE.Group(); t.position.set(p.x+fx*0.62*sc,0.04,p.z+fz*0.62*sc); t.rotation.y=c.heading+Math.PI/2;\n"
    "  t.add(mesh(G.sph,0xe8a25a,{s:[0.075,0.04,0.045],cast:false})); t.add(mesh(G.cone,0xd98d45,{p:[-0.08,0,0],r:[0,0,Math.PI/2],s:[0.045,0.05,0.025],cast:false})); scene.add(t); treatBits.push({g:t,c,t:0});\n"
    "  Snd.meow(1.45,0.35); spawnFx('h',p.clone().setY(0.9),s.aff<40?2:1); rec('treat',c.name); }\n"
    "function updateTreats(dt){ for(let i=treatBits.length-1;i>=0;i--){ const b=treatBits[i]; b.t+=dt; const k=clamp((b.t-0.3)/1.4,0,1); b.g.scale.setScalar(Math.max(0.01,1-k)); if(k>=1||b.c.state!=='treat'&&b.t>0.4){ scene.remove(b.g); treatBits.splice(i,1); } } }\n"
    "function landGlide(c,dt){")
# state: nibble (eating pose), then carry on
rep("case 'greet': case 'bye': break;", "case 'greet': case 'bye': break;\n    case 'treat': if(c.stT<=0){ setState(c,'idle',rand(1,2)); c.purr=Math.max(c.purr,0.6); } break;")
rep("st==='eat'){ hx=0.6;", "(st==='eat'||st==='treat')){ hx=0.6;")
rep("PIN_ST=['litter','eat',", "PIN_ST=['litter','eat','treat',")
# tick + badge refresh
rep("function updateFamilyMeshes(dt,t){ updateCars(dt);", "function updateFamilyMeshes(dt,t){ updateCars(dt); updateTreats(dt);")
rep("function hud(){ adayPill();", "function hud(){ adayPill(); treatUI();")
open(P, 'w', encoding='utf-8').write(s)
print('v282 applied')
s = s.replace("window.__wm={", "window.__wm={giveTreat,treatUI,", 1)
open(P, 'w', encoding='utf-8').write(s)
