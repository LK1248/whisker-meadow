# v463: caretakers pet cats on cat trees where they sit, arms up to the cat's head, on a step stool if it's high up
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("function helperDecide(hp){",
"""/* ---- a cat up on a perch is petted where it sits: standing, arms up to its head, on a step stool if it's high ---- */
function perchHeadAt(c){ const p=c.g.position, r=0.5*c.g.scale.x; return [p.x+Math.sin(c.heading)*r,p.z+Math.cos(c.heading)*r]; }
function reachSpot(hp,c){ /* free ground beside the cat's head */ const [hx,hz]=perchHeadAt(c), p=hp.g.position, O=navObst(); let best=null, bv=1e9;
  for(let R=0.46;R<=0.86;R+=0.08)for(let i=0;i<20;i++){ const a=i*Math.PI/10, x=hx+Math.sin(a)*R, z=hz+Math.cos(a)*R; if(!inB(x,z,0.35)||inPond(x,z,0.3)||O.some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2]+0.24)||(W.decoObst||[]).some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2]+0.25)||helpers.some(h=>h!==hp&&dist2(h.g.position,{x,z})<0.6))continue;
    const v=R*6+Math.abs(angDiff(a,c.heading))*0.5+Math.hypot(x-p.x,z-p.z)*0.25; if(v<bv){ bv=v; best={x,z,hx,hz,c}; } }
  return best; }
function reachable(c){ return c.state==='perch'&&!c.climb&&!(c.leaveT>0)&&c.stT>0; }
function helperDrop(hp,t=1){ if(hp.task&&hp.task.cat&&hp.task.cat.helped===hp)hp.task.cat.helped=null; hp.task=null; hp.reachP=null; hp.route=null; hp.state='idle'; hp.t=t; }
function stoolFor(hp){ if(hp.stool)return hp.stool; const g=new THREE.Group(), W0=0xd9a878, L0=0xb98556; g.legs=[1,-1].map(sx=>{ const l=mesh(G.box,L0,{p:[0.17*sx,0.5,0],s:[0.045,1,0.3]}); g.add(l); return l; }); g.top=mesh(G.box,W0,{p:[0,1,0],s:[0.46,0.05,0.38]}); g.add(g.top); g.steps=[0,1,2].map(()=>{ const q=mesh(G.box,W0,{s:[0.36,0.04,0.14]}); g.add(q); return q; }); g.visible=false; hp.g.add(g); return hp.stool=g; }
function stoolSize(st,H){ st.H=H; for(const l of st.legs){ l.scale.y=H-0.04; l.position.y=(H-0.04)/2; } st.top.position.y=H-0.025; const n=Math.max(0,Math.ceil(H/0.3)-1); st.steps.forEach((q,i)=>{ q.visible=i<n; q.position.set(0,H*(i+1)/(n+1),-0.2); }); }
const RH_A=new THREE.Vector3(), RH_B=new THREE.Vector3(), RH_D=new THREE.Vector3(0,-1,0), RH_Q=new THREE.Quaternion();
function helperReach(hp,dt,t){ /* the pose; everything eases back when it's over */ const on=hp.state==='reach', p=hp.g.position; if(!on&&!(hp.rk>0)&&!(p.y>0))return; const c=on&&hp.task?hp.task.cat:null, k=Math.min(1,dt*5);
  if(c){ c.head.getWorldPosition(RH_A); hp.headAt=(hp.headAt||new V3()).copy(RH_A); hp.headK=c.g.scale.x*c.head.scale.x; }
  const up=on&&hp.lift||0; p.y=lerp(p.y,up,Math.min(1,dt*(on?4:7))); if(!up&&p.y<0.01)p.y=0;
  if(up||p.y>0){ const st=stoolFor(hp); if(up&&st.H!==up)stoolSize(st,up); const v=on?1:clamp(p.y/(st.H||1)*2,0.01,1); st.vis=lerp(st.vis||0.01,v,Math.min(1,dt*9)); st.visible=p.y>0||on; st.position.y=-p.y; st.scale.set(st.vis,Math.min(st.vis,on?1:Math.max(0.02,p.y/st.H)),st.vis); if(on)st.scale.y=clamp(p.y/st.H,0.02,1); } else if(hp.stool){ hp.stool.visible=false; hp.stool.vis=0.01; }
  const ready=on&&hp.rt>0.25; hp.rk=ready?Math.min(1,(hp.rk||0)+dt*2.2):Math.max(0,(hp.rk||0)-dt*2.5); const e=hp.rk*hp.rk*(3-2*hp.rk), H=hp.headAt; if(!H)return;
  hp.head.rotation.x=lerp(hp.head.rotation.x,on?clamp((p.y+1.48-H.y)*0.9,-0.55,0.4):0,k);
  hp.g.updateWorldMatrix(true,true); const q=hp.headK||1, ux=Math.sin(hp.heading), uz=Math.cos(hp.heading);
  hp.arms.forEach((A,i)=>{ const sx=i?-1:1, w=Math.sin(t*(i?1.7:2.4)+i), o=i?[0.17,-0.05+0.03*w,0.1]:[0.05+0.03*w,0.17+0.02*w,0.05+0.11*w]; /* one hand strokes over the head, the other one holds a cheek: [aside, up, nearer] */
    RH_B.set(H.x+(uz*sx*o[0]-ux*o[2])*q,H.y+o[1]*q,H.z+(-ux*sx*o[0]-uz*o[2])*q); hp.hips.worldToLocal(RH_B); RH_B.sub(A.position); const L=RH_B.length()||1; RH_B.divideScalar(L);
    A.rotation.set(A.rotation.x*(1-e),0,0); RH_Q.setFromUnitVectors(RH_D,RH_B); A.quaternion.slerp(RH_Q,e); A.scale.y=lerp(1,clamp((L-0.03)/0.46,0.8,1.4),e); }); }
function helperDecide(hp){""")
rep("&&!['sleep','litter','perch','eat','laser','chase','stalkBird','romp'].includes(c.state)&&!(handOn(c)&&c.petT>0));","&&!['sleep','litter','eat','laser','chase','stalkBird','romp'].includes(c.state)&&(c.state!=='perch'||reachable(c))&&!(handOn(c)&&c.petT>0));")
rep("const cp=c.g.position, d=dist2(p,cp)||1; const R=0.42+0.6*c.g.scale.x; hp.target.set(cp.x+(p.x-cp.x)/d*R,0,cp.z+(p.z-cp.z)/d*R); }",
"""if(c.state==='perch'){ if(c.climb||c.leaveT>0){ hp.reachP=null; hp.route=null; hp.speed=lerp(hp.speed,0,Math.min(1,dt*6)); if(hp.t<=0)helperDrop(hp); hp.target.copy(p); } /* on its way up or down: wait and see */
        else { const h=perchHeadAt(c), q=hp.reachP; if(!q||q.c!==c||Math.hypot(q.hx-h[0],q.hz-h[1])>0.15)hp.reachP=reachSpot(hp,c); if(!hp.reachP){ helperDrop(hp); return; } hp.target.set(hp.reachP.x,0,hp.reachP.z); c.helpU=W.time; /* it saw you coming */ } }
      else { hp.reachP=null; const cp=c.g.position, d=dist2(p,cp)||1; const R=0.42+0.6*c.g.scale.x; hp.target.set(cp.x+(p.x-cp.x)/d*R,0,cp.z+(p.z-cp.z)/d*R); } }
    if(hp.state!=='walk'||(hp.task&&hp.task.cat&&hp.task.cat.state==='perch'&&!hp.reachP)){ hp.g.rotation.y=hp.heading; return; }""")
rep("  else if(hp.state==='kneel'){\n    hp.speed=0; const tk=hp.task;",
"""  else if(hp.state==='reach'){ hp.speed=0; hp.rt+=dt; const c=hp.task.cat, s=c.s, q=hp.reachP, k=Math.min(1,dt*3);
    if(c.away>0||c.carried||c.leaving||c.outside||c.state!=='perch'||c.climb)helperDrop(hp,rand(1.2,2));
    else { p.x=lerp(p.x,q.x,k); p.z=lerp(p.z,q.z,k); const h=perchHeadAt(c); hp.heading=angLerp(hp.heading,Math.atan2(h[0]-p.x,h[1]-p.z),Math.min(1,dt*6)); c.helpU=W.time; c.helpBy=hp;
      if(hp.rk>0.8){ c.purr=Math.max(c.purr,0.4); hp.tick-=dt; if(hp.tick<=0){ hp.tick=1.1; s.aff=Math.min(100,s.aff+1.1); if(s.aff<70)s.aff=Math.min(70,s.aff+0.5); s.groom=Math.min(100,s.groom+3); s.fun=Math.min(100,s.fun+2); if(Math.random()<0.35)spawnFx('h',c.g.position.clone().setY(c.g.position.y+0.8),1); } }
      if(hp.t<=0)helperDrop(hp,rand(1.5,3)); } }
  else if(hp.state==='kneel'){\n    hp.speed=0; const tk=hp.task;""")
rep("  hp.g.rotation.y=hp.heading;\n}\nfunction helperHold","  hp.g.rotation.y=hp.heading; helperReach(hp,dt,t);\n}\nfunction helperHold")
rep("    if(c.s.aff<30&&Math.random()<0.4){ c.helped=null; showIcon(c,'huff',1.2); walkAway(c,false);",
"""    if(c.state==='perch'){ const q=hp.reachP; if(!q||c.climb||Math.hypot(q.x-hp.g.position.x,q.z-hp.g.position.z)>0.3){ helperDrop(hp); return; } if(c.s.aff<30&&Math.random()<0.4){ showIcon(c,'huff',1.2); helperDrop(hp,2); return; } /* not now, but it stays up there */
      const hy=c.g.position.y+0.42*c.g.scale.y, L=hy-1.55; hp.lift=L>0.12?Math.min(1.25,L):0; hp.state='reach'; hp.t=rand(5.5,7.5); hp.rt=0; hp.tick=0.3; return; }
    if(c.s.aff<30&&Math.random()<0.4){ c.helped=null; showIcon(c,'huff',1.2); walkAway(c,false);""")
rep("if(W.time-Math.max(c.petU??-99,c.brushU??-99,","if(W.time-Math.max(c.petU??-99,c.brushU??-99,c.helpU??-99,")
rep("baseY=c.perchY||1.15; tailUp=lerp(-1.2,tailUp,k); swish=lerp(0.25,swish,k); }","baseY=c.perchY||1.15; tailUp=lerp(-1.2,tailUp,k); swish=lerp(0.25,swish,k); if(c.helpBy&&c.helpBy.state==='reach'&&W.time-c.helpU<0.3){ const q=c.helpBy.g.position; hy=clamp(angDiff(c.heading,Math.atan2(q.x-c.g.position.x,q.z-c.g.position.z)),-0.6,0.6); eye=0.35; } }")
rep("window.__wm={collide,","window.__wm={helpers,makeHelper,updateHelper,reachSpot,collide,")
open(p,'w',encoding='utf-8',newline='').write(s)
