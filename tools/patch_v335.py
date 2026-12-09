# v335: bonding-lesson pick-up variants to compare (?pt=ring|ghost|cat|lift), bigger ring pulse
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
C="pl.stage==='carry'"; CL="(pl.stage==='carry'||pl.stage==='lift')"
# every carry check also covers the lift stage, except the drop check (handled separately)
rep("if(pl.stage==='carry'&&W.stat.drops>pl.lastDrop&&!held){","if(PLDROP&&W.stat.drops>pl.lastDrop&&!held){")
s=s.replace(C,CL)
rep("if(PLDROP&&","if(pl.stage==='carry'&&")
# variant choice
rep("const pl={a:null,b:null,t:0,stage:'',lastDrop:0};",
"""const pl={a:null,b:null,t:0,stage:'',lastDrop:0};
// which pick-up demo the bonding lesson shows (being compared): ring = hand + ring, ghost = hand + see-through cat lifted along, cat = see-through cat only, lift = a pick-up-only step first
let PT_VAR=((location.search+location.hash).match(/[?&#]pt=(ring|ghost|cat|lift)/)||[])[1]||localStorage.getItem('wmPT')||'ghost';
function setPT(v){ PT_VAR=v; try{ localStorage.setItem('wmPT',v); }catch(e){} }
function ghostCat(c){ const ud=[]; c.g.traverse(o=>{ ud.push([o,o.userData]); o.userData={}; }); let g; try{ g=c.g.clone(true); } finally{ for(const [o,u] of ud)o.userData=u; } const kill=[]; /* userData holds links back to the cat, which clone() can't copy */ g.traverse(o=>{ if(o.isSprite){ kill.push(o); return; } o.castShadow=false; if(o.material){ const f=m=>{ m=m.clone(); m.transparent=true; m.opacity=0; m.depthWrite=false; return m; }; o.material=Array.isArray(o.material)?o.material.map(f):f(o.material); } });
  kill.forEach(o=>o.parent&&o.parent.remove(o));
  /* depth-only copy drawn first, so only the ghost's outer surface shows (no inner parts through each other) */
  const d=g.clone(true); d.position.set(0,0,0); d.rotation.set(0,0,0); d.scale.set(1,1,1); d.traverse(o=>{ if(o.material){ o.material=[].concat(o.material).map(()=>new THREE.MeshBasicMaterial({colorWrite:false,transparent:true})); if(o.material.length===1)o.material=o.material[0]; o.renderOrder=1; } }); d.userData.pre=true;
  g.traverse(o=>{ if(o.material)o.renderOrder=2; }); g.add(d); g.visible=false; scene.add(g); return g; }
function dropGhostCat(){ if(!pl.gc)return; scene.remove(pl.gc); pl.gc.traverse(o=>{ if(o.material)[].concat(o.material).forEach(m=>m.dispose()); }); pl.gc=null; }""")
# start: lift stage first for the 'lift' variant; ghost cat for ghost/cat
rep("Object.assign(pl,{a,b,t:0,stage:'carry',","Object.assign(pl,{a,b,t:0,stage:PT_VAR==='lift'?'lift':'carry',")
rep("""gh.classList.remove('tap'); gh.insertAdjacentHTML('beforeend','<div class="gRing"></div>'); $('#pips').innerHTML=PAIR_EQ; return true; }""",
"""gh.classList.remove('tap'); gh.insertAdjacentHTML('beforeend','<div class="gRing"></div>'); $('#pips').innerHTML=PAIR_EQ;
  dropGhostCat(); if(PT_VAR==='ghost'||PT_VAR==='cat')pl.gc=ghostCat(a); gh.querySelector('svg').style.visibility=PT_VAR==='cat'?'hidden':''; return true; }""")
rep("function endPairTut(ok){ const {a,b}=pl; if(!a)return;","function endPairTut(ok){ const {a,b}=pl; if(!a)return; dropGhostCat();")
# lift stage done: picked up and set down -> on to the carry stage
rep("if(pl.stage==='carry'&&W.stat.drops>pl.lastDrop&&!held){",
"if(pl.stage==='lift'&&W.stat.drops>pl.lastDrop&&!held){ pl.lastDrop=W.stat.drops; pl.stage='carry'; pl.t=0; Snd.chime&&Snd.chime(); }\n  if(pl.stage==='carry'&&W.stat.drops>pl.lastDrop&&!held){")
rep("if(o&&dist2(o.g.position,d.g.position)<1.9){ pl.stage='watch';","if(o&&dist2(o.g.position,d.g.position)<1.9){ dropGhostCat(); pl.stage='watch';")
# animation
rep("if(carried){ // already holding one: point at the other cat",
"if(pl.gc)pl.gc.visible=false;\n    if(carried&&pl.stage==='lift'){ gh.style.opacity=0; }\n    else if(carried){ // already holding one: point at the other cat")
rep("const cyc=pl.t%6.2; let x=sa.x,y=sa.y,sc=1;","const lift1=pl.stage==='lift', cyc=pl.t%6.2; let x=sa.x,y=sa.y,sc=1;")
rep("gr.style.transform=`scale(${1+0.35*pu})`; gr.style.filter=pu?`brightness(${1+0.5*pu}) drop-shadow(0 0 ${8*pu}px #ff7aa8)`:'';",
    "gr.style.transform=`scale(${1+0.75*pu})`; gr.style.filter=pu?`brightness(${1+0.5*pu}) drop-shadow(0 0 ${12*pu}px #ff7aa8)`:'';")
rep("const ss=(a,b)=>{ const k=clamp((cyc-a)/(b-a),0,1); return k*k*(3-2*k); }, lift=ss(2.1,3.0)*(1-ss(5.1,5.5))*55, e=ss(3.3,5.1);",
    "const ss=(a,b)=>{ const k=clamp((cyc-a)/(b-a),0,1); return k*k*(3-2*k); }, lift=ss(2.1,3.0)*(1-ss(5.1,5.5))*55, e=lift1?0:ss(3.3,5.1); /* lift step: up, hold, back down in place */")
rep("gh.style.opacity=cyc>5.7?Math.max(0,1-(cyc-5.7)/0.5)*0.9:0.9; gh.style.transform=`translate(${x-30}px,${y-40}px) scale(${sc})`; } }",
"""gh.style.opacity=cyc>5.7?Math.max(0,1-(cyc-5.7)/0.5)*0.9:0.9; gh.style.transform=`translate(${x-30}px,${y-40}px) scale(${sc})`;
      if(pl.gc){ const on=cyc>=1.8&&cyc<5.5; pl.gc.visible=on; if(on){ const up=toScreen(new V3(pa.x,1.5,pa.z)), ppu=Math.max(1,sa.y-up.y), gp=pa.clone().lerp(pb,e); gp.y=lift/ppu; pl.gc.position.copy(gp); pl.gc.rotation.copy(a.g.rotation); pl.gc.scale.copy(a.g.scale);
        const op=0.55*ss(1.8,2.1)*(1-ss(5.1,5.5)); pl.gc.traverse(m=>{ if(m.material&&m.renderOrder===2)[].concat(m.material).forEach(q=>q.opacity=op); }); } } } }""")
# dev panel + test hooks
rep("['Family',()=>{ if(!W.family)spawnFamily(); }],","['Pick-up demo: '+PT_VAR,function(){ const o=['ring','ghost','cat','lift']; setPT(o[(o.indexOf(PT_VAR)+1)%4]); this.textContent='Pick-up demo: '+PT_VAR; }],['Family',()=>{ if(!W.family)spawnFamily(); }],")
rep("b.onclick=e=>{ e.stopPropagation(); f(); hud(); };","b.onclick=e=>{ e.stopPropagation(); f.call(b); hud(); };")
rep(",readyHome,homeLock,setTool,",",readyHome,homeLock,setPT,pl,startPairTut,endPairTut,setTool,")
io.open(p,'w',encoding='utf8').write(s); print('ok')
# TEMP while comparing: A/B/C/D switch shown during the bonding lesson (restarts it with that demo)
s=io.open(p,encoding='utf8').read()
rep("#introSkip{transition:opacity .8s}","#introSkip{transition:opacity .8s}\n#ptPick{position:fixed;left:50%;bottom:calc(96px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:30;display:flex;gap:6px}\n#ptPick button{width:40px;height:34px;border:0;border-radius:10px;background:rgba(255,255,255,.85);color:#6a4a3a;font:700 16px Fredoka,sans-serif;box-shadow:0 2px 6px rgba(0,0,0,.2)}\n#ptPick button.on{background:var(--pink);color:#fff}")
rep("function endPairTut(ok){ const {a,b}=pl; if(!a)return; dropGhostCat();","function endPairTut(ok){ const {a,b}=pl; if(!a)return; dropGhostCat(); $('#ptPick')&&$('#ptPick').remove();")
rep("gh.querySelector('svg').style.visibility=PT_VAR==='cat'?'hidden':''; return true; }",
"""gh.querySelector('svg').style.visibility=PT_VAR==='cat'?'hidden':''; ptPicker(); return true; }
function ptPicker(){ $('#ptPick')&&$('#ptPick').remove(); const d=document.createElement('div'); d.id='ptPick'; const V=['ring','ghost','cat','lift'];
  V.forEach((v,i)=>{ const b=document.createElement('button'); b.textContent='ABCD'[i]; if(v===PT_VAR)b.className='on'; b.onclick=e=>{ e.stopPropagation(); setPT(v); endPairTut(false); pl.done=false; startPairTut(); }; d.appendChild(b); }); document.body.appendChild(d); }""")
io.open(p,'w',encoding='utf8').write(s); print('ok2')
