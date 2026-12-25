import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("c.fenceJ=[c.g.position.x,c.g.position.z,R.jump.x+nx*k,R.jump.z+nz*k];","{ const lx=R.jump.x+nx*k, lz=R.jump.z+nz*k; c.fenceJ=[c.g.position.x,c.g.position.z,lx,lz]; let bi=-1, bd=1.6; (c.path||[]).forEach((q,i)=>{ const e=Math.hypot(q.x-lx,q.z-lz); if(e<bd&&(q.x-R.jump.x)*nx*k+(q.z-R.jump.z)*nz*k>0){ bd=e; bi=i; } }); if(bi>=0)c.path=c.path.slice(c.path.length>bi+1?bi+1:bi); } /* and on from where it lands */")
rep("  for(const c of cs){ if(!passing(c)){ fence(c); continue; }","  for(const c of cp)if(fixed(c)&&c.state!=='perch')for(const m of PPL){ const q=m.g.position; for(const cc of catCircles(c)){ const dx=q.x-cc[0], dz=q.z-cc[1], d=Math.hypot(dx,dz)||0.001, k=cc[2]+0.2-d; if(k>0){ q.x+=dx/d*k; q.z+=dz/d*k; } } } /* people keep off cats in a bed or the litter box */\n  for(const c of cs){ if(!passing(c)){ fence(c); continue; }")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
P='tools/sim/collide_bot.js'; s=io.open(P,encoding='utf-8').read()
rep("COL.hit('i'+a.id+'_'+items.indexOf(it),best,'cat-'+it.kind,COL.tag(a),it.kind,()=>at(a));","COL.hit('i'+a.id+'_'+items.indexOf(it),best,'cat-'+it.kind,COL.tag(a),it.kind,()=>at(a)+' solver '+catCircles(a).map(q=>(q[2]+r-Math.hypot(q[0]-it.pos.x,q[1]-it.pos.z)).toFixed(2))+' real '+sa.map(p=>(p[3]*0.9+r-Math.hypot(p[0]-it.pos.x,p[2]-it.pos.z)).toFixed(2))+' hd '+(a.heading-a.g.rotation.y).toFixed(2)+' item '+it.pos.x.toFixed(1)+','+it.pos.z.toFixed(1)+' near '+items.filter(o=>o!==it&&dist2(o.pos,it.pos)<2).map(o=>o.kind+dist2(o.pos,it.pos).toFixed(1)));")
io.open(P,'w',encoding='utf-8',newline='').write(s)
