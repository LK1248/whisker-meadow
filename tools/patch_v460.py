# v460: bowls stay solid for the cats eating from them, the water fountain is solid, and every eater has its own place at the bowl
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("function approach(c,it,off=0.6){","""/* the water fountain beside the top bowl */
function fount(it){ if(it.kind!=='bowl'||!(it.tier>=3))return null; const r=it.mesh?it.mesh.rotation.y:0; return [it.pos.x+0.6*Math.cos(r),it.pos.z-0.6*Math.sin(r),0.31]; }
const eatOff=c=>0.56*c.g.scale.x+0.27; /* chin over the rim, paws outside */
/* how far an eater's chest or rump is inside its bowl (its head may be over it) */
function bowlDeep(it,C,s){ let k=0, q=C[0]; for(const [b,m] of [[C[0],0.51*s**0.5],[C[1],0.34+0.25*s]]){ const d=m-Math.hypot(b[0]-it.pos.x,b[1]-it.pos.z); if(d>k){ k=d; q=b; } } return [k,q]; }
/* a free place at the bowl: not where another cat eats or is heading, not at the fountain, not against something */
function bowlSpot(c,b){ const F=fount(b), off=eatOff(c), p=c.g.position, a0=Math.atan2(p.x-b.pos.x,p.z-b.pos.z), at=[], O=navObst().filter(q=>q[0]!==b.pos.x||q[1]!==b.pos.z);
  for(const o of W.cats)if(o!==c&&!(o.away>0)&&!o.carried){ const q=o.state==='eat'&&o.useItem===b?o.g.position:o.state==='walk'&&o.after==='eat'&&o.afterData===b?o.target:null; if(q)at.push(Math.atan2(q.x-b.pos.x,q.z-b.pos.z)); }
  const fa=F&&Math.atan2(F[0]-b.pos.x,F[1]-b.pos.z); for(let k=0;k<24;k++){ const a=a0+(k%2?1:-1)*Math.ceil(k/2)*0.262; if(F&&Math.abs(angDiff(fa,a))<1.15||at.some(q=>Math.abs(angDiff(q,a))<1.4))continue; const sx=Math.sin(a), cz=Math.cos(a), x=b.pos.x+sx*off, z=b.pos.z+cz*off, sc=c.g.scale.x; if(!inB(x+sx*0.55*sc,z+cz*0.55*sc,0.2)||inPond(x,z,0.45))continue;
    if(O.some(q=>[-0.27,0.27].some(f=>Math.hypot(q[0]-x-sx*f*sc,q[1]-z-cz*f*sc)<q[2]+0.28*sc)))continue; return [x,z]; } return null; }
function approach(c,it,off=0.6){""")
rep("const b=nearest(items.filter(i=>i.kind==='bowl'&&i.portions>0),c); if(b){ const [x,z]=approach(c,b,0.74); goTo(c,x,z,'eat',b); return; }",
    "const b=nearest(items.filter(i=>i.kind==='bowl'&&i.portions>0&&(i.eatQ=bowlSpot(c,i))),c); if(b){ goTo(c,b.eatQ[0],b.eatQ[1],'eat',b); return; }")
rep("if(a==='eat'&&it.portions>0){ setState(c,'eat',3.5);","if(a==='eat'&&it.portions>0){ if(dist2(c.g.position,it.pos)>eatOff(c)+0.3){ setState(c,'idle',rand(0.6,1.4)); return; } /* not at the bowl yet */ setState(c,'eat',3.5);")
rep("case 'eat': if(c.stT<=0){","case 'eat': if(c.useItem){ const b=c.useItem.pos, q=c.g.position; c.heading=angLerp(c.heading,Math.atan2(b.x-q.x,b.z-q.z),Math.min(1,dt*5)); if(dist2(q,b)>eatOff(c)+0.4){ setState(c,'idle',rand(0.3,0.8)); break; } } /* pushed away: comes back */ if(c.stT<=0){")
rep("c.gateWait||['greet','bye'].includes(c.state)?0.12:c.state==='path'?0.4:1;","c.gateWait||['greet','bye'].includes(c.state)?0.12:c.state==='eat'?0.3:c.state==='path'?0.4:1;")
# the solver
rep("        if(!it.posts&&(c.afterData===it&&!(c.state==='walk'&&!c.after)","        if(it.kind==='bowl'&&!air(c)&&!c.vault){ const F=fount(it); if(F)spinePush(c,F[0],F[1],F[2]); if(c.useItem===it||c.afterData===it&&c.after==='eat'){ const [k,q]=bowlDeep(it,catCircles(c),c.g.scale.x); if(k>1e-3){ if(k>0.015)jamBusy=true; const dx=q[0]-it.pos.x, dz=q[1]-it.pos.z, d=Math.hypot(dx,dz)||0.01; c.g.position.x+=dx/d*k; c.g.position.z+=dz/d*k; } continue; } }\n        if(!it.posts&&(c.afterData===it&&!(c.state==='walk'&&!c.after)")
rep("if(Math.hypot(it.pos.x-x,it.pos.z-z)>3.5||it.kind==='ball'&&it.tier===1||it.kind==='nip'||c.useItem===it||","if(Math.hypot(it.pos.x-x,it.pos.z-z)>3.5||it.kind==='ball'&&it.tier===1||it.kind==='nip')continue; if(it.kind==='bowl'){ const F=fount(it); if(F)put(F[0],F[1],F[2]); if(c.useItem===it||c.afterData===it&&c.state==='walk'){ m=Math.max(m,bowlDeep(it,B,c.g.scale.x)[0]); continue; } } if(c.useItem===it||")
rep("const r=itemR(it); if(r&&!(it.kind==='ball'&&it.tier===1))L.push([it.pos.x,it.pos.z,r]); }","const r=itemR(it), F=fount(it); if(F)L.push(F); if(r&&!(it.kind==='ball'&&it.tier===1))L.push([it.pos.x,it.pos.z,r]); }")
rep("if(c.useItem===it||c.afterData===it&&!(it.kind==='tree'||it.kind==='gym'))continue; let r=itemR(it);","{ const F=fount(it); if(F)L.push([F[0],F[1],F[2],'big',0,'bowl']); } if(it.kind==='bowl'&&c.after==='eat'&&c.afterData===it){ L.push([it.pos.x,it.pos.z,0.24,'big',0,'bowl']); continue; } if(c.useItem===it||c.afterData===it&&!(it.kind==='tree'||it.kind==='gym'))continue; let r=itemR(it);")
open(p,'w',encoding='utf-8',newline='').write(s)
# the scanner: the fountain, and eaters at their own bowl
p='tools/sim/collide_bot.js'; s=open(p,encoding='utf-8',newline='').read()
a="      if(!['swim','leapIn','pondwatch'].includes(a.state)&&!air)for"
rep(a,"""      if(!air)for(const it of items){ if(it.kind!=='bowl'||Math.hypot(it.pos.x-pa.x,it.pos.z-pa.z)>2.4)continue; const T3=it.tier>=3, r=it.mesh.rotation.y, fx=it.pos.x+0.6*Math.cos(r), fz=it.pos.z-0.6*Math.sin(r); let f=0, b=0; if(T3)for(const p of sa)f=Math.max(f,p[3]*0.9+0.3-Math.hypot(p[0]-fx,p[2]-fz)); if(f>COL.TH*1.5)COL.hit('u'+a.id+'_'+items.indexOf(it),f,'cat-fountain',COL.tag(a),'fountain',()=>at(a));
        if(a.useItem===it||a.afterData===it)for(const L of a.legs){ L.children[1].getWorldPosition(cv); if(cv.y<0.3)b=Math.max(b,0.32+0.08*a.g.scale.x-Math.hypot(cv.x-it.pos.x,cv.z-it.pos.z)); } if(b>COL.TH)COL.hit('w'+a.id+'_'+items.indexOf(it),b,'cat-bowl',COL.tag(a),'own bowl',()=>at(a)); }
"""+a)
open(p,'w',encoding='utf-8',newline='').write(s)
