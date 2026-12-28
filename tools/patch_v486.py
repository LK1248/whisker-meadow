"""v486: Rearrange, a shop item that puts everything in the meadow somewhere new: look at a layout, try another, pay only for the one you keep"""
import json
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --- placing: a mixed layout doesn't mind the cats (they step aside) and varies more
rep("if(kind&&k<1150&&W.cats.some(","if(placeMix&&gate2()&&Math.abs(x-GATE2_X)<1.6&&z<-LV().half+2)continue; if(kind&&!placeMix&&k<1150&&W.cats.some(")
rep("let placeWide=false;","let placeWide=false, placeMix=false;")
rep("return n+rand(0,0.05); }\nconst POST_H","return n+rand(0,placeMix?0.7:0.05); }\nconst POST_H")
# --- shop
rep("  {id:'gate2',lv:5,","  {id:'mix',lv:3,place:()=>mixStart(),name:()=>'Rearrange',desc:'New spots for everything · look before you pay',cost:()=>MIX_COST[W.level]||0,avail:()=>items.length>=4,buy(){}},\n  {id:'gate2',lv:5,")
rep("const IC={","const IC={mix:'<rect x=\"2.500\" y=\"3\" width=\"7\" height=\"7\" rx=\"2\" fill=\"#c9bfb2\"/><rect x=\"14.500\" y=\"14\" width=\"7\" height=\"7\" rx=\"2\" fill=\"#6cc36a\"/><path d=\"M13 5.500h3.500a2.500 2.500 0 0 1 2.500 2.500v2.500M11 18.500H7.500A2.500 2.500 0 0 1 5 16v-2.500\" fill=\"none\" stroke=\"#4a3426\" stroke-width=\"2\" stroke-linecap=\"round\"/><path d=\"M16.500 9.500L19 12l2.500-2.500M2.500 14.500L5 12l2.500 2.500\" fill=\"none\" stroke=\"#4a3426\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>',")
rep('</button></div><div id="oakBan" hidden>','</button></div><div id="mixBar" hidden><button id="mixNo" aria-label="Close">&times;</button><button id="mixAgain"></button><button id="mixGo"></button></div><div id="oakBan" hidden>')
rep("#oakBar{position:fixed;","#mixBar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(18px + env(safe-area-inset-bottom,0px));z-index:8;display:flex;gap:9px;align-items:center}#mixBar[hidden]{display:none}#mixBar button{min-height:58px;border-radius:29px;font:600 19px var(--display);box-shadow:0 4px 14px rgba(74,52,38,.25);background:#fff;color:var(--ink);display:flex;align-items:center;justify-content:center;gap:7px;white-space:nowrap;padding:0 18px 0 13px}#mixBar #mixNo{width:58px;flex:none;padding:0;font-size:28px}#mixBar #mixGo{background:#6cc36a;color:#fff}#mixBar #mixGo:disabled{background:#d8d0c6;color:#9c8877}\n#oakBar{position:fixed;")
rep("body.placing .dock,","body.placing #family,body.placing #goalStrip,body.placing .dock,")
# --- the preview itself
rep("/* the party */\n","""/* ---- Rearrange: the same things in new places. The layout on offer stands there in see-through green, today's fades to white ---- */
const MIX_COST=[0,0,0,150,300,500,800,1200,1800], MIX_ORDER=['oak','shelter','gym','tree','spa','nip','bed','litter','bowl','post','ball']; let MIX=null;
function mixLayout(){ /* a whole new set of places, one thing after the other, big ones first */ const all=items.slice(); let best=null; const t0=performance.now();
  try{ placeWide=placeMix=true; for(let n=0;n<4&&!(best&&!best.bad)&&(!n||performance.now()-t0<350);n++){ items.length=0; const L=[]; let bad=0;
    for(const it of all.slice().sort((a,b)=>MIX_ORDER.indexOf(a.kind)-MIX_ORDER.indexOf(b.kind)||Math.random()-0.5)){ let q=null;
      if(it.kind==='oak'){ const far=[]; for(let k=0;k<600&&far.length<6;k++){ const r=rIn(3.5); if(oakOk(r.x,r.z)&&!(W.decoObst||[]).some(o=>Math.hypot(o[0]-r.x,o[1]-r.z)<o[2]+3.1)&&!(W.lures||[]).some(l=>Math.hypot(l.x-r.x,l.z-r.z)<l.R+3.2))far.push(r); } far.sort((a,b)=>dist2(b,it.pos)-dist2(a,it.pos)); q=far.length?far[Math.floor(Math.random()*Math.min(3,far.length))]:it.pos; /* really somewhere else */ }
      else q=placeFor(it.kind); const pos=new V3(q.x,0,q.z); if(it.kind!=='oak'&&gapAt(it.kind,pos.x,pos.z)<0)bad++; items.push({kind:it.kind,tier:it.tier,size:it.size,posts:it.posts,mesh:it.mesh,pos}); L.push([it,pos]); }
    if(!best||bad<best.bad)best={L,bad}; } }
  finally{ items.length=0; for(const it of all)items.push(it); placeWide=placeMix=false; } return best; }
function mixCopy(o,mat){ /* shape only */ const q=o.isMesh?new THREE.Mesh(o.geometry,mat):new THREE.Group(); q.raycast=()=>{}; q.position.copy(o.position); q.quaternion.copy(o.quaternion); q.scale.copy(o.scale); q.visible=o.visible&&!o.isSprite; for(const k of o.children)if(!k.isSprite)q.add(mixCopy(k,mat)); return q; }
function mixGhosts(){ const M=MIX; if(M.g)scene.remove(M.g); M.g=new THREE.Group(); for(const [it,p] of M.lay.L){ const g=mixCopy(it.mesh,M.green); g.position.set(p.x,0,p.z); g.scale.set(1,1,1); M.g.add(g);
    const r=it.kind==='shelter'?1.75:footR(it.kind)+0.25, d=new THREE.Mesh(M.disc,M.pad), e=new THREE.Mesh(M.rim,M.edge); for(const o of [d,e]){ o.rotation.x=-Math.PI/2; o.position.set(p.x,o===d?0.04:0.05,p.z); o.scale.setScalar(r); o.raycast=()=>{}; M.g.add(o); } }
  scene.add(M.g); M.t=0; }
function mixFade(on){ /* what stands there now goes pale and see-through, and back */ const M=MIX; if(on){ M.was=[]; const pale=new Map(); for(const it of items)it.mesh.traverse(o=>{ if(!o.material||Array.isArray(o.material))return; M.was.push([o,o.material,o.castShadow]); let m=pale.get(o.material); if(!m){ m=o.material.clone(); if(m.color)m.color.lerp(new THREE.Color(0xffffff),0.72); m.transparent=true; m.opacity=0.42*(o.material.opacity??1); pale.set(o.material,m); } o.material=m; o.castShadow=false; }); M.pale=pale; return; }
  for(const [o,m,sh] of M.was){ o.material=m; o.castShadow=sh; } for(const m of M.pale.values())m.dispose(); for(const it of items){ if(it.kind==='bowl')updateBowl(it); if(it.kind==='litter')updateLitter(it); } }
function mixStart(){ if(MIX||OPL.it||W.money<MIX_COST[W.level])return; closeModal(); leaveClose(false); tag.c=null; const lay=mixLayout(); if(!lay)return; MIX={lay,t:0,tries:1,cost:MIX_COST[W.level],lv:W.level,green:new THREE.MeshLambertMaterial({color:0x5fdc92,emissive:0x2f9f5c,emissiveIntensity:0.4,transparent:true,opacity:0.74}),pad:new THREE.MeshBasicMaterial({color:0x7ed99a,transparent:true,opacity:0.3,depthWrite:false}),edge:new THREE.MeshBasicMaterial({color:0x7ed99a,transparent:true,opacity:0.85,depthWrite:false}),disc:new THREE.CircleGeometry(1,36),rim:new THREE.RingGeometry(0.9,1,40)};
  mixGhosts(); mixFade(true); $('#mixAgain').innerHTML=`${hIco(IC.mix,28)}<span>Try another</span>`; $('#mixGo').innerHTML=`<svg viewBox="0 0 24 24" width="24" height="24"><path d="M5 12.500l4.500 4.500L19 7.500" fill="none" stroke="currentColor" stroke-width="3.400" stroke-linecap="round" stroke-linejoin="round"/></svg><span>$${MIX.cost}</span>`; $('#mixGo').setAttribute('aria-label','Rearrange'); $('#mixBar').hidden=false; document.body.classList.add('placing');
  P.mode=null; cam.focus=null; const B=bnd(); W.oakCam={x0:cam.target.x,z0:cam.target.z,w0:cam.want,x:(B.x0+B.x1)/2,z:(B.z0+B.z1)/2,w:LV().zoom,t:0,dur:1.8}; Snd.pop(); rec('mix','look'); }
function mixAgain(){ const M=MIX; if(!M)return; const lay=mixLayout(); if(lay)M.lay=lay; M.tries++; mixGhosts(); Snd.pop(); }
function mixEnd(){ const M=MIX; if(!M)return; mixFade(false); MIX=null; scene.remove(M.g); for(const k of ['green','pad','edge','disc','rim'])M[k].dispose(); $('#mixBar').hidden=true; document.body.classList.remove('placing'); W.oakCam=null; }
function mixBuy(){ const M=MIX; if(!M)return; const lay=M.lay.L; if(W.money<M.cost){ mixEnd(); return; } mixEnd(); W.money-=M.cost; W.stat.buys++; const own=new Set(lay.map(q=>q[0]));
  for(const c of W.cats){ const on=own.has(c.useItem), to=own.has(c.afterData)||own.has(c.nextPlay)||own.has(c.afterData&&c.afterData.it); if(!on&&!to&&c.state!=='shelter')continue; c.nextPlay=null; c.perchGo=null; c.oakCall=0; c.oakWant=null; c.shS=null; c.shelterAt=null; if(c.carried){ c.useItem=null; continue; } if(on||['walk','play','idle','shelter'].includes(c.state)){ setState(c,'idle',rand(0.5,2)); c.after=null; c.afterData=null; if(c.g.parent===scene){ c.landTo=null; c.hopT=0; c.g.position.y=0; } } }
  for(const hp of helpers)if(hp.task&&own.has(hp.task.it)||hp.state==='reach')helperDrop(hp,1);
  for(const [it,p] of lay){ it.occupant=null; if(it.occ)it.occ=it.occ.map(()=>null); it.pos.set(p.x,0,p.z); if(it.vel)it.vel.set(0,0,0); it.boing=1; spawnFx('dust',p.clone().setY(0.12),it.kind==='oak'?8:2,it.kind==='oak'?2:0.5,0.3); }
  freeCats(); for(const it of items)if(it.kind==='shelter'||it.kind==='tree'||it.kind==='oak')spawnFx('spark',it.pos.clone().setY(1.4),4,0.8); Snd.coin(); Snd.chime(); hud(); rec('mix','kept after '+M.tries); saveGame(); }
function mixTick(dt){ const M=MIX; if(!M)return; if(!$('#modal').hidden||W.level!==M.lv){ mixEnd(); return; } M.t+=dt; camMine(); M.g.position.y=0.05+0.05*Math.sin(M.t*2.6); const u=clamp(M.t/0.35,0,1); M.green.opacity=0.74*u; M.pad.opacity=0.3*u; const b=$('#mixGo'), no=W.money<M.cost; if(b.disabled!==no)b.disabled=no; }
$('#mixNo').onclick=()=>{ Snd.pop(); mixEnd(); }; $('#mixAgain').onclick=mixAgain; $('#mixGo').onclick=mixBuy;
/* the party */
""")
rep("  oakPlaceTick(dt); oakPartyTick(dt);","  oakPlaceTick(dt); mixTick(dt); oakPartyTick(dt);")
# --- while looking: the finger only moves the view, nothing new starts
rep("  if(OPL.it){ const p=oakGrab(e)?","  if(MIX){ P.mode='pan'; groundAt(e,P.grab); handVis(); return; }\n  if(OPL.it){ const p=oakGrab(e)?")
rep("  if(OPL.it&&(P.mode==='pan'||P.mode==='oakDrag')){","  if(MIX&&P.mode==='pan'){ S.cat=null; P.mode=null; handVis(); return; }\n  if(OPL.it&&(P.mode==='pan'||P.mode==='oakDrag')){")
rep("if(OPL.it)oakPlaceEnd(); userClose();","if(OPL.it)oakPlaceEnd(); mixEnd(); userClose();")
rep("function uiUp(){ return !!OPL.it||","function uiUp(){ return !!OPL.it||!!MIX||")
rep("function eventOn(){ return !!OPL.it||","function eventOn(){ return !!OPL.it||!!MIX||")
rep("window.__wm={","window.__wm={mixStart,mixAgain,mixBuy,mixEnd,mixLayout,getMix:()=>MIX,gapAt,")
# --- words
a=s.index("const I18N=")+len("const I18N="); d,n=json.JSONDecoder().raw_decode(s[a:])
new={"Rearrange":["סידור מחדש","Réaménager","Перестановка","Riordina","재배치","もようがえ"],
"New spots for everything · look before you pay":["מקום חדש לכל דבר · קודם רואים, אחר כך משלמים","Tout change de place · regardez avant de payer","Всё на новых местах · сначала посмотрите, потом платите","Un posto nuovo per tutto · guarda prima di pagare","모든 물건을 새 자리로 · 먼저 보고 결정해요","ぜんぶ新しい場所へ・見てから決められる"],
"Try another":["לנסות אחר","Un autre","Другой","Un altro","다른 배치","ほかの配置"]}
for k in new: assert k not in d,k
d.update(new); s=s[:a]+json.dumps(d,ensure_ascii=False)+s[a+n:]
open(P,'w',encoding='utf-8',newline='').write(s.replace('\n','\r\n') if crlf else s); print('ok 486')
