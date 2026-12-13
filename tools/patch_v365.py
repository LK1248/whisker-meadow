"""v365: runaways jump the fence (or the shut gate) at a spot that's usually far from the camera, and jump back over on the way home; no lessons or guided hints while a cat is out; a found cat keeps hopping and meowing until it's petted or picked up"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
old="""function runaway(c){ const h=LV().half; const sp=pick(W.hideSpots||[{p:[1.6,-h-2.6]}]);
  const pts=[new V3(0,0,-h+0.5),new V3(0,0,-h-0.7)]; (sp.via||[]).forEach(v=>pts.push(new V3(v[0],0,v[1]))); pts.push(new V3(sp.p[0],0,sp.p[1]));
  c.outside=true; if(tag.c===c)tag.c=null; walkPath(c,planTo(c,0,-h+0.5).concat(pts.slice(1).map(v=>v.clone())),'hide',1.3); c.flick=1; /* around obstacles to the gate, then out */"""
new="""/* where a runaway goes over the fence: between posts on any side, far-from-camera spots much more likely */
function runJumpSpot(){ const B=bnd(), cp=camera.position, C=[]; const sides=[[[B.x0,B.z0],[B.x1,B.z0],0,-1,'n'],[[B.x1,B.z0],[B.x1,B.z1],1,0,'e'],[[B.x1,B.z1],[B.x0,B.z1],0,1,'s'],[[B.x0,B.z1],[B.x0,B.z0],-1,0,'w']];
  for(const [a,b,nx,nz,sd] of sides){ const L=Math.hypot(b[0]-a[0],b[1]-a[1]), n=Math.ceil(L/1.1); for(let i=0;i<n;i++){ const f=(i+0.5)/n, x=a[0]+(b[0]-a[0])*f, z=a[1]+(b[1]-a[1])*f; if(f<0.08||f>0.92)continue; const d=Math.hypot(x-cp.x,z-cp.z); C.push({x,z,nx,nz,sd,w:d*d*d}); } }
  let r=Math.random()*C.reduce((a,q)=>a+q.w,0); for(const q of C){ r-=q.w; if(r<=0)return q; } return C[0]; }
function spotSide(x,z){ const B=bnd(), e=[[x-B.x1,'e'],[B.x0-x,'w'],[B.z0-z,'n'],[z-B.z1,'s']].sort((a,b)=>b[0]-a[0]); return e[0][1]; }
function runaway(c){ const h=LV().half, B=bnd(), J=runJumpSpot(), opp={n:'s',s:'n',e:'w',w:'e'};
  const ji=new V3(J.x-J.nx*0.5,0,J.z-J.nz*0.5), jo=new V3(J.x+J.nx*0.85,0,J.z+J.nz*0.85);
  const spots=(W.hideSpots||[{p:[1.6,-h-2.6]}]).map(q=>({q,sd:spotSide(q.p[0],q.p[1])})).filter(o=>o.sd!==opp[J.sd]);
  const sp=(spots.length?spots:[{q:pick(W.hideSpots||[{p:[1.6,-h-2.6]}]),sd:'n'}]).sort((a,b)=>Math.hypot(a.q.p[0]-jo.x,a.q.p[1]-jo.z)-Math.hypot(b.q.p[0]-jo.x,b.q.p[1]-jo.z))[0];
  const pts=[ji,jo]; if(sp.sd!==J.sd){ const E=[J.sd,sp.sd]; pts.push(new V3(E.includes('e')?B.x1+1.4:B.x0-1.4,0,E.includes('n')?B.z0-1.4:B.z1+1.4)); } /* round the corner, outside the fence */ pts.push(new V3(sp.q.p[0],0,sp.q.p[1]));
  c.outside=true; if(tag.c===c)tag.c=null; walkPath(c,planTo(c,ji.x,ji.z).concat(pts.slice(1).map(v=>v.clone())),'hide',1.3); c.flick=1; /* around obstacles to the fence, over it, then off to hide */"""
rep(old,new)
rep("W.runaway={c,t:0,trail,pawI:0,lastPaw:null,pts,trailMid:pts[1].clone().setY(0.1),looking:false,notified:false};",
    "W.runaway={c,t:0,trail,pawI:0,lastPaw:null,pts,jump:new V3(J.x,0,J.z),jo:jo.clone(),trailMid:jo.clone().setY(0.1),looking:false,notified:false};")
# hop over the fence both ways
rep("    if(c.state==='hiding'){ R.hideT=(R.hideT||0)+dt;",
    "    if(c.state==='path'&&R.jump&&!(c.hopT>0)){ const d=Math.hypot(c.g.position.x-R.jump.x,c.g.position.z-R.jump.z), out=c.pathEnd==='hide'; if(d<0.45&&(out?!R.jOut:(c.pathEnd==='home'&&!R.jBack))){ hop(c,0.95,0.62); if(out)R.jOut=true; else R.jBack=true; } } /* over the fence */\n"
    "    if(c.state==='hiding'){ R.hideT=(R.hideT||0)+dt;")
# gate stays shut for a runaway
rep("for(const c of W.cats){ if(c.away>0||c.carried||c.gateWait)continue; const p=c.g.position, dx=p.x, dz=p.z+h,",
    "for(const c of W.cats){ if(c.away>0||c.carried||c.gateWait||(W.runaway&&W.runaway.c===c))continue; const p=c.g.position, dx=p.x, dz=p.z+h,")
# Go look: to where it went over
rep("cam.goTo=new V3(0,0.3,-LV().half-1.2);","cam.goTo=R.jo?new V3(R.jo.x,0.3,R.jo.z):new V3(0,0.3,-LV().half-1.2);")
# no lessons / guided hints while a cat is out (the look-for-it hint still shows)
rep("if(brushReady()&&uiGapOk()&&!petRecent()&&!boopAsk())startBrushTut();","if(brushReady()&&!W.runaway&&uiGapOk()&&!petRecent()&&!boopAsk())startBrushTut();")
rep("if(pairReady()&&uiGapOk()&&!petRecent()&&!boopAsk())startPairTut();","if(pairReady()&&!W.runaway&&uiGapOk()&&!petRecent()&&!boopAsk())startPairTut();")
rep("for(const h of HINTS){ if(hintDone.has(h.id)||(hintRetry[h.id]&&W.time<hintRetry[h.id]))continue;","for(const h of HINTS){ if(hintDone.has(h.id)||(hintRetry[h.id]&&W.time<hintRetry[h.id]))continue; if(W.runaway&&h.id!=='find')continue; /* a cat is out: nothing gets in the way of looking for it */")
# found cat: no give-up timer
rep("  if(U.t>75){ c.reunion=null; c.reuHalf=false; W.runaway?comeHome(c):outsideHome(c); } }","  }")
open(p,'w',encoding='utf-8').write(s); print('patched v365')
