import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v508: two small hearts show how close two cats are while the player puts them together; they merge when the cats become a pair
rep("/* a pair stays together through small ups and downs */\n","/* a pair stays together through small ups and downs */ const was=new Map(W.cats.map(c=>[c.id,c.duoId]));\n")
rep("for(const c of W.cats)c.duoId=c.duo?c.duo.id:0; }","for(const c of W.cats){ c.duoId=c.duo?c.duo.id:0; if(DUO.on&&c.duo&&c.id<c.duoId&&was.get(c.id)!==c.duoId&&was.get(c.duoId)!==c.id&&!kin(c,c.duo))DUO.fresh=[c,c.duo]; } DUO.on=true; }")
rep("function updateBoops(dt){","""/* how close two cats are: two small hearts that fill and move together, and merge into one when the cats become a pair. Only while the player is putting two cats together */
const BM={a:null,b:null,t:0,k:0,al:0,m:0,merge:false,pop:0,drawn:'',sp:null,cv:null,at:null};
function bmPair(a,b){ return !!BM.a&&BM.t>0&&(BM.a===a&&BM.b===b||BM.a===b&&BM.b===a); }
function bmMates(a,b){ return a.duoId===b.id&&b.duoId===a.id; }
function bmCan(a,b){ return bmMates(a,b)||!ageGap(a,b)&&!kin(a,b)&&!a.duoId&&!b.duoId; } /* no hearts when they can't become a pair */
function bondMeter(a,b,secs,from){ if(!bmCan(a,b))return false; if(!bmPair(a,b)){ if(BM.merge&&BM.t>0)return false; const one=bmMates(a,b); BM.a=a; BM.b=b; BM.k=one?1:bmLev(from??getBond(a,b)); BM.m=one?1:0; BM.al=0; BM.merge=false; BM.at=null; BM.t=0; } BM.t=Math.max(BM.t,BM.m>=1&&!BM.merge?Math.min(secs,2):secs); return true; }
function bmLev(v){ return clamp(v/65,0,1); }
function bmDraw(k,m){ const q=Math.round(k*60)+'|'+Math.round(m*60); if(q===BM.drawn)return; BM.drawn=q; const g=BM.cv.getContext('2d'); g.clearRect(0,0,256,128); const off=(58-22*k)*(1-m);
  for(const sd of m>=1?[1]:[-1,1]){ g.save(); g.translate(128+sd*off,66); g.rotate(sd*0.16*(1-m)); const z=0.78+0.17*m; g.scale(z,z); g.translate(-64,-62); const P=()=>{ g.beginPath(); g.moveTo(64,112); g.bezierCurveTo(26,86,10,66,10,44); g.bezierCurveTo(10,22,26,12,40,12); g.bezierCurveTo(52,12,60,19,64,28); g.bezierCurveTo(68,19,76,12,88,12); g.bezierCurveTo(102,12,118,22,118,44); g.bezierCurveTo(118,66,102,86,64,112); g.closePath(); };
    P(); g.fillStyle='#fff3ee'; g.fill(); g.save(); P(); g.clip(); g.fillStyle='#ff7aa2'; const y=112-100*Math.max(k,m); g.fillRect(0,y,128,128); g.restore(); P(); g.lineWidth=10; g.lineJoin='round'; g.strokeStyle='#fff'; g.stroke(); g.restore(); } BM.tx.needsUpdate=true; }
function bmHeld(){ const c=P.mode==='carry'&&P.cat; if(!c||!c.carried||c.carryOut||pl.a||intro.c||bt.c||lessonCat(c)||c.wildHold||c.s.full<35||c.s.full<58&&items.some(i=>foody(i)&&dist2(i.pos,c.g.position)<4))return; let n=null, nd=1.9; for(const o of active())if(o!==c&&!passing(o)&&!o.carried&&o.state!=='perch'&&!o.useItem){ const d=dist2(o.g.position,c.g.position); if(d<nd){ nd=d; n=o; } } if(n)bondMeter(c,n,0.5); } /* the cat it would be put next to */
function bmTick(dt){ bmHeld(); if(BM.a&&BM.t>0&&!BM.merge&&BM.m<1&&!BM.a.carried&&!BM.b.carried&&getBond(BM.a,BM.b)>=65&&W.time-DUO.t>0.5)pairUp();
  const F=DUO.fresh; DUO.fresh=null; if(F&&bmPair(F[0],F[1])&&BM.m<1&&!BM.merge){ BM.merge=true; BM.t=3.6; rec('bonded',F[0].name+'+'+F[1].name); }
  if(!BM.a)return; const {a,b}=BM; BM.t-=dt; const gone=[a,b].some(c=>c.away>0||c.outside||c.leaving||!W.cats.includes(c))||dist2(a.g.position,b.g.position)>4; if(gone&&!BM.merge)BM.t=Math.min(BM.t,0);
  if(!BM.sp){ BM.cv=document.createElement('canvas'); BM.cv.width=256; BM.cv.height=128; BM.tx=new THREE.CanvasTexture(BM.cv); BM.tx.minFilter=THREE.LinearFilter; BM.sp=new THREE.Sprite(new THREE.SpriteMaterial({map:BM.tx,transparent:true,depthWrite:false,depthTest:false})); BM.sp.renderOrder=20; scene.add(BM.sp); }
  BM.al=clamp(BM.al+(BM.t>0?dt*4:-dt*2.5),0,1); if(BM.al<=0&&BM.t<=0){ BM.a=BM.b=null; BM.merge=false; BM.sp.visible=false; return; }
  if(BM.m<1){ const to=BM.merge?1:bmLev(getBond(a,b)); if(BM.al>0.6)BM.k+=(to-BM.k)*Math.min(1,dt*(BM.merge?5:2.5)); }
  if(BM.merge&&BM.m<1&&BM.k>0.96){ BM.m=Math.min(1,BM.m+dt/0.75); if(BM.m>=1){ BM.pop=1; BM.t=Math.max(BM.t,2); a.purr=b.purr=1; if(BM.at)spawnFx('h',new V3(BM.at.x,BM.at.y,BM.at.z),4,0.35,0.2); Snd.chime(); } }
  const e01=BM.m*BM.m*(3-2*BM.m); bmDraw(BM.k,e01);
  if(!gone||!BM.at){ const p=a.g.position, q=b.g.position, x=(p.x+q.x)/2, z=(p.z+q.z)/2, y=1.5+Math.max(p.y,q.y)*0.8; BM.at=BM.at||{x,y,z}; const e=Math.min(1,dt*7); BM.at.x+=(x-BM.at.x)*e; BM.at.y+=(y-BM.at.y)*e; BM.at.z+=(z-BM.at.z)*e; }
  BM.pop=Math.max(0,BM.pop-dt/1.1); const c=camera.position, far=clamp(1+(Math.hypot(c.x-BM.at.x,c.y-BM.at.y,c.z-BM.at.z)-10)*0.05,0.7,1.6), s=0.5*far*(0.7+0.3*BM.al)*(1+0.3*Math.sin(BM.pop*Math.PI));
  BM.sp.visible=true; BM.sp.material.opacity=BM.al; BM.sp.scale.set(s*2,s,1); BM.sp.position.set(BM.at.x,BM.at.y,BM.at.z); }
function updateBoops(dt){""")
# the nose touch's own growing heart gives way to the filling one
rep("B.sp.scale.set(sc,sc,sc);\n","B.sp.scale.set(sc,sc,sc); const bm=bmPair(B.a,B.b); B.sp.visible=!bm;\n")
rep("addBond(B.a,B.b,5); spawnFx('h',B.sp.position,5,.35); Snd.ding();","addBond(B.a,B.b,5); if(bm)BM.t=Math.max(BM.t,1.8); else spawnFx('h',B.sp.position,5,.35); Snd.ding();")
rep("updateBoops(dt); famTick(dt);","updateBoops(dt); bmTick(dt); famTick(dt);")
rep("addBond(c,o,6); showIcon(c,'sniff',2); showIcon(o,'sniff',2);","const was=getBond(c,o); addBond(c,o,6); if(!pl.a&&bondMeter(c,o,4.4,was)); else { showIcon(c,'sniff',2); showIcon(o,'sniff',2); }")
rep("if(ok){ addBond(a,b,15);","if(ok){ const was=getBond(a,b); addBond(a,b,15); bondMeter(a,b,4.5,was);")
rep("else if(getBond(a,b)>15&&Math.random()<0.05)heartBetween(a,b);","else if(getBond(a,b)>15&&!bmPair(a,b)&&Math.random()<0.05)heartBetween(a,b);")
rep("window.__wm={outInfo","window.__wm={BM,bondMeter,getBond,addBond,DUO,outInfo")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
