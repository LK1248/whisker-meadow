import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
# posts are always solid; "I'm using it" only counts while it is really used
rep("if(c.afterData===it&&it.kind!=='shelter'||c.useItem===it||((air(c)||c.vault)&&((it.kind!=='tree'&&it.kind!=='shelter'&&it.kind!=='gym')||c.vault)))continue;",
"if(!it.posts&&(c.afterData===it&&!(c.state==='walk'&&!c.after)&&!['idle','laser','chase','watch','groom','boop','itch','romp'].includes(c.state)||c.useItem===it)||(air(c)||c.vault)&&(!it.posts||c.vault))continue;")
rep("st=(c.lastDt||0.016)*(back?0.25:0.9);","st=(c.lastDt||0.016)*(back?0.25:0.9+(c.speed||0)*1.2);")
# room between furniture so a cat fits through
rep("function placeSpot(minD=1.4,edge=0.9,roof=false){ let best=null,","const footR=k=>k==='gym'?1.7:k==='tree'?0.8:k==='shelter'?1.3:k==='nip'?0.85:k==='spa'?0.6:0.5; /* how much ground a thing takes up */\nfunction placeSpot(minD=1.4,edge=0.9,roof=false,kind=null){ const F0=kind?footR(kind):0; if(kind==='gym')edge=Math.min(2.2,LV().half*0.45); let best=null,")
rep("const need=it.kind==='shelter'?(roof?3.0:Math.max(minD,2)):(roof&&k>=120?Math.min(minD,1.2):minD);","const need=Math.max(it.kind==='shelter'?(roof?3.0:Math.max(minD,2)):(roof&&k>=120?Math.min(minD,1.2):minD),kind&&!(roof&&k>=120)?F0+footR(it.kind)+0.75:0);")
rep("pos=pos||(kind==='shelter'?placeSpot(2.3,1.5,true):placeSpot(kind==='gym'?2.4*GYM_K:kind==='nip'?1.4*NIP_K:kind==='tree'||kind==='ball'||kind==='spa'?1.8:1.4));","pos=pos||(kind==='shelter'?placeSpot(2.3,1.5,true,kind):placeSpot(kind==='gym'?2.4*GYM_K:kind==='nip'?1.4*NIP_K:kind==='tree'||kind==='ball'||kind==='spa'?1.8:1.4,0.9,false,kind));")
# walking and running cats take a real route around tall things
rep("function moveToward(c,dt,speed,stop=0.15){","""const TALL={tree:1,gym:1,shelter:1,spa:1};
function tallObst(){ const L=[]; for(const it of items){ if(!TALL[it.kind]&&!(it.kind==='post'&&it.size>0))continue; if(it.posts){ for(const [x,z] of it.posts)L.push([it.pos.x+x,it.pos.z+z,0.1]); } else if(partsOf(it)){ for(const q of partsOf(it))L.push(q); } else L.push([it.pos.x,it.pos.z,itemR(it)]); } for(const [x,z,r,k] of W.decoObst||[])if(k!=='low')L.push([x,z,r]); for(const q of ponds())L.push(q); return L; }
/* the next point to head for: straight on when nothing tall is in the way, else the next corner of a planned route */
function wayTo(c,tx,tz){ const p=c.g.position, L=Math.hypot(tx-p.x,tz-p.z); if(L<0.9||c.state==='swim'||c.state==='path'){ c.way=null; return null; } let w=c.way;
  if(!w||Math.hypot(w.x-tx,w.z-tz)>0.5||W.time>w.t){ if(w&&W.time<w.t0+0.35)return w.r[0]||null; const pad=0.3*c.g.scale.x+0.04, dx=(tx-p.x)/L, dz=(tz-p.z)/L; let r=[];
    for(const o of tallObst()){ const rx=o[0]-p.x, rz=o[1]-p.z, al=rx*dx+rz*dz; if(al<0||al>L-0.1||Math.hypot(o[0]-tx,o[1]-tz)<o[2]+pad*0.8)continue; if(Math.abs(rx*dz-rz*dx)<o[2]+pad){ r=planTo(c,tx,tz); r.pop(); break; } }
    w=c.way={x:tx,z:tz,r,t0:W.time,t:W.time+1.6}; }
  while(w.r.length&&Math.hypot(w.r[0].x-p.x,w.r[0].z-p.z)<0.3)w.r.shift(); return w.r[0]||null; }
function moveToward(c,dt,speed,stop=0.15){""")
rep("c.lastDt=dt; c.heading=angLerp(c.heading,steerAround(c,dx,dz,d),dt*(speed>2?10:7));","c.lastDt=dt; { const w=wayTo(c,c.target.x,c.target.z), wx=w?w.x-p.x:dx, wz=w?w.z-p.z:dz; c.heading=angLerp(c.heading,steerAround(c,wx,wz,w?Math.max(0.6,Math.hypot(wx,wz)):d),dt*(speed>2?12:8)); }")
# steering uses the real shapes too
rep("if(c.useItem===it||c.afterData===it&&!(it.kind==='tree'||it.kind==='gym'))continue; let r=itemR(it); if(!r||(it.kind==='ball'&&it.tier===1))continue;\n    if(it.kind==='tree'&&it.tier>=2)r=0.9; if(it.kind==='gym'){ const q=partsOf(it)[2]; L.push([q[0],q[1],q[2],'big',0,it.kind]); }",
"if(c.useItem===it||c.afterData===it&&!(it.kind==='tree'||it.kind==='gym'))continue; let r=itemR(it); if(!r||(it.kind==='ball'&&it.tier===1))continue;\n    if(it.kind==='tree'||it.kind==='gym'){ for(const q of partsOf(it))L.push([q[0],q[1],q[2],'big',0,it.kind]); continue; }")
# fence: a cat lying down needs more room; one passing through stays inside the opening
rep("function fence(c){ const p=c.g.position; p.x=clampX(p.x,0.35); p.z=clampZ(p.z,0.35);","function fence(c){ const p=c.g.position, m=['flop','sleep','pet'].includes(c.state)?0.62*c.g.scale.x:0.35; p.x=clampX(p.x,m); p.z=clampZ(p.z,m);")
rep("  for(const c of cs)if(!passing(c))fence(c);\n","""  for(const c of cs){ if(!passing(c)){ fence(c); continue; } if(c.hopT>0||!['home','out'].includes(c.pathEnd))continue; const p=c.g.position, h=LV().half; if(!inB(p.x,p.z,-0.3))continue; if(p.z>-h+0.95)fence(c); else { const g=gate2Hinge&&Math.abs(p.x-GATE2_X)<Math.abs(p.x)?GATE2_X:0; if(Math.abs(p.x-g)<1.6&&p.z<-h+0.45)p.x=clamp(p.x,g-0.35,g+0.35); } }
""")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
