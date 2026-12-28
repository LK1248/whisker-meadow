"""v495: cats after the laser leap right over cat trees again, high enough to clear them"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("function vaultMove(c,wp,dt){","""/* right over a cat tree: from a good run-up away, in one real arc that clears the top with the whole body */
function treeLeap(c,to){ if(c.hopT>0||c.landTo||c.unj||!(c.speed>1.4)||c.g.scale.x<0.7||W.time<(c.tlCD||0)||weather.raining)return false; const p=c.g.position, dx=to.x-p.x, dz=to.z-p.z, L=Math.hypot(dx,dz), sc=c.g.scale.x; if(L<3)return false; const U=dx/L, Z=dz/L;
  for(const it of items){ if(it.kind!=='tree'||(it.occ||[]).some(Boolean)||W.time<(it.leapT||0))continue; const ox=it.pos.x-p.x, oz=it.pos.z-p.z, t=ox*U+oz*Z, R=1.45+0.85*sc; if(t<R-0.15||t>R+0.7||Math.abs(ox*Z-oz*U)>0.6||L<t+1||Math.abs(angDiff(c.heading,Math.atan2(U,Z)))>1.2)continue;
    c.tlCD=W.time+0.12; const h0=Math.atan2(ox,oz), dur=2*Math.sqrt(2*(Math.max(...it.spots.map(q=>q[1]))+0.5)/9.8)*0.85; let D=0, ux=0, uz=0, a2=0; /* a free place to come down: straight on, or a little to one side */
    for(const [w,e] of [[0,0],[0.12,0],[-0.12,0],[0,0.4],[0.22,0.1],[-0.22,0.1],[0.12,0.5],[-0.12,0.5]]){ const h=h0+w, X=Math.sin(h), Y=Math.cos(h), d=t+R+e, lx=p.x+X*d, lz=p.z+Y*d; if(!inB(lx,lz,0.7)||inPond(lx,lz,0.6)||!clearAt(c,lx,lz,h)||W.cats.some(o=>o!==c&&!(o.away>0)&&o.g.visible&&(o.overT||Math.hypot(o.g.position.x+Math.sin(o.heading)*(o.speed||0)*0.5-lx,o.g.position.z+Math.cos(o.heading)*(o.speed||0)*0.5-lz)<0.9)))continue; D=d; ux=X; uz=Y; a2=h; break; } if(!D)continue;
    const by=(x,z,r)=>{ const al=clamp((x-p.x)*ux+(z-p.z)*uz,0,D); return Math.hypot(p.x+ux*al-x,p.z+uz*al-z)<r+0.4*sc; }; if(tallObst().some(([x,z,r])=>Math.hypot(x-it.pos.x,z-it.pos.z)>1&&by(x,z,r))||items.some(o=>o!==it&&(o.kind==='shelter'&&by(o.pos.x,o.pos.z,1.9)||o.kind==='oak'&&by(o.pos.x,o.pos.z,3)))||people().some(m=>by(m.g.position.x,m.g.position.z,0.35)))continue;
    const H=Math.max(...it.spots.map(q=>q[1]))+0.5; hop(c,H,dur); c.hopH=H; c.leap=true; c.vault=true; c.overT=it; c.vaultD=new V3(ux,0,uz); c.vaultV=D/dur; c.heading=a2; c.lPath=null; c.vaultCD=1.6; c.tlCD=W.time+4; it.leapT=W.time+dur*0.8; W.stat.treeLeaps=(W.stat.treeLeaps||0)+1; rec('vault',c.name+' over tree'); return true; }
  return false; }
function vaultMove(c,wp,dt){""")
rep("c.jump=Math.sin(clamp(1-c.hopT/c.hopDur,0,1)*Math.PI)*c.hopH; } else { c.jump=0; c.leap=false; }","const q=clamp(1-c.hopT/c.hopDur,0,1); c.jump=(c.overT?4*q*(1-q):Math.sin(q*Math.PI))*c.hopH; if(c.overT&&!(c.hopT>0)){ c.overT=null; c.vault=false; c.leap=false; c.pounceT=Math.max(c.pounceT||0,0.25); } } else { c.jump=0; c.leap=false; c.overT=null; }")
rep("c.target.copy(c.lPath?c.lPath[0]:laser.pos); c.target.y=0; } const d=dist2(","c.target.copy(c.lPath?c.lPath[0]:laser.pos); c.target.y=0; } treeLeap(c,laser.pos); const d=dist2(")
rep("if(PARTS[it.kind]){ /* its real shape; the push is gentle, so nothing pops */ if(c.useItem===it||","if(PARTS[it.kind]){ /* its real shape; the push is gentle, so nothing pops */ if(c.useItem===it||c.overT===it||")
rep("window.__wm={","window.__wm={treeLeap,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
