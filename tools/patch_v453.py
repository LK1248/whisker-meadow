import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:80]); s=s.replace(o,n)
rep("function firstFamDue(){","""// ---- room for a lesson: the other cats stroll away from the cat being taught, and out of the camera's view of it ----
const ROOM_R=2.3, ROOM_HINT=1.8, ROOM_ST=['idle','walk','sit','watch','groom','flop','pondwatch','sleep','scratch','stalk','chase','laser','romp','itch','shelter']; let roomT=0;
function roomHintCat(){ if(!curHint||hintEl.hidden||W.pickHome)return null; const id=curHint.id; if(id==='show')return W.cats.find(showReady)||null; if(id==='brush2')return scruffiest(); if(id==='calm')return reuTutCat();
  if(id==='earnShow'||id==='earnPet'||id==='earnBrush'){ const e=earnStep(); return e&&e.c||null; } return null; }
function roomCat(){ if(!W.started||cam.meet)return null; const c=intro.c||bt.c||br.c||(tips.cur&&tips.cur.c)||roomHintCat(); return c&&c.away<=0&&!c.outside&&!c.leaving&&!c.carried?c:null; }
function roomLane(f,x,z){ /* between the camera and the cat */ const q=f.g.position, ux=camera.position.x-q.x, uz=camera.position.z-q.z, L=Math.hypot(ux,uz)||1, dx=x-q.x, dz=z-q.z, a=(dx*ux+dz*uz)/L, b=Math.abs(dx*uz-dz*ux)/L; return a>0&&a<L+0.6&&b<1.3; }
function roomBad(f,R,x,z){ return Math.hypot(x-f.g.position.x,z-f.g.position.z)<R||roomLane(f,x,z); }
function roomCross(f,R,p,t){ let n=0; for(let i=1;i<=10;i++)if(roomBad(f,R,p.x+(t.x-p.x)*i/10,p.z+(t.z-p.z)*i/10))n++; return n; } /* how much of a walk goes through the room */
function roomSpot(c,f,R,taken,no){ const q=f.g.position, p=c.g.position, a0=Math.atan2(p.x-q.x,p.z-q.z); let best=null, bs=1e9; /* the nearest free side that isn't in front of the camera */
  for(let i=0;i<16;i++)for(const r of [R+0.9,R+2]){ const a=a0+i*Math.PI/8, x=clampX(q.x+Math.sin(a)*r,0.5), z=clampZ(q.z+Math.cos(a)*r,0.5), d=Math.hypot(x-q.x,z-q.z); if(d<R+0.2||roomLane(f,x,z)||no&&Math.abs(angDiff(Math.atan2(no.x-p.x,no.z-p.z),Math.atan2(x-p.x,z-p.z)))<0.6)continue;
    let sc=Math.abs(angDiff(a0,a))*1.6+(r-R)*0.3; sc+=roomCross(f,1.5,p,{x,z})*0.35; for(const t of taken){ const e=Math.hypot(t.x-x,t.z-z); if(e<1.3)sc+=(1.3-e)*3; } for(const [px,pz,pr] of ponds())if(Math.hypot(x-px,z-pz)<pr+0.5)sc+=4; if(sc<bs){ bs=sc; best={x,z}; } }
  return best; }
function roomTick(dt){ roomT-=dt; if(roomT>0)return; roomT=0.3; const f=roomCat(); if(!f)return; const R=lessonOn()||tips.cur?ROOM_R:ROOM_HINT, fam=W.family&&(W.family.cats||[W.family.cat])||[];
  const out=W.cats.filter(c=>c!==f&&c.away<=0&&!c.outside&&!c.leaving&&!c.carried), taken=out.filter(c=>c.state!=='walk').map(c=>c.g.position).concat(out.filter(c=>c.state==='walk').map(c=>c.target));
  for(const c of out){ if(dist2(c.g.position,f.g.position)<64&&c.iconT>0.4&&!fam.includes(c)&&!handOn(c))c.iconT=0.4; /* nobody else's bubble in the way */
    if(!ROOM_ST.includes(c.state)||c.g.position.y>0.15||c.hopT>0||c.vault||handOn(c)||fam.includes(c)||c.state==='shelter'&&weather.raining)continue;
    const p=c.g.position, t=c.state==='walk'?c.target:null, tOk=t&&!roomBad(f,R,t.x,t.z); if(!roomBad(f,R,p.x,p.z)){ if(t&&roomCross(f,R-0.3,p,t))setState(c,'idle',rand(2,4)); continue; } /* about to walk through: waits instead */
    let no=null; if(tOk&&c.roomTo&&dist2(c.roomTo,t)<0.01){ const q=c.roomP; if(!q||dist2(q,p)>0.01){ c.roomP=p.clone(); c.roomN=0; continue; } if(++c.roomN<3)continue; no=c.roomTo; } /* already on its way out; held up by something for a second: another way */
    const o=roomSpot(c,f,R,taken,no); if(!o)continue; c.roomP=null; c.roomN=0; goTo(c,o.x,o.z,null); c.roomTo=c.target.clone(); c.run=roomLane(f,p.x,p.z); /* quicker when right in front */ c.offer=false; taken.push(new V3(o.x,0,o.z)); } }
function roomCrowd(c){ let n=0; for(const o of active())if(o!==c&&!o.outside&&dist2(o.g.position,c.g.position)<ROOM_R*ROOM_R)n++; return n; }
function firstFamDue(){""")
# the butt-tap lesson picks a cat with elbow room first
rep("['idle','sit'].includes(c.state)).sort((x,y)=>dist2(x.g.position,cam.target)-dist2(y.g.position,cam.target))[0]; if(c)showTip('butt'","['idle','sit'].includes(c.state)).sort((x,y)=>roomCrowd(x)*6+dist2(x.g.position,cam.target)-roomCrowd(y)*6-dist2(y.g.position,cam.target))[0]; if(c)showTip('butt'")
rep("function showIcon(c,kind,dur=2.5){ ","function showIcon(c,kind,dur=2.5){ { const f=roomCat(); if(f&&f!==c&&!lessonCat(c)&&!W.pickHome&&!c.carried&&S.cat!==c&&P.cat!==c&&dist2(c.g.position,f.g.position)<64&&!(W.family&&W.family.cats&&W.family.cats.includes(c)))return; } ")
rep("updateTips(dt); updateHints(dt);","updateTips(dt); updateHints(dt); roomTick(dt);")
rep("window.__wm={","window.__wm={roomCat,roomLane,roomTick,roomSpot,showHint,hideHint,curHintId:()=>curHint&&curHint.id,startIntro,br,ROOM_R,")
io.open(P,'w',encoding='utf-8',newline='').write(s)
