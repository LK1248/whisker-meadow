# v477: the stats window has one fixed place; cars drive on into the mist; cats spread out over big meadows
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
crlf='\r\n' in s
if crlf: s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def cut(a,z,b):
    global s
    assert s.count(a)==1,a[:80]; i=s.index(a); j=s.index(z,i); s=s[:i]+b+s[j:]
# --- stats window: always the same corner, whatever the cat or the camera does
rep("#tag{position:fixed;left:0;top:0;","#tag{position:fixed;left:calc(10px + env(safe-area-inset-left,0px));top:calc(clamp(62px,15vh,130px) + env(safe-area-inset-top,0px));animation:tagIn .22s ease-out;")
rep("#tag .tn{font:600 15px","@keyframes tagIn{from{opacity:0;transform:translateX(-14px)}}\n#tag .tn{font:600 15px")
rep("{ tag.el.hidden=true; tag.px=null; return; }\n  const top=c.g.position.clone();","{ tag.el.hidden=true; return; }\n  const top=c.g.position.clone();")
cut("  const top=c.g.position.clone(); top.y+=1.25*c.g.scale.x+0.35; const s=toScreen(top); if(!s.ok){ tag.el.hidden=true;","  if(tag.lastC!==c){","  tag.el.hidden=false; /* one fixed place on the left: it never follows the cat or the camera */\n")
# --- cars: gone only once the mist has them
rep("function carLeave(car)","const MIST_X=175; /* past the far end of the mist from anywhere the camera can be */\nfunction carLeave(car)")
rep("else if(c.state==='out'){ c.speed=Math.min(8,c.speed+dt*4); p.x+=c.speed*dt*dr; if(p.x*dr>34){","else if(c.state==='out'){ c.speed=Math.min(p.x*dr>34?15:8,c.speed+dt*4); p.x+=c.speed*dt*dr; if(p.x*dr>34)c.first=false; if(p.x*dr>MIST_X){")
rep("{x:40*d,z:z0,fast:1}]","{x:(MIST_X+4)*d,z:z0,fast:1}]")
rep("c.speed=Math.min(w.fast?8:3,","c.speed=Math.min(w.fast?(p.x*dr>34?15:8):3,")
rep("if(!c.route.length||p.x*dr>34){","if(!c.route.length||p.x*dr>MIST_X){")
# --- cats: each has its own part of a big meadow for a while, and goes for things near it
rep("function explore(c,near){ const p=c.g.position; c.expCD=W.time+rand(110,230);","""/* toys, beds and trees: near ones much more often than ones across the meadow */
function pickNear(c,L){ if(LV().half<7.5||L.length<2)return pick(L); const p=c.g.position, w=L.map(i=>1/(1+Math.pow(dist2(i.pos,p)/7,2))); let r=Math.random()*w.reduce((a,b)=>a+b,0); for(let i=0;i<L.length;i++)if((r-=w[i])<=0)return L[i]; return L[L.length-1]; }
/* where a cat would rather be: the emptiest grass, counting the places other cats have picked */
function pickZone(c){ const p=c.g.position; let b=null, bv=1e9; for(let k=0;k<26;k++){ const q=rIn(1.5); if(!openGrass(q.x,q.z))continue; let v=rand(0,0.5)+Math.max(0,Math.hypot(q.x-p.x,q.z-p.z)-26)*0.03; for(const o of W.cats){ if(o===c||o.away>0||o.outside)continue; const z=o.zone||o.g.position, d=Math.hypot(z.x-q.x,z.z-q.z); if(d<10)v+=1-d/10; } if(v<bv){ bv=v; b=q; } } c.zone=b?{x:b.x,z:b.z}:null; c.zoneT=W.time+rand(200,420); }
function zoneFar(c){ if(LV().half<7.5||tutQuiet()||c.age<0.7&&c.mother)return 0; if(!c.zone||W.time>c.zoneT)pickZone(c); return c.zone?Math.hypot(c.zone.x-c.g.position.x,c.zone.z-c.g.position.z):0; }
function explore(c,near){ const p=c.g.position; c.expCD=W.time+rand(110,230);""")
rep("const b=nearest(items.filter(i=>i.kind==='ball'),c); if(b){ goTo","const b=nearest(items.filter(i=>i.kind==='ball'),c); if(b&&(LV().half<7.5||dist2(b.pos,p)<11||Math.random()<0.2)){ goTo")
rep("const t=pick(items.filter(i=>(CLIMB[i.kind])&&perchFree(i)>=0));","const t=pickNear(c,items.filter(i=>(CLIMB[i.kind])&&perchFree(i)>=0));")
rep("  if(c.age>0.3&&!lessonCat(c)){ const n=nearest(items.filter(i=>i.kind==='nip'),c);","  if(!lessonCat(c)&&zoneFar(c)>6&&Math.random()<0.75){ const q=c.zone; for(let k=0;k<4;k++){ const x=q.x+rand(-2.5,2.5), z=q.z+rand(-2.5,2.5); if(openGrass(x,z)){ goTo(c,x,z,'explore',{x,z}); return; } } } /* back to its own part of the meadow */\n  if(c.age>0.3&&!lessonCat(c)){ const n=nearest(items.filter(i=>i.kind==='nip'),c);")
rep("if(r<0.52&&W.time>45){ const b=pick(items.filter(i=>i.kind==='bed'&&!i.occupant));","if(r<0.52&&W.time>45){ const b=pickNear(c,items.filter(i=>i.kind==='bed'&&!i.occupant));")
rep("&&Math.random()<0.6&&!weather.raining){ const b=pick(items.filter(i=>i.kind==='bed'&&!i.occupant));","&&Math.random()<0.6&&!weather.raining){ const b=pickNear(c,items.filter(i=>i.kind==='bed'&&!i.occupant));")
rep("if(fr&&v>25&&fr.away<=0&&Math.random()<0.45){","if(fr&&v>25&&fr.away<=0&&Math.random()<(LV().half<7.5||dist2(fr.g.position,p)<10?0.45:0.12)){")
# --- rain: cats sit side by side under a roof, two rows of three, all looking the same way
rep("function shelterOf(p){","""const SH_X=[0,-0.7,0.7];
function shSitters(sh,me){ return W.cats.filter(o=>o!==me&&o.shS&&o.shS.sh===sh&&!o.carried&&!o.outside&&o.away<=0&&(o.state==='walk'?o.afterData===sh:shelterOf(o.g.position)===sh||o.state==='shelter'&&o.shelterAt===sh)); }
function shWay(sh,x,S){ /* room to walk in at the end of this column */ const X=sh.pos.x+x, Z=sh.pos.z+S*1.95; return inB(X,Z,0.45)&&!inPond(X,Z,0.3)&&(W.decoObst||[]).every(o=>Math.hypot(o[0]-X,o[1]-Z)>o[2]+0.35)&&items.every(o=>o===sh||o.kind==='ball'||o.kind==='nip'||(CLIMB[o.kind]?partsOf(o).every(q=>Math.hypot(q[0]-X,q[1]-Z)>q[2]+0.4&&Math.hypot(q[0]-X,q[1]-sh.pos.z-S*0.6)>q[2]+0.4):Math.hypot(o.pos.x-X,o.pos.z-Z)>(itemR(o)||0.4)+0.4)); }
function shPlan(c,sh){ /* a place in the rows: the far one in a column first, so nobody has to climb over anybody */ const L=shSitters(sh,c), T=sh.tier||W.tier.shelter||1, way=(x,S)=>shWay(sh,x,S); if(!L.length||!sh.rowS){ const n=S=>SH_X.filter(x=>way(x,S)).length; sh.rowS=T<3&&n(-1)>=n(1)?-1:1; } const S=sh.rowS;
  const zs=S<0?[0.5,-0.66]:[-0.66,0.5]; let b=null, bv=1e9; for(let i=0;i<3;i++){ if(!way(SH_X[i],S))continue; const C=L.filter(o=>o.shS.i===i); if(C.some(o=>o.shS.j===1))continue; const j=C.length?1:0; let v=j*0.5+(L.length?0:i?0.6:0)+rand(0,0.3); for(const o of L){ const near=Math.abs(SH_X[o.shS.i]-SH_X[i])<0.8&&o.shS.j===j; if(near)v-=0.5; if(near||o.shS.i===i)v-=Math.min(1.5,getBond(c,o)/40); } if(v<bv){ bv=v; b={sh,i,j,S,x:SH_X[i],z:zs[j]}; } } return b; }
function shGo(c,sh){ const q=c.shS=shPlan(c,sh); if(q)goTo(c,sh.pos.x+q.x,sh.pos.z+q.S*1.95,'shelter',sh); else goTo(c,sh.pos.x+rand(-.75,.75),sh.pos.z+rand(-.75,.75),'shelter',sh); }
function shSit(c,dt){ const q=c.shS; if(!q)return; if(q.sh.moving||!items.includes(q.sh)){ c.shS=null; c.speed=0; return; } const p=c.g.position, dx=q.sh.pos.x+q.x-p.x, dz=q.sh.pos.z+q.z-p.z, d=Math.hypot(dx,dz); if(d>4){ c.shS=null; return; }
  if(d>(q.in?0.22:0.07)){ q.in=false; q.t=(q.t||0)+dt; if(q.t>3.5){ /* somebody's in the way */ q.t=0; if(d<0.75||q.n){ q.x+=-dx; q.z+=-dz; q.in=true; c.speed=0; return; } const n=shPlan(c,q.sh); if(n){ n.n=1; c.shS=n; } else q.n=1; return; } const v=Math.min(1.1,0.25+d*1.6); if(d>0.3||!(Math.abs(angDiff(0,c.heading))<0.6))c.heading=angLerp(c.heading,Math.atan2(dx,dz),Math.min(1,dt*7)); p.x+=dx/d*Math.min(d,v*dt); p.z+=dz/d*Math.min(d,v*dt); c.speed=v; }
  else { q.in=true; q.t=0; c.speed=0; if(!(c.petT>0)&&Math.abs(angDiff(0,c.heading))>0.12)c.heading=angLerp(c.heading,0,Math.min(1,dt*3.5)); } }
function shOut(c){ const q=c.shS; c.shS=null; c.speed=0; if(!q)return false; const out=q.S<0&&q.j===1?-1:1, x=q.sh.pos.x+q.x*1.6+rand(-0.4,0.4), z=q.sh.pos.z+out*rand(2.2,3); if(!openGrass(x,z,0.3))return false; goTo(c,x,z,null); return true; }
function shelterOf(p){""")
rep("+shelterLoad(s,c)*2.2+(shelterLoad(s,c)>=4?8:0)","+shelterLoad(s,c)*0.5+(shPlan(c,s)?0:30)-(shSitters(s,c).some(o=>getBond(c,o)>=30)?5:0)")
rep("shelterLoad(here,c)>=4&&Math.random()<0.5)){ goTo(c,sh.pos.x+rand(-.75,.75),sh.pos.z+rand(-.75,.75),'shelter',sh); c.run=true; return; }","shelterLoad(here,c)>=6&&Math.random()<0.5)){ shGo(c,sh); c.run=true; return; } c.shelterAt=here; if(!c.shS||c.shS.sh!==here)c.shS=shPlan(c,here);")
rep("if(weather.raining)c.stT=rand(3,6); else setState(c,'idle',1); } break;","if(weather.raining)c.stT=rand(3,6); else if(c.shS&&c.shS.S>0&&c.shS.j===0&&!c.shS.w){ c.shS.w=1; c.stT=1.6; } else if(!shOut(c))setState(c,'idle',1); } else if(weather.raining&&!(c.hopT>0))shSit(c,dt); break;")
rep("st==='sleep'||st==='shelter'||(st==='hiding'&&!moving)","st==='sleep'||st==='shelter'&&!moving||(st==='hiding'&&!moving)")
rep("Math.round(LV().cap/4.4)","Math.round(LV().cap/6)")
# rain: a cat out on a long walk turns back for a roof within a couple of seconds
rep("    case 'walk': ","    case 'walk': if(weather.raining){ if((c.rnT=(c.rnT??rand(0.4,2.4))-dt)<0){ c.rnT=null; if((['explore','pond','play','scratch','nip'].includes(c.after)||c.after==='perch'&&c.afterData&&c.afterData.kind!=='oak')&&c.s.full>=28&&!c.outside&&!lessonCat(c)&&countItems('shelter')){ setState(c,'idle',0.05); break; } } } else c.rnT=null; ")
rep("case 'shelter': c.petT-=dt; if(c.dryT>0&&","case 'shelter': c.petT-=dt; if((!c.shS||c.shS.in)&&c.dryT>0&&")
# --- helpers go to cats near them first
rep("if(cand.length&&Math.random()<0.8){ cand.sort((a,b)=>a.s.aff-b.s.aff);","if(cand.length&&Math.random()<0.8){ const nr=cand.filter(c=>dist2(c.g.position,p)<12); if(nr.length>1)cand.splice(0,cand.length,...nr); cand.sort((a,b)=>a.s.aff-b.s.aff);")
rep("  const bowl=items.find(i=>i.kind==='bowl'&&i.portions<3&&(W.food>0||W.money>=8));","  const free=i=>!helpers.some(h=>h!==hp&&(h.task&&h.task.it===i||h.saved&&h.saved.task&&h.saved.task.it===i)), bowl=nearest(items.filter(i=>i.kind==='bowl'&&i.portions<3&&(W.food>0||W.money>=8)&&free(i)),{g:hp.g}); /* the nearest one nobody else is on */")
rep("  const lit=items.find(i=>i.kind==='litter'&&i.dirt>=2&&!i.occupant);","  const lit=nearest(items.filter(i=>i.kind==='litter'&&i.dirt>=2&&!i.occupant&&free(i)),{g:hp.g});")
# --- helpers: only kneel when what they came for is really in front of them
rep("function helperArrive(hp){\n  const tk=hp.task;\n","""function helperArrive(hp){
  const tk=hp.task;
  if(tk&&Math.hypot(hp.target.x-hp.g.position.x,hp.target.z-hp.g.position.z)>0.5){ /* time ran out on the way: keep going a while, then give up standing up */
    tk.ext=(tk.ext||0)+1; if(tk.ext<=(tk.kind==='pet'?1:3)){ hp.t=15; return; } if(tk.kind==='pet')helperDrop(hp,rand(1,2)); else { hp.task=null; hp.state='idle'; hp.t=rand(1,2); } return; }
  if(tk&&(tk.kind==='fill'&&tk.it.portions>=3||tk.kind==='scoop'&&tk.it.dirt<1)){ hp.task=null; hp.state='idle'; hp.t=rand(0.5,1.2); return; } /* somebody was quicker */
""")
rep("||c.outside||!['pet','flop'].includes(c.state))hp.t=Math.min(hp.t,0.5);","||c.outside||!['pet','flop'].includes(c.state)||dist2(c.g.position,p)>0.9+0.6*c.g.scale.x)hp.t=Math.min(hp.t,0.15);")
rep("window.__wm={","window.__wm={tag,tagFor,carLeave,carVisit,decide,shSitters,makeHelper,")
if crlf: s=s.replace('\n','\r\n')
open(p,'w',encoding='utf-8',newline='').write(s)
print('ok 477')
