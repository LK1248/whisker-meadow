import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
# head a little bigger than drawn, so faces don't sink into each other
rep("hr=0.24*s*(1+0.28*(1-c.age));","hr=0.275*s*(1+0.28*(1-c.age));")
# body as one long shape: a thin post can't end up between front and back legs
rep("function above(x,y){","""function spinePush(c,ox,oz,r,max=9){ const C=catCircles(c), p=c.g.position; let hit=false; for(const [a,b] of [[C[1],C[0]],[C[0],C[2]]]){ const ex=b[0]-a[0], ez=b[1]-a[1], L2=ex*ex+ez*ez||1e-6, t=clamp(((ox-a[0])*ex+(oz-a[1])*ez)/L2,0,1); let dx=a[0]+ex*t-ox, dz=a[1]+ez*t-oz, d=Math.hypot(dx,dz); const R=a[2]+(b[2]-a[2])*t+r; if(d>=R)continue;
    if(d<0.02){ const L=Math.sqrt(L2); dx=ez/L; dz=-ex/L; d=1; hit=true; const k=Math.min(R,max); p.x+=dx*k; p.z+=dz*k; } else { hit=true; const k=Math.min(R-d,max); p.x+=dx/d*k; p.z+=dz/d*k; } return hit; } return hit; }
function above(x,y){""")
rep("for(const cc of catCircles(c)){ const dx=cc[0]-q[0], dz=cc[1]-q[1], d=Math.hypot(dx,dz)||0.001, m=cc[2]+q[2]-d; if(m>0){ hit=true; const k=Math.min(m,st); c.g.position.x+=dx/d*k; c.g.position.z+=dz/d*k; } } }","if(spinePush(c,q[0],q[1],q[2],st))hit=true; }")
rep("for(const o of obs)for(const cc of catCircles(c)){ const dx=cc[0]-o[0],dz=cc[1]-o[1],d=Math.hypot(dx,dz)||0.001,m=cc[2]+o[2]; if(d<m){ c.g.position.x+=dx/d*(m-d); c.g.position.z+=dz/d*(m-d); } } }","for(const o of obs)spinePush(c,o[0],o[1],o[2]); }")
# nose touches and head licks: heads may meet, bodies may not
rep("dist2(a.g.position,b.g.position)>(1.0*(a.g.scale.x+b.g.scale.x))**2||(a.state==='boop'&&a.boopP===b))continue;","dist2(a.g.position,b.g.position)>(1.0*(a.g.scale.x+b.g.scale.x))**2)continue; const kiss=a.state==='boop'&&a.boopP===b||b.state==='boop'&&b.boopP===a;")
rep("m=ca[2]+cb[2];\n        if(d<m){ let wa","m=(ca[2]+cb[2])*(kiss?0.8:1);\n        if(d<m){ let wa")
# jumps: nothing tall along the way
rep("  if(!clearAt(c,p.x+ux*dist,p.z+uz*dist,Math.atan2(ux,uz))){","  if(!clearAt(c,p.x+ux*dist,p.z+uz*dist,Math.atan2(ux,uz))||tallObst().some(([ox,oz,r])=>{ const al=clamp((ox-p.x)*ux+(oz-p.z)*uz,0,dist); return Math.hypot(p.x+ux*al-ox,p.z+uz*al-oz)<r+0.42*c.g.scale.x; })){")
rep("  if(!clearAt(c,p.x+ux*dist","  const pp=people(); if(pp.some(m=>{ const q=m.g.position, al=clamp((q.x-p.x)*ux+(q.z-p.z)*uz,0,dist); return Math.hypot(p.x+ux*al-q.x,p.z+uz*al-q.z)<0.55; })){ c.vaultCD=1; return; }\n  if(!clearAt(c,p.x+ux*dist")
# roofs keep their posts clear of furniture, furniture keeps clear of roof posts
rep("if(v>0)return new V3(x,0,z); if(v>bv)","if(kind){ if(roof)for(const it of items){ if(it.kind==='shelter')continue; const r=footR(it.kind); if(TALL[it.kind])v=Math.min(v,Math.hypot(it.pos.x-x,it.pos.z-z)-r-1.6); for(const a of [-1.1,1.1])for(const b of [-1.1,1.1])v=Math.min(v,Math.hypot(it.pos.x-x-a,it.pos.z-z-b)-r-0.62); } else for(const it of items){ if(it.kind!=='shelter')continue; if(TALL[kind])v=Math.min(v,Math.hypot(it.pos.x-x,it.pos.z-z)-F0-1.6); for(const [a,b] of it.posts)v=Math.min(v,Math.hypot(it.pos.x+a-x,it.pos.z+b-z)-F0-0.62); } } if(v>0)return new V3(x,0,z); if(v>bv)")
rep("for(let k=0;k<240;k++){ const q=rIn(edge), x=q.x","for(let k=0;k<(kind?700:240);k++){ const q=rIn(edge), x=q.x")
# runaways clear the fence in one real leap
rep("if(d<0.45&&(out?!R.jOut:(c.pathEnd==='home'&&!R.jBack))){ hop(c,0.95,0.62); if(out)R.jOut=true; else R.jBack=true; } }",
"if(d<1&&(out?!R.jOut:(c.pathEnd==='home'&&!R.jBack))){ const nx=(R.jo.x-R.jump.x)/0.85, nz=(R.jo.z-R.jump.z)/0.85, k=out?1.05:-1.05; hop(c,1.05,0.72); c.fenceJ=[c.g.position.x,c.g.position.z,R.jump.x+nx*k,R.jump.z+nz*k]; if(out)R.jOut=true; else R.jBack=true; } }\n    if(c.fenceJ){ if(c.hopT>0&&c.state==='path'){ const [ax,az,bx,bz]=c.fenceJ, u=clamp(1-c.hopT/c.hopDur,0,1); c.g.position.x=lerp(ax,bx,u); c.g.position.z=lerp(az,bz,u); c.heading=Math.atan2(bx-ax,bz-az); } else c.fenceJ=null; }")
rep("['flop','sleep','pet'].includes(c.state)?0.62*c.g.scale.x:0.35;","['flop','sleep','pet','nip','idle','groom'].includes(c.state)&&c.speed<0.3?0.6*c.g.scale.x:0.38;")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
P='tools/sim/collide_bot.js'; s=io.open(P,encoding='utf-8').read()
rep("if(w.max.y<0.14||","if(w.max.y<0.14||it.kind==='shelter'&&w.max.y<0.25/* soft cushions, meant to be lain on */||")
io.open(P,'w',encoding='utf-8',newline='').write(s)
