"""v389: a second entrance for big meadows (East wing and up).
- A second gate in the front fence at x=GATE2_X with its own arch, swing and driveway. Its cars come from the east on the
  far lane, so the two lines never block each other.
- Cars pick the line: an arriving car goes to the shorter line; if they are equal, it goes to the first gate (by the cottage).
- On Adoption Day, while one family is being served, the next family drives to the other gate, walks in and waits there.
  When the first family leaves, the waiting one is served right away (no drive and walk in between).
- Only one family talks to you at a time, as before."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)

# ---- helpers ----
rep("""let gateHinge=null, gateOpen=0;""","""let gateHinge=null, gateOpen=0, gate2Hinge=null, gate2Open=0;""")
rep("""function clampX(x,m){""","""const GATE2_X=8; function gate2(){ return W.level>=5; } /* big meadows get a second entrance */
function doorX(gx){ return gx?gx+3.6:-3.6; } /* where that gate's car stops and the walkway meets the road */
function laneZ(gx,h){ return gx?-h-9.9:-h-9.1; } /* gate 2 cars use the far lane, coming from the east */
function famGx(f){ return f&&f.gx||0; }
function clampX(x,m){""")

# ---- routes for people ----
rep("""function routeIn(h,i,n){ const gx=(i-(n-1)/2)*0.65, ox=(i-(n-1)/2)*0.6; /* each person keeps their own lane */ return [new V3(-3.6+ox,0,-h-8.3),new V3(-3.6+ox,0,-h-2.9-ox*0.5),new V3(gx,0,-h-1.05)]; }
function routeOut(h,i,n=3){ const ox=(i-(n-1)/2)*0.6; return [new V3(-3.6+ox,0,-h-2.9+ox*0.5),new V3(-3.6+ox,0,-h-8.3)]; }""",
"""function routeIn(h,i,n,G=0){ const gx=(i-(n-1)/2)*0.65, ox=(i-(n-1)/2)*0.6, D=doorX(G); /* each person keeps their own lane */ return [new V3(D+ox,0,-h-8.3),new V3(D+ox,0,-h-2.9-ox*0.5),new V3(G+gx,0,-h-1.05)]; }
function routeOut(h,i,n=3,G=0){ const ox=(i-(n-1)/2)*0.6, D=doorX(G), r=[new V3(D+ox,0,-h-2.9+ox*0.5),new V3(D+ox,0,-h-8.3)]; if(G)r.push(new V3(D+ox,0,-h-9.3)); return r; } /* gate 2: across the near lane to the car */""")

# ---- cars ----
rep("""function carVisit(onPark){ const h=LV().half, c=makeCar(); c.g.position.set(-30,0,-h-9.1); c.g.rotation.y=Math.PI/2; scene.add(c.g);
  const car=Object.assign(c,{state:'in',stopX:-3.6,onPark,speed:7}); cars.push(car); return car; }""",
"""function carVisit(onPark,G=0){ const h=LV().half, c=makeCar(), dir=G?-1:1; c.g.position.set(-30*dir,0,laneZ(G,h)); c.g.rotation.y=Math.PI/2*dir; scene.add(c.g);
  const car=Object.assign(c,{state:'in',stopX:doorX(G),onPark,speed:7,dir,gx:G}); cars.push(car); return car; }""")
rep("""const carQ=[]; let qT=20; const Q_X=i=>-3.6-2.6*(i+1);
function queueCar(){ const c=carVisit(null); c.stopX=Q_X(carQ.length); c.queued=true; carQ.push(c); rec('aday','queue '+carQ.length); }""",
"""const carQ=[]; let qT=20; const Q_X=(i,G=0)=>doorX(G)-2.6*(i+1)*(G?-1:1);
function lineLen(G){ return (famGx(W.family)===G&&W.family?1:0)+(W.fam2&&famGx(W.fam2)===G?1:0)+carQ.filter(c=>c.gx===G).length; }
function pickLine(){ if(!gate2())return 0; return lineLen(GATE2_X)<lineLen(0)?GATE2_X:0; } /* the shorter line; if equal, the first gate */
function requeue(){ for(const G of [0,GATE2_X]){ const q=carQ.filter(c=>c.gx===G); q.forEach((c,i)=>{ c.stopX=Q_X(i,G); c.state='in'; }); } } /* everyone in a line moves up */
function queueCar(){ const G=pickLine(), c=carVisit(null,G); c.queued=true; carQ.push(c); requeue(); rec('aday','queue '+carQ.length+' gate '+(G?2:1)); }""")
rep("""function queueLeave(){ if(!carQ.length)return; carQ.slice().sort((a,b)=>a.g.position.x-b.g.position.x).forEach((c,i)=>{ const p=c.g.position, x0=p.x, z0=p.z, zL=z0-1.1; /* back up, pull out, pass, merge back */
    c.state='exit'; c.wait=0.6+i*1.8; c.speed=0; c.queued=false; c.route=[{x:x0-1.1,z:z0,rev:1},{x:x0+1.3,z:zL},{x:-1.0,z:zL},{x:2.8,z:z0},{x:40,z:z0,fast:1}]; }); carQ.length=0;""",
"""function queueLeave(){ if(!carQ.length)return; carQ.slice().sort((a,b)=>a.g.position.x*(a.dir||1)-b.g.position.x*(b.dir||1)).forEach((c,i)=>{ const p=c.g.position, x0=p.x, z0=p.z, d=c.dir||1, S=doorX(c.gx||0), zL=z0-1.1*d; /* back up, pull out, pass, merge back */
    c.state='exit'; c.wait=0.6+i*1.8; c.speed=0; c.queued=false; c.route=[{x:x0-1.1*d,z:z0,rev:1},{x:x0+1.3*d,z:zL},{x:S+2.6*d,z:zL},{x:S+6.4*d,z:z0},{x:40*d,z:z0,fast:1}]; }); carQ.length=0;""")
rep("""  if(c.state==='in'){ const d=c.stopX-p.x; c.speed=Math.min(7,Math.max(0.4,d*1.6)); p.x+=c.speed*dt;
    for(const o of cars){ if(o===c||o.state==='exit')continue; const q=o.g.position; if(q.x>p.x+0.01&&Math.abs(q.z-p.z)<0.6&&p.x>q.x-2.5){ p.x=q.x-2.5; c.speed=0; } }""",
"""  const dr=c.dir||1;
  if(c.state==='in'){ const d=(c.stopX-p.x)*dr; c.speed=Math.min(7,Math.max(0.4,d*1.6)); p.x+=c.speed*dt*dr;
    for(const o of cars){ if(o===c||o.state==='exit')continue; const q=o.g.position, ahead=(q.x-p.x)*dr; if(ahead>0.01&&Math.abs(q.z-p.z)<0.6&&ahead<2.5){ p.x=q.x-2.5*dr; c.speed=0; } }""")
rep("""  else if(c.state==='out'){ c.speed=Math.min(8,c.speed+dt*4); p.x+=c.speed*dt; if(p.x>34){""","""  else if(c.state==='out'){ c.speed=Math.min(8,c.speed+dt*4); p.x+=c.speed*dt*dr; if(p.x*dr>34){""")
rep("""if(d<0.6||(!w.fast&&p.x>w.x+0.3))c.route.shift(); }
      if(!c.route.length||p.x>34){""","""if(d<0.6||(!w.fast&&(p.x-w.x)*dr>0.3))c.route.shift(); }
      if(!c.route.length||p.x*dr>34){""")

# ---- families: which gate ----
rep("""function spawnFamily(){ const ready=W.cats.filter(readyHome); if(!ready.length)return; const h=LV().half; rec('family',`arrive, ${ready.length} ready | ${holdWhy()}`);""",
"""function spawnFamily(G0,second){ const ready=W.cats.filter(readyHome); if(!ready.length)return; const h=LV().half; rec('family',`arrive, ${ready.length} ready | ${holdWhy()}`+(second?' | waits at gate '+(G0?2:1):''));
  const G=G0??(W.homes.length?pickLine():0); /* the first family always uses the first gate */""")
rep("""m.g.visible=false; m.g.position.set(-3.6+(i-(n-1)/2)*0.6,0,-h-8.3);""","""m.g.visible=false; m.g.position.set(doorX(G)+(i-(n-1)/2)*0.6,0,G?-h-9.3:-h-8.3);""")
rep("""  const onPark=()=>{ members.forEach((m,i)=>{ m.g.visible=true; m.route=routeIn(h,i,n); }); }; let car;
  if(carQ.length){ car=carQ.shift(); car.queued=false; car.onPark=onPark; car.stopX=-3.6; car.state='in'; carQ.forEach((q,i)=>{ q.stopX=Q_X(i); q.state='in'; }); } /* the next car in line moves up */
  else car=carVisit(onPark);
  W.family={members,want,tries:0,t:0,name:pick(FAM_NAMES),state:'arrive',car,atGate:false}; $('#family').hidden=true; }""",
"""  const onPark=()=>{ members.forEach((m,i)=>{ m.g.visible=true; m.route=routeIn(LV().half,i,n,G); }); }; let car; const qi=carQ.findIndex(c=>(c.gx||0)===G);
  if(qi>=0){ car=carQ.splice(qi,1)[0]; car.queued=false; car.onPark=onPark; car.stopX=doorX(G); car.state='in'; requeue(); } /* the next car in that line moves up */
  else car=carVisit(onPark,G);
  const fam={members,want,tries:0,t:0,name:pick(FAM_NAMES),state:'arrive',car,atGate:false,gx:G}; if(second){ W.fam2=fam; return; } W.family=fam; $('#family').hidden=true; }
function fam2Ok(){ const f=W.family, A=W.stat.aday; return !!(gate2()&&f&&!W.fam2&&A&&A.t>0&&adayOpen()&&!['bye','leaving'].includes(f.state)&&W.cats.filter(readyHome).length>=2&&W.cats.length-2>adayFloor()); }""")
rep("""function removeFamily(){ const f=W.family; if(!f)return; for(const m of f.members)scene.remove(m.g); if(f.first&&f.car)f.car.first=true; carLeave(f.car); W.family=null; W.pickHome=false; $('#family').hidden=true; visitT=rand(110,160); }""",
"""function removeFamily(){ const f=W.family; if(!f)return; for(const m of f.members)scene.remove(m.g); if(f.first&&f.car)f.car.first=true; carLeave(f.car); W.family=null; W.pickHome=false; $('#family').hidden=true; visitT=rand(110,160);
  if(W.fam2){ W.family=W.fam2; W.fam2=null; W.family.t=0; rec('family','next in line, gate '+(W.family.gx?2:1)); } } /* the family waiting at the other gate is next */""")
rep("""f.members.forEach((m,i)=>{ m.kneel=false; m.g.visible=true; m.route=routeOut(h,i,f.members.length); });""","""f.members.forEach((m,i)=>{ m.kneel=false; m.g.visible=true; m.route=routeOut(h,i,f.members.length,famGx(f)); });""")
rep("""walkTo(c,f.mate?-0.6:rand(-.2,.2),-LV().half+0.85,'greet',0.9); if(f.mate){ tag.c=null; walkTo(f.mate,0.95,-LV().half+0.95,'greet',0.9); }""",
"""const G=famGx(f); walkTo(c,G+(f.mate?-0.6:rand(-.2,.2)),-LV().half+0.85,'greet',0.9); if(f.mate){ tag.c=null; walkTo(f.mate,G+0.95,-LV().half+0.95,'greet',0.9); }""")
rep("""function backFromGate(c){ walkTo(c,rand(-1,1),-LV().half+2.6,'back',1); }""","""function backFromGate(c){ walkTo(c,famGx(W.family)+rand(-1,1),-LV().half+2.6,'back',1); }""")
rep("""        if(f.catsGo&&k.state!=='path')walkPath(k,[new V3(rand(-.2,.2),0,-h-0.9),new V3(-3.6,0,-h-2.9),new V3(-3.6,0,-h-8.2)],'out',f.first?0.935:0.85); }
      if(f.byeT>3.2&&!f.walking){ f.walking=true; f.members.forEach((m,i)=>m.route=routeOut(h,i,f.members.length)); }
      if(f.walking&&!f.catsGo&&f.byeT>4.2){ f.catsGo=true; const two=f.cats.length>1; f.cats.forEach((k,i)=>{ const o=i*0.6, gx=two?(i?0.24:-0.24):rand(-.15,.15); walkPath(k,[new V3(gx,0,-h+0.3),new V3(gx,0,-h-0.9-o*0.4),new V3(-3.6+o,0,-h-2.9-o*0.3),new V3(-3.6+o,0,-h-8.2)],'out',f.first?0.935:0.85); }); }""",
"""        if(f.catsGo&&k.state!=='path'){ const G=famGx(f), D=doorX(G); walkPath(k,[new V3(G+rand(-.2,.2),0,-h-0.9),new V3(D,0,-h-2.9),new V3(D,0,G?-h-9.2:-h-8.2)],'out',f.first?0.935:0.85); } }
      if(f.byeT>3.2&&!f.walking){ f.walking=true; f.members.forEach((m,i)=>m.route=routeOut(h,i,f.members.length,famGx(f))); }
      if(f.walking&&!f.catsGo&&f.byeT>4.2){ f.catsGo=true; const two=f.cats.length>1, G=famGx(f), D=doorX(G); f.cats.forEach((k,i)=>{ const o=i*0.6, gx=G+(two?(i?0.24:-0.24):rand(-.15,.15)); walkPath(k,[new V3(gx,0,-h+0.3),new V3(gx,0,-h-0.9-o*0.4),new V3(D+o,0,-h-2.9-o*0.3),new V3(D+o,0,G?-h-9.2:-h-8.2)],'out',f.first?0.935:0.85); }); }""")

# second family arrives during Adoption Day, waits at the other gate
rep("""  if(f&&W.stat.aday&&W.stat.aday.t>0){ qT-=dt; if(qT<=0){ qT=rand(12,22);""","""  if(fam2Ok()&&!famHold()){ spawnFamily(f.gx?0:GATE2_X,true); }
  if(W.fam2){ W.fam2.t+=dt; }
  if(f&&W.stat.aday&&W.stat.aday.t>0){ qT-=dt; if(qT<=0){ qT=rand(12,22);""")
rep("""const f=W.family; if(f)f.members.forEach((m,i)=>stepPerson(m,dt*pk,t,i===1&&(f.state==='arrive'||f.state==='bye'))); if(W.dropoff)stepPerson(W.dropoff.p,dt*pk,t,false);
  const ps=[...(f?f.members:[]),""","""const f=W.family; if(f)f.members.forEach((m,i)=>stepPerson(m,dt*pk,t,i===1&&(f.state==='arrive'||f.state==='bye'))); if(W.dropoff)stepPerson(W.dropoff.p,dt*pk,t,false);
  const f2=W.fam2; if(f2)f2.members.forEach((m,i)=>stepPerson(m,dt*pk,t,i===1&&arrived(m)&&Math.sin(t*0.7+i)>0.6)); /* waiting at gate 2, a wave now and then */
  const ps=[...(f?f.members:[]),...(f2?f2.members:[]),""")
rep("""  const f=W.family; if(f){ for(const m of f.members){ m.g.position.z+=dz; m.target.z+=dz; if(m.route)m.route.forEach(v=>v.z+=dz); } }""",
"""  for(const f of [W.family,W.fam2]){ if(f){ for(const m of f.members){ m.g.position.z+=dz; m.target.z+=dz; if(m.route)m.route.forEach(v=>v.z+=dz); } } }""")

# ---- the gate itself ----
rep("""for(let i=0;i<n;i++){ const f=i/n, x=a[0]+(b[0]-a[0])*f, z=a[1]+(b[1]-a[1])*f; if(side===0&&Math.abs(x)<0.75)continue;""",
"""for(let i=0;i<n;i++){ const f=i/n, x=a[0]+(b[0]-a[0])*f, z=a[1]+(b[1]-a[1])*f; if(side===0&&(Math.abs(x)<0.75||(gate2()&&Math.abs(x-GATE2_X)<0.75)))continue;""")
rep("""      if(side===0){ for(const [xa,xb] of [[B.x0,-0.62],[0.62,B.x1]]){""","""      if(side===0){ for(const [xa,xb] of gate2()?[[B.x0,-0.62],[0.62,GATE2_X-0.62],[GATE2_X+0.62,B.x1]]:[[B.x0,-0.62],[0.62,B.x1]]){""")
rep("""  arch.position.set(0,1.68,-h+0.01); fenceGroup.add(arch);""","""  arch.position.set(0,1.68,-h+0.01); fenceGroup.add(arch); gate2Hinge=null;
  if(gate2()){ const X=GATE2_X; for(const sx of [-1,1]) fenceGroup.add(mesh(G.box,0xa5754a,{p:[X+sx*0.62,0.7,-h],s:[0.18,1.4,0.18]})); fenceGroup.add(mesh(G.box,0xa5754a,{p:[X,1.42,-h],s:[1.5,0.14,0.16]}));
    const hg=new THREE.Group(); hg.position.set(X-0.53,0.4,-h); hg.add(mesh(G.box,0xe8c89c,{p:[0.53,0,0],s:[1.06,0.62,0.05]})); fenceGroup.add(hg); gate2Hinge=hg; hg.rotation.y=-1.62*gate2Open;
    const a2=arch.clone(); a2.position.x=X; fenceGroup.add(a2); } /* second entrance */""")
rep("""function gateTick(dt){ if(!gateHinge)return; const h=LV().half; let want=0;
  for(const c of W.cats){ if(c.away>0||c.carried||c.gateWait||(W.runaway&&W.runaway.c===c&&c.pathEnd!=='home'))continue; /* shut for the escape, open for the walk home */ const p=c.g.position, dx=p.x, dz=p.z+h, d=Math.hypot(dx,dz); if(d>1.5)continue; if(c.outside||(c.state==='path'&&['out','home','hide'].includes(c.pathEnd))||dz<0.15){ want=1; break; } }
  const was=gateOpen; gateOpen=clamp(gateOpen+(want?dt*2.4:-dt*1.3),0,1); if(was<0.02&&gateOpen>=0.02)Snd.pop&&Snd.pop(); gateHinge.rotation.y=-1.62*(gateOpen<0.5?2*gateOpen*gateOpen:1-2*(1-gateOpen)*(1-gateOpen)); }""",
"""function gateWant(X){ const h=LV().half;
  for(const c of W.cats){ if(c.away>0||c.carried||c.gateWait||(W.runaway&&W.runaway.c===c&&c.pathEnd!=='home'))continue; /* shut for the escape, open for the walk home */ const p=c.g.position, dx=p.x-X, dz=p.z+h, d=Math.hypot(dx,dz); if(d>1.5)continue; if(c.outside||(c.state==='path'&&['out','home','hide'].includes(c.pathEnd))||dz<0.15)return 1; } return 0; }
const swingY=o=>-1.62*(o<0.5?2*o*o:1-2*(1-o)*(1-o));
function gateTick(dt){ if(!gateHinge)return; let want=gateWant(0);
  const was=gateOpen; gateOpen=clamp(gateOpen+(want?dt*2.4:-dt*1.3),0,1); if(was<0.02&&gateOpen>=0.02)Snd.pop&&Snd.pop(); gateHinge.rotation.y=swingY(gateOpen);
  if(gate2Hinge){ const w2=gateWant(GATE2_X), was2=gate2Open; gate2Open=clamp(gate2Open+(w2?dt*2.4:-dt*1.3),0,1); if(was2<0.02&&gate2Open>=0.02)Snd.pop&&Snd.pop(); gate2Hinge.rotation.y=swingY(gate2Open); } }""")

# ---- decor keeps the second gate clear; its driveway ----
rep("""const okSpot=(x,z,m)=>inB(x,z,m)&&!inPond(x,z,1.2)&&!(Math.abs(x)<2.5&&z<B.z0+3);""","""const okSpot=(x,z,m)=>inB(x,z,m)&&!inPond(x,z,1.2)&&!(Math.abs(x)<2.5&&z<B.z0+3)&&!(gate2()&&Math.abs(x-GATE2_X)<2.5&&z<B.z0+3);""")
rep("""if(Math.abs(x)>4)along.push([x+rand(-1,1),B.z0+1.4]); }""","""if(Math.abs(x)>4&&!(gate2()&&Math.abs(x-GATE2_X)<4))along.push([x+rand(-1,1),B.z0+1.4]); }""")
rep("""  const clear=(x,z)=>inB(x,z,-1.4)||(Math.abs(x)<4.5&&z<-h&&z>-h-9)||""","""  const clear=(x,z)=>inB(x,z,-1.4)||(Math.abs(x)<4.5&&z<-h&&z>-h-9)||(gate2()&&x>GATE2_X-1.5&&x<GATE2_X+5&&z<-h&&z>-h-9)||""")
rep("""  grp.add(mesh(G.box,0xe0cfa8,{p:[-1.8,0.011,-h-2.2],s:[3.6,0.02,1.1],cast:false,recv:true}));""","""  grp.add(mesh(G.box,0xe0cfa8,{p:[-1.8,0.011,-h-2.2],s:[3.6,0.02,1.1],cast:false,recv:true}));
  if(gate2()){ const D=doorX(GATE2_X); grp.add(mesh(G.box,0xe0cfa8,{p:[D,0.011,(rz+1.2+(-h-2.6))/2],s:[1.3,0.02,Math.abs(rz+1.2-(-h-2.6))],cast:false,recv:true})); grp.add(mesh(G.box,0xe0cfa8,{p:[(GATE2_X+D)/2,0.011,-h-2.2],s:[3.6,0.02,1.1],cast:false,recv:true})); } /* walkway to the second gate */""")
open(p,'w',encoding='utf-8').write(s)
print('ok')

# ---- the second gate is bought in the shop (East wing and bigger) ----
s=open(p,encoding='utf-8').read()
rep("""function gate2(){ return W.level>=5; }""","""function gate2(){ return W.level>=5&&!!W.stat.gate2; }""")
rep("""  {id:'aday',name:()=>'Adoption Day',""","""  {id:'gate2',lv:5,name:()=>'Second gate',desc:'Families wait at both gates',cost:()=>GATE2_COST,avail:()=>!W.stat.gate2,need:()=>5,buy(){ W.stat.gate2=1; buildEnclosure(); buildDecor(); Snd.chime(); spawnFx('spark',new V3(GATE2_X,1.4,-LV().half),18,1.2); cam.focus={g:{position:new V3(GATE2_X,0.6,-LV().half)}}; cam.focusT=2.2; }},
  {id:'aday',name:()=>'Adoption Day',""")
rep("""const lbl=!avail?(it.id==='laser'?'Owned':'Maxed')""","""const lbl=!avail?(it.id==='laser'||it.id==='gate2'?'Owned':'Maxed')""")
rep("""const GATE2_X=8;""","""const GATE2_X=8, GATE2_COST=2000;""")
rep("""const IC={""","""const IC={gate2:'<path d="M3 21V9M21 21V9" stroke="#a5754a" stroke-width="2.4"/><path d="M2 8h20" stroke="#a5754a" stroke-width="2.4"/><rect x="5" y="12" width="6" height="7" rx="1" fill="#e8c89c"/><rect x="13" y="12" width="6" height="7" rx="1" fill="#e8c89c" transform="rotate(-18 13 12)"/><text x="12" y="6.4" font-size="5" text-anchor="middle" fill="#ff8fb1" font-weight="700">2</text>',""")
rep("""const I18N={""","""const I18N={"Second gate": ["שער שני", "Deuxième portail", "Вторые ворота", "Secondo cancello", "두 번째 문", "二つ目の門"], "Families wait at both gates": ["משפחות מחכות בשני השערים", "Les familles attendent aux deux portails", "Семьи ждут у обоих ворот", "Le famiglie aspettano a entrambi i cancelli", "가족이 두 문 앞에서 기다려요", "家族が両方の門で待ちます"], """)
open(p,'w',encoding='utf-8').write(s)
print('ok3')

s=open(p,encoding='utf-8').read()
rep("""     if(Math.abs(x)<4.5&&z<-h)continue; if(Math.abs(z-(-h-9.5))<1.8)continue;""","""     if(Math.abs(x)<4.5&&z<-h)continue; if(gate2()&&x>GATE2_X-1.5&&x<GATE2_X+5&&z<-h)continue; if(Math.abs(z-(-h-9.5))<1.8)continue;""")
open(p,'w',encoding='utf-8').write(s)
print('ok4')
