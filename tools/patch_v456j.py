import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("function spinePush(c,ox,oz,r,max=9){ const C=catCircles(c), p=c.g.position;","function spinePush(c,ox,oz,r,max=9){ const p=c.g.position; if(Math.abs(ox-p.x)>r+1.4||Math.abs(oz-p.z)>r+1.4)return false; const C=catCircles(c);")
rep("for(const it of items){ if(PARTS[it.kind]){","for(const it of items){ if(Math.abs(it.pos.x-c.g.position.x)>3.5||Math.abs(it.pos.z-c.g.position.z)>3.5)continue; if(PARTS[it.kind]){")
rep("if(c.vault||c.useItem===it||it.kind==='nip'&&","if(c.useItem===it||c.vault&&it.kind==='nip'||it.kind==='nip'&&")
rep("||(air(c)||c.vault)&&(!it.posts||c.vault))continue;","||(air(c)||c.vault)&&!it.posts)continue;")
rep("iter>4?0.6:back?0.25:0.9","iter>4?0.6:back?0.6:0.9")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
P='tools/sim/collide_bot.js'; s=io.open(P,encoding='utf-8').read()
rep("q-COL.w0>100000","q-COL.w0>200000")
rep("()=>kd+' '+Math.max(","()=>kd+' moved '+[a,b].map(c=>c.colP?Math.hypot(c.g.position.x-c.colP[0],c.g.position.z-c.colP[1]).toFixed(2)+(c.colR||''):'-')+' it'+solIt+' '+Math.max(")
rep("()=>at(a)+' solver '","()=>at(a)+' moved '+(a.colP?Math.hypot(a.g.position.x-a.colP[0],a.g.position.z-a.colP[1]).toFixed(2):'-')+' it'+solIt+' solver '")
rep("COL.sph=c=>","{ const f0=collide; collide=()=>{ f0(); for(const c of W.cats)c.colP=[c.g.position.x,c.g.position.z]; }; }\nCOL.sph=c=>")
io.open(P,'w',encoding='utf-8',newline='').write(s)
