# v464: fewer meows, hungry cats go and eat, fleas always brush off, cats explore, land with attractions, purchases spread out
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# ---- meows: needy ones as needed (5 per 10 s for the whole meadow), calm ones at most 3 per 10 s
rep("meow(p=1,loud=1,u=0,t0=0,kit=false){","meow(p=1,loud=1,u=0,t0=0,kit=false,calm=0){ /* calm: 1 = just saying hi, 2 = answering the player */")
rep("else { this.mQ=(this.mQ||[]).filter(x=>nw-x<10000); if(nw-(this.mOk??-1e9)<650||this.mQ.length>=5)return; this.mQ.push(nw); this.mOk=nw; }",
"else { const k=calm?'mC':'mQ', Q=this[k]=(this[k]||[]).filter(x=>nw-x<10000); if(nw-(this.mOk??-1e9)<650||Q.length>=(calm?4-calm===3?2:3:5))return; Q.push(nw); this.mOk=nw; }")
rep("(calm?4-calm===3?2:3:5)","(calm===1?2:calm?3:5)")
rep("    if(s.full<35){ showIcon(c,'hungry',3); Snd.meow(1,1.2,0,0,c.age<1); c.meowT=rand(4,7); }\n    else if(avgDirt()>=4){ showIcon(c,'smell',3); Snd.meow(0.95,1,0,0,c.age<1); }",
"""    const few=(f,k)=>Math.random()<k/Math.max(k,active().filter(f).length); /* many cats with the same complaint: a few speak for all, the icons still show on each */
    if(s.full<35){ showIcon(c,'hungry',3); if(few(o=>o.s.full<35,2))Snd.meow(1,1,0,0,c.age<1); c.meowT=rand(6,10); }
    else if(avgDirt()>=4){ showIcon(c,'smell',3); if(few(()=>true,3))Snd.meow(0.95,0.8,0,0,c.age<1); }""")
rep("showIcon(c,'bored',2.5); Snd.meow(1.1,0.6,0,0,c.age<1); }","showIcon(c,'bored',2.5); if(few(o=>o.s.fun<25,2))Snd.meow(1.1,0.6,0,0,c.age<1); }")
rep("else if(Math.random()<0.25) Snd.meow(rand(0.95,1.25),0.3,0,0,!adult); }","else if(Math.random()<0.25*Math.min(1,8/W.cats.length)) Snd.meow(rand(0.95,1.25),0.3,0,0,!adult,1); }")
rep("Snd.meow(c.s.aff<40?0.9:1.3,0.4,0,0,c.age<1); handVis(); }","Snd.meow(c.s.aff<40?0.9:1.3,0.4,0,0,c.age<1,c.s.aff<40?0:2); handVis(); }")
rep("Snd.meow(1,0.9,0,0,c.age<1); spawnFx('h',p.clone().setY(0.9)","Snd.meow(1,0.9,0,0,c.age<1,2); spawnFx('h',p.clone().setY(0.9)")
rep("else Snd.meow(rand(1.05,1.3),0.25,0,0,c.age<1); }","else Snd.meow(rand(1.05,1.3),0.25,0,0,c.age<1,2); }")
# ---- hungry cats
rep("function decide(c){\n  const s=c.s, p=c.g.position;\n",
"""const foody=i=>i.kind==='bowl'&&i.portions>0&&!i.moving;
// a hungry cat: straight to a bowl with room; if they're all busy or empty it waits right beside one. false = nothing to do about it
function goEat(c){ const s=c.s, p=c.g.position, B=items.filter(i=>i.kind==='bowl'&&!i.moving), full=B.filter(foody), b=nearest(full.filter(i=>(i.eatQ=bowlSpot(c,i))),c);
  if(b){ goTo(c,b.eatQ[0],b.eatQ[1],'eat',b); if(dist2(b.pos,p)>4)c.run=true; return true; }
  if(s.full>=35||c.age<=0.2&&!full.length)return false;
  const w=nearest(full.length?full:B,c); if(w&&dist2(w.pos,p)>2.4){ let q=null, bd=1e9; for(let k=0;k<16;k++){ const a=rand(0,6.28), r=rand(1.3,2.1), x=w.pos.x+Math.cos(a)*r, z=w.pos.z+Math.sin(a)*r, d=Math.hypot(x-p.x,z-p.z); if(d<bd&&inB(x,z,0.5)&&!inPond(x,z,0.5)&&clearAt(c,x,z)){ bd=d; q=[x,z]; } }
    if(q){ goTo(c,q[0],q[1],null); if(bd>4)c.run=true; return true; } }
  if(full.length){ setState(c,'idle',rand(1.2,2.2)); c.sit=true; if(w)c.heading=Math.atan2(w.pos.x-p.x,w.pos.z-p.z); return true; } /* its turn comes soon: no fuss */
  setState(c,'idle',rand(5,8)); c.sit=true; c.beg=c.stT; showIcon(c,'hungry',2.5); return true; } /* ask the player for food */
function hungerWake(c,dt){ /* food just got there: don't sit out the wait */ if(c.s.full>=58||c.state!=='idle'||c.stT<=0.4||(c.foodT=(c.foodT||0)-dt)>0)return; c.foodT=0.6;
  if(c.petT>0||c.gaze>0||c.hideAt||lessonCat(c)||tips.cur&&tips.cur.c===c||weather.raining&&c.s.full>=28)return; if(items.some(i=>foody(i)&&bowlSpot(c,i)))c.stT=0.3; }
function decide(c){
  const s=c.s, p=c.g.position;
  if(s.full<45&&!lessonCat(c)&&(!weather.raining||s.full<28)&&goEat(c))return; /* food before following mum, sleeping, playing or friends */
""")
i=s.index("  if(s.full<58){ const b=nearest(items.filter(i=>i.kind==='bowl'"); j=s.index("    if(Math.random()<0.5)showIcon(c,'hungry',2.5); }",i)
s=s[:i]+"  if(s.full<58){ if(goEat(c))return;\n"+s[j:]
rep("  c.stT-=dt;\n  if(laser.active","  c.stT-=dt; hungerWake(c,dt);\n  if(laser.active")
rep("c.target.set(tx,0,tz); setState(c,'walk',12); c.after=after;","{ const far=Math.hypot(tx-c.g.position.x,tz-c.g.position.z); c.target.set(tx,0,tz); setState(c,'walk',Math.max(12,Math.min(60,far/0.65+4))); } /* a big meadow: enough time to get there */ c.after=after;")
rep("const o=active().find(o=>o!==c&&canRomp(o)","const o=s.full>=40&&active().find(o=>o!==c&&canRomp(o)")
rep("o.age>0.2&&o.s.fun<97&&o.petT<=0; }","o.age>0.2&&o.s.fun<97&&o.s.full>=40&&o.petT<=0; }")
rep("function lickSocial(c){ if(tutQuiet()||c.age<1","function lickSocial(c){ if(tutQuiet()||c.s.full<45||c.age<1")
rep("(c.boopCD||0)<=0&&c.petT<=0&&['idle','walk','watch'].includes(c.state); }","(c.boopCD||0)<=0&&c.petT<=0&&(c.s.full>=35||lessonCat(c))&&['idle','walk','watch'].includes(c.state); } /* food first, friends later */")
rep("  let near=null; for(const o of active())if(o!==c&&!passing(o)","  const hg=!lessonCat(c)&&(c.s.full<35||c.s.full<58&&items.some(i=>foody(i)&&dist2(i.pos,c.g.position)<4)); /* hungry: it wants the bowl, not company */\n  let near=null; for(const o of active())if(!hg&&o!==c&&!passing(o)")
rep("  if(P.cat===c)P.mode=null; handVis(); }\nfunction hopFree","  if(hg&&c.state==='idle')c.stT=0.6;\n  if(P.cat===c)P.mode=null; handVis(); }\nfunction hopFree")
# ---- fleas: every bit of brushing counts, whatever the coat looks like; the lesson can't hold the player
rep("  if(c.away>0||c.carried||c.leaveT>0||c.outside||c.leaving||['boop','path','greet','bye','flop'].includes(c.state))return;\n  c.brushU",
"  const FL=tips.cur&&tips.cur.kind==='flea'&&tips.cur.c===c; if(FL){ c.leaveT=0; if(['flop','boop'].includes(c.state))setState(c,'pet'); }\n  if(c.away>0||c.carried||c.leaveT>0||c.outside||c.leaving||['boop','path','greet','bye','flop'].includes(c.state))return;\n  c.brushU")
rep("loveF=br.c===c?1.3*","loveF=br.c===c||FL?1.3*")
rep("  if(s.groom>=97){ spawnFx('spark',top,1,0.3,0.12); return; }\n  if(c.fleas){ c.fleas=Math.max(0,c.fleas-2); W.stat.fleaBrushT=W.time; spawnFx('spark',top,3,0.25,0.12); } const",
"  if(c.fleas){ c.fleas=Math.max(0,c.fleas-2); W.stat.fleaBrushT=W.time; spawnFx('spark',top,3,0.25,0.12); } /* before the clean-coat check: a shiny cat can have fleas too */\n  if(s.groom>=97){ spawnFx('spark',top,1,0.3,0.12); return; }\n  const")
rep("  c.scrub=(c.scrub||0)+len; if(c.scrub<160)return;","  c.scrub=(c.scrub||0)+len; if(FL)tips.cur.brushed=(tips.cur.brushed||0)+len; if(c.scrub<160)return;")
rep("active().find(c=>c.fleas&&(!W.stat.fleaTip","active().find(c=>c.fleas&&c.s.full>=35&&(!W.stat.fleaTip")
rep("  if(T.kind==='flea'){ if(['walk'","  if(T.kind==='flea'&&((T.brushed||0)>1600||tips.t>(T.brushed?60:40))){ rec('fleaTip','released '+Math.round(T.brushed||0)); if(T.brushed>800)c.fleas=0; W.stat.fleaAgain=W.time+180; endTip(c.fleas?'cut':undefined); return; } /* never stuck in this lesson */\n  if(T.kind==='flea'){ if(['walk'")
# ---- the layout can't be moved by hand for now
rep("const ITEM_MS=2500;","const ITEM_MOVE=false, ITEM_MS=2500; /* moving things by hand: off for now */")
rep("if(P.mode==='item'&&!P.moved&&W.tool==='hand'&&!tutLock()","if(ITEM_MOVE&&P.mode==='item'&&!P.moved&&W.tool==='hand'&&!tutLock()")
# ---- new purchases go to the emptiest part of a big meadow
rep("let best=null, bv=-1e9; for(let k=0;k<(kind?1200:240);k++){ const q=rIn(edge)","const wide=placeWide&&kind&&LV().half>=7.5, good=[]; let best=null, bv=-1e9; for(let k=0;k<(kind?1200:240);k++){ if(good.length>=48)break; const q=rIn(edge)")
rep("if(v>0&&(!kind||gapAt(kind,x,z)>=0))return new V3(x,0,z);","if(wide&&(W.lures||[]).some(l=>Math.hypot(l.x-x,l.z-z)<l.R+0.8))continue; if(v>0&&(!kind||gapAt(kind,x,z)>=0)){ if(!wide)return new V3(x,0,z); good.push([x,z,busyAt(x,z,kind)]); continue; }")
rep("  if(best)return best; const q=rIn(edge); return new V3(q.x,0,q.z); }","  if(good.length){ const g=good.sort((a,b)=>a[2]-b[2])[0]; return new V3(g[0],0,g[1]); } if(best)return best; const q=rIn(edge); return new V3(q.x,0,q.z); }\nlet placeWide=false;\nfunction busyAt(x,z,kind){ let n=0; for(const it of items){ const d=Math.hypot(it.pos.x-x,it.pos.z-z); n+=(it.kind==='ball'?0.4:1)*Math.exp(-d*d/36)+(it.kind===kind?Math.exp(-d*d/100):0); } for(const l of W.lures||[]){ const d=Math.hypot(l.x-x,l.z-z); n+=0.8*Math.exp(-d*d/36); } return n+rand(0,0.05); }")
rep("const pos0=pos; pos=pos||placeFor(kind);","const pos0=pos; if(!pos){ placeWide=true; pos=placeFor(kind); placeWide=false; }")
# ---- attractions that come with new land
rep("  const cols=[0xffffff,0xffd84d,0xff9ec7,0xb89cff,0xff8a65,0x9ad0ff], fl=[];","  buildLures(grp,took);\n  const cols=[0xffffff,0xffd84d,0xff9ec7,0xb89cff,0xff8a65,0x9ad0ff], fl=[];")
rep("&&!(gate2()&&Math.abs(x-GATE2_X)<2.5&&z<B.z0+3);\n  buildLures","&&!(gate2()&&Math.abs(x-GATE2_X)<2.5&&z<B.z0+3)&&!W.lures.some(l=>Math.hypot(l.x-x,l.z-z)<l.R+0.7);\n  buildLures")
rep("W.decoObst=[]; W.trunkIts=[]; if(k<=0)return;","W.decoObst=[]; W.trunkIts=[]; W.lures=[]; if(k<=0)return;")
rep("function bigDecor(grp){","""// each new wing opens with a place of its own where cats like to nap: a sunny rock, a hollow log, a flower field, a shady tree
const LURES=[['rock',5,17,-6,1.9],['log',6,-17,5,1.9],['field',7,-10,17,2.5],['shade',8,24.4,4.5,2.3]];
function buildLures(grp,took){ W.lures=[]; const at=W.stat.lureAt||(W.stat.lureAt={});
  for(const [kind,lv,x0,z0,R] of LURES){ if(W.level<lv)continue; const ok=(x,z,m=0)=>inB(x,z,R+0.4)&&!inPond(x,z,R*0.85)&&!(gate2()&&Math.abs(x-GATE2_X)<3&&z<bnd().z0+4)&&took.every(o=>Math.hypot(o[0]-x,o[1]-z)>o[2]+R*0.85+m)&&W.lures.every(l=>Math.hypot(l.x-x,l.z-z)>l.R+R+1);
    let q=at[kind]&&ok(at[kind][0],at[kind][1],-0.3)?at[kind]:null; for(let r=0;r<10&&!q;r+=0.5)for(let i=0,n=1+Math.round(r*5);i<n;i++){ const a=i/n*6.283, x=x0+Math.cos(a)*r, z=z0+Math.sin(a)*r; if(ok(x,z)){ q=[+x.toFixed(2),+z.toFixed(2)]; break; } }
    if(!q)continue; at[kind]=q; const [X,Z]=q, L={kind,x:X,z:Z,R,spots:[]}, g=new THREE.Group(); g.position.set(X,0,Z); grp.add(g); W.lures.push(L);
    const spot=(x,z)=>L.spots.push({kind:'bed',lure:L,pos:new V3(X+x,0,Z+z),occupant:null,tier:1}), solid=(x,z,r,k='big',h=0)=>W.decoObst.push([X+x,Z+z,r,k,h]);
    if(kind==='rock'){ const c1=0xb9b2a6, c2=0xa49d92; g.add(mesh(new THREE.CircleGeometry(2.1,32),new THREE.MeshBasicMaterial({color:0xffe9a0,transparent:true,opacity:0.32,depthWrite:false}),{r:[-Math.PI/2,0,0],p:[0,0.012,0],cast:false})); /* a warm patch of sun */
      g.add(mesh(G.sphLo,c1,{p:[0,0.32,0],s:[0.78,0.62,0.62],r:[0,0.4,0],recv:true})); g.add(mesh(G.sphLo,c2,{p:[0.5,0.16,0.42],s:[0.36,0.3,0.32]})); g.add(mesh(G.sphLo,c2,{p:[-0.55,0.13,-0.3],s:[0.32,0.24,0.3]})); solid(0,0,0.72); solid(0.5,0.42,0.33); solid(-0.55,-0.3,0.3);
      for(const [x,z,s] of [[1.45,-0.35,0.62],[-1.1,1.05,0.66],[-0.15,-1.45,0.6]]){ g.add(mesh(G.cyl,0xd8cbb2,{p:[x,0.03,z],s:[s,0.07,s*0.88],r:[0,x,0],recv:true})); spot(x,z); } }
    else if(kind==='log'){ const bark=0x8a6242, wood=0xd9b083, half=new THREE.CylinderGeometry(0.62,0.62,2.5,18,1,true,Math.PI/2,Math.PI), inn=new THREE.CylinderGeometry(0.54,0.54,2.5,18,1,true,Math.PI/2,Math.PI), DS=c=>{ const m=M(c).clone(); m.side=THREE.DoubleSide; return m; };
      const lg=new THREE.Group(); lg.position.y=0.36; g.add(lg); for(const [geo,c] of [[half,bark],[inn,wood]]){ const m=mesh(geo,DS(c),{r:[0,0,Math.PI/2],recv:true}); lg.add(m); } for(const sx of [-1.25,1.25]){ const m=mesh(new THREE.RingGeometry(0.54,0.62,18,1,Math.PI,Math.PI),DS(0xc79a6a),{r:[0,Math.PI/2,0],p:[sx,0,0],cast:false}); lg.add(m); }
      for(const sz of [-0.58,0.58])for(let i=-3;i<=3;i++)solid(i*0.38,sz,0.1,'big',0.4); g.add(mesh(G.box,wood,{p:[0,0.03,0],s:[2.4,0.05,0.6],cast:false})); for(const [x,y,z] of [[-0.9,0.42,0.6],[0.5,0.44,-0.62],[1,0.3,0.62]])g.add(mesh(G.sphLo,0x7fae58,{p:[x,y,z],s:[0.2,0.07,0.09]}));
      for(const x of [-1.6,1.75])for(let i=0;i<2;i++){ g.add(mesh(G.cyl,0xf4ead6,{p:[x,0.07,0.75-i*0.2],s:[0.03,0.14,0.03],cast:false})); g.add(mesh(G.sphLo,i?0xe2574c:0xe98a4e,{p:[x,0.15,0.75-i*0.2],s:[0.09,0.06,0.09]})); } spot(0,0); spot(0.5,1.45); spot(-0.6,-1.45); }
    else if(kind==='field'){ const IN=instancer(), cs=[0xffd84d,0xff9ec7,0xb89cff,0xffffff,0xff8a65], nests=[[0,-1.3],[1.35,0.35],[-1.2,0.75]]; for(let i=0;i<210;i++){ const a=rand(0,6.28), r=Math.sqrt(Math.random())*2.45, x=Math.cos(a)*r, z=Math.sin(a)*r; if(nests.some(n=>Math.hypot(n[0]-x,n[1]-z)<0.56))continue; const h=rand(0.2,0.42), c=pick(cs); IN.put(G.stem,0x5fa443,null,[x,h/2,z],[0.013,h,0.013]); IN.put(G.bud,c,null,[x,h,z],[0.075,0.045,0.075]); IN.put(G.bud,0xf6b800,null,[x,h+0.03,z],[0.03,0.025,0.03]); }
      IN.build(g); for(const [x,z] of nests){ g.add(mesh(G.cyl,0x9fd06f,{p:[x,0.03,z],s:[0.5,0.05,0.5],cast:false,recv:true})); spot(x,z); } }
    else { const t=treeMesh(1.75); g.add(t); solid(0,0,0.42); W.trunkIts.push({kind:'trunk',pos:new V3(X,0,Z),k:1.75,occupant:null}); g.add(mesh(new THREE.CircleGeometry(2.3,32),new THREE.MeshBasicMaterial({color:0x2f5a2a,transparent:true,opacity:0.2,depthWrite:false}),{r:[-Math.PI/2,0,0],p:[0,0.012,0],cast:false}));
      for(const [x,z] of [[1.35,0.55],[-0.5,1.4],[-1.3,-0.65],[0.65,-1.35]]){ g.add(mesh(G.cyl,0x86b85e,{p:[x,0.03,z],s:[0.52,0.05,0.52],cast:false,recv:true})); spot(x,z); } } } }
// ---- exploring: now and then a cat strolls off to a quiet part of the meadow, and a friend may come along ----
function crowdAt(x,z,me){ let n=0; for(const o of W.cats){ if(o===me||o.away>0||o.outside)continue; const q=o.state==='walk'&&o.after==='explore'?o.target:o.g.position, d=Math.hypot(q.x-x,q.z-z); if(d<7)n+=1-d/7; } return n; }
function openGrass(x,z,m=0.5){ const B=bnd(); return inB(x,z,m+0.4)&&!inPond(x,z,m)&&!(Math.abs(x)<2.5&&z<B.z0+3.2)&&!(gate2()&&Math.abs(x-GATE2_X)<2.5&&z<B.z0+3.2)&&(W.decoObst||[]).every(o=>Math.hypot(o[0]-x,o[1]-z)>o[2]+m)&&items.every(o=>Math.hypot(o.pos.x-x,o.pos.z-z)>decorGap(o.kind)*0.8+m); }
function explore(c,near){ const p=c.g.position; c.expCD=W.time+rand(70,150); let best=null, bv=-1e9;
  if(!near)for(const L of W.lures||[]){ const free=L.spots.filter(q=>!q.occupant&&!W.cats.some(o=>o!==c&&o.state==='walk'&&o.afterData===q)); if(!free.length)continue; const d=Math.hypot(L.x-p.x,L.z-p.z), v=0.9-(L.spots.length-free.length)*0.5-Math.max(0,d-22)*0.05+rand(0,1); if(v>bv){ bv=v; best={spot:pick(free)}; } }
  for(let k=0;k<30;k++){ const q=near?{x:near.x+rand(-1.8,1.8),z:near.z+rand(-1.8,1.8)}:rIn(1.2), d=Math.hypot(q.x-p.x,q.z-p.z); if(!openGrass(q.x,q.z)||!near&&d<4||near&&Math.hypot(q.x-near.x,q.z-near.z)<1.2)continue; const v=(near?0:-crowdAt(q.x,q.z,c)*1.1-Math.max(0,d-14)*0.05)+rand(0,0.7); if(v>bv){ bv=v; best=q; } }
  if(!best)return false; if(best.spot)goTo(c,best.spot.pos.x,best.spot.pos.z,'bed',best.spot); else goTo(c,best.x,best.z,'explore',{x:best.x,z:best.z});
  if(!near){ const [f,v]=bestFriend(c), t=c.target; if(f&&v>25&&f.away<=0&&!f.carried&&!f.outside&&!f.leaving&&['idle','walk'].includes(f.state)&&!(f.after)&&!(f.petT>0)&&!(f.gaze>0)&&f.s.full>=58&&!lessonCat(f)&&!f.hideAt&&dist2(f.g.position,p)<9&&Math.random()<0.6)explore(f,{x:t.x,z:t.z}); }
  return true; }
function bigDecor(grp){""")
rep("  const r=Math.random();\n  if(W.time>20&&(W.night||0)<0.5","""  if(LV().half>=7.5&&s.full>=50&&!tutQuiet()&&W.time>(c.expCD??(c.expCD=W.time+rand(10,110)))&&Math.random()<0.6&&explore(c))return;
  const r=Math.random();
  if(W.time>20&&(W.night||0)<0.5""")
rep("    goTo(c,p.x+rand(-3,3),p.z+rand(-3,3),null); return; }","    { const w=LV().half>=7.5?4.5:3; let q=null, bv=1e9; for(let k=0;k<(w>3?4:1);k++){ const x=clampX(p.x+rand(-w,w),0.5), z=clampZ(p.z+rand(-w,w),0.5), v=w>3?crowdAt(x,z,c)+rand(0,1):0; if(v<bv){ bv=v; q=[x,z]; } } goTo(c,q[0],q[1],null); } return; } /* a stroll, rather away from the crowd */")
rep("  if(a==='lick'){ if(it&&lickStart","  if(a==='explore'){ const r=Math.random(), nt=(W.night||0)>0.5; if(nt||r<0.4)setState(c,'sleep',rand(14,26)*(nt?1.6:1)); else if(r<0.6&&c.s.aff>35&&c.age>0.3)setState(c,'flop',rand(7,12)); else if(r<0.72&&c.age>0.25)selfLick(c); else { setState(c,'idle',rand(10,18)); c.sit=true; } return; }\n  if(a==='lick'){ if(it&&lickStart")
open(p,'w',encoding='utf-8',newline='').write(s)
