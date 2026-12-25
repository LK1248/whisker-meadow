import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
# --- every visible cat on the ground is solid, also on its way through the gate
rep("function solid(c){ return c.away<=0&&!c.carried&&!c.outside&&!c.leaving&&!['litter','perch'].includes(c.state)&&!(c.state==='sleep'&&c.useItem); }",
"""function solid(c){ return c.away<=0&&!c.carried&&c.g.visible&&!['litter','perch'].includes(c.state)&&!(c.state==='sleep'&&c.useItem); }
function passing(c){ return !!(c.outside||c.leaving); } /* on its way through the gate, or outside: the fence doesn't hold it */
function people(){ const L=helpers.filter(h=>h.g.visible); if(W.family)for(const m of W.family.members)if(m.g.visible)L.push(m); if(W.dropoff&&W.dropoff.p&&W.dropoff.p.g.visible)L.push(W.dropoff.p); return L; }
/* cats lounging where another one is walking in or out get up and step aside */
let laneT=0;
function laneTick(dt){ laneT-=dt; if(laneT>0)return; laneT=0.2; for(const c of W.cats){ if(c.state!=='path'||c.away>0||!c.path||!c.path.length||c.gateWait||!inB(c.g.position.x,c.g.position.z,-1.6))continue; let ax=c.g.position.x, az=c.g.position.z, left=2.6;
    for(const q of c.path){ if(left<=0)break; const dx=q.x-ax, dz=q.z-az, L=Math.hypot(dx,dz)||0.01, ux=dx/L, uz=dz/L, n=Math.min(L,left);
      for(const o of W.cats){ if(o===c||o.away>0||o.carried||passing(o)||o.petT>0||o.pinP||o.hopT>0||o.landTo||lessonCat(o)||(o.yieldT||0)>W.time||(o.useItem&&o.state!=='idle'))continue; if(!['idle','walk','groom','watch','sleep','flop','itch','pondwatch'].includes(o.state))continue;
        const rx=o.g.position.x-ax, rz=o.g.position.z-az, al=rx*ux+rz*uz, lt=rx*uz-rz*ux; if(al<-0.4||al>n+0.8||Math.abs(lt)>(['sleep','flop'].includes(o.state)?0.5:0.85))continue;
        let best=null, bs=1e9; for(const sd of [1,-1])for(const r of [1.3,1.9]){ const x=clampX(ax+ux*al+uz*sd*r,0.5), z=clampZ(az+uz*al-ux*sd*r,0.5); let k=Math.hypot(x-o.g.position.x,z-o.g.position.z); if(Math.abs((x-ax)*uz-(z-az)*ux)<0.9)k+=5; for(const e of W.cats)if(e!==o&&e.away<=0&&dist2(e.g.position,{x,z})<1.1)k+=1.5; if(k<bs){ bs=k; best=[x,z]; } }
        o.yieldT=W.time+1.6; goTo(o,best[0],best[1],null); o.run=al<1.3; }
      ax=q.x; az=q.z; left-=L; } } }
/* the nearest place to set a cat down: clear of the other cats, the furniture and the water */
function clearAt(c,x,z,h=c.heading){ const sc=c.g.scale.x, sh=Math.sin(h), ch=Math.cos(h), B=[[0.27*sc,0.3*sc],[-0.27*sc,0.3*sc],[0.58*sc,0.25*sc]].map(([f,r])=>[x+sh*f,z+ch*f,r]);
  if(!inB(x,z,0.35)||inPond(x,z,0.45))return false; for(const o of W.cats){ if(o===c||o.away>0||o.carried||!o.g.visible||Math.hypot(o.g.position.x-x,o.g.position.z-z)>2.4)continue; for(const q of catCircles(o))for(const b of B)if(Math.hypot(q[0]-b[0],q[1]-b[1])<q[2]+b[2]+0.06)return false; }
  for(const q of navObst())for(const b of B)if(Math.hypot(q[0]-b[0],q[1]-b[1])<q[2]+b[2])return false; for(const m of people())for(const b of B)if(Math.hypot(m.g.position.x-b[0],m.g.position.z-b[1])<0.24+b[2])return false; return true; }
function clearSpot(c,x,z,h=c.heading){ if(clearAt(c,x,z,h))return {x,z}; for(let r=0.2;r<4;r+=0.2)for(let i=0,n=Math.round(6+r*7);i<n;i++){ const a=i/n*6.283+r*3, X=x+Math.cos(a)*r, Z=z+Math.sin(a)*r; if(clearAt(c,X,Z,h))return {x:X,z:Z}; } return {x,z}; }""")
rep("const cs=active().filter(solid), fixed=c=>['litter','perch'].includes(c.state)||(c.state==='sleep'&&c.useItem), cp=cs.concat(active().filter(c=>!solid(c)&&c.away<=0&&!c.carried&&!c.outside&&!c.leaving&&fixed(c)));",
"const cs=active().filter(solid), fixed=c=>['litter','perch'].includes(c.state)||(c.state==='sleep'&&c.useItem), cp=cs.concat(active().filter(c=>!solid(c)&&!c.carried&&c.g.visible&&fixed(c))), PPL=people(), heavy=c=>c.gateWait||['greet','bye'].includes(c.state)?0.12:c.state==='path'?0.4:1;")
rep("let wa=a.pinP||fixed(a)?0:a.state==='boop'&&b.state!=='boop'?0.25:1, wb=b.pinP||fixed(b)?0:b.state==='boop'&&a.state!=='boop'?0.25:1;","let wa=a.pinP||fixed(a)?0:a.state==='boop'&&b.state!=='boop'?0.25:heavy(a), wb=b.pinP||fixed(b)?0:b.state==='boop'&&a.state!=='boop'?0.25:heavy(b);")
rep("for(const [c,o] of [[a,b],[b,a]]){ if(fixed(c))continue;","for(const [c,o] of [[a,b],[b,a]]){ if(fixed(c)||passing(c))continue;")
# pinned cats: they still ease out of furniture, and people step back from them
rep("for(const c of cs){ if(c.pinP){ c.g.position.x=c.pinP.x; c.g.position.z=c.pinP.z; continue; }",
"""for(const c of cs){ if(c.pinP){ c.g.position.x=c.pinP.x; c.g.position.z=c.pinP.z; }
      const hp0=c.g.position; if(!(c.hopT>0&&hp0.y>0.5))for(const m of PPL){ if(m.rubBy===c)continue; const q=m.g.position, own=helpers.includes(m), kc=c.pinP||fixed(c)?0:own?0.35:0.9; for(const cc of catCircles(c)){ const dx=cc[0]-q.x, dz=cc[1]-q.z, d=Math.hypot(dx,dz)||0.001, k=cc[2]+0.2-d; if(k>0){ hp0.x+=dx/d*k*kc; hp0.z+=dz/d*k*kc; q.x-=dx/d*k*(1-kc); q.z-=dz/d*k*(1-kc); if(own&&iter===0){ if(m.state==='walk'&&!(m.task&&m.task.cat===c)){ c.bumpT=(c.bumpT||0)+(c.lastDt||0.016); if(c.bumpT>0.6)catDodge(c,m); } } } } }
      if(passing(c)&&!inB(hp0.x,hp0.z,0.1))continue;""")
i=s.index("      for(const hp of helpers){ if(c.vault)break; if(hp.rubBy===c)continue;"); j=s.index("    }\n  }\n  for(const c of cs)fence(c);",i); s=s[:i]+"      if(c.pinP){ c.pinP.x=c.g.position.x; c.pinP.z=c.g.position.z; }\n"+s[j:]
rep("  for(const c of cs)fence(c);\n","  for(const c of cs)if(!passing(c))fence(c);\n")
rep("const obs=it.kind==='shelter'?it.posts.map(([x,z])=>[it.pos.x+x,it.pos.z+z,0.1]):","const obs=it.posts?it.posts.map(([x,z])=>[it.pos.x+x,it.pos.z+z,it.kind==='spa'?0.07:0.1]):")
rep("if(c.afterData===it||c.useItem===it||((air(c)||c.vault)","if(c.afterData===it&&it.kind!=='shelter'||c.useItem===it||((air(c)||c.vault)")
rep("collide(); gateTick(dt);","laneTick(dt); collide(); gateTick(dt);")
# steering: around people, arch and roof posts; never a leap over another cat; walkers through the gate mind the other cats too
rep("  for(const it of items){ if(it.kind==='shelter'||c.useItem===it||","  for(const it of items){ if(it.posts){ if(dist2(it.pos,p)<4&&!(it.kind==='spa'&&(c.after==='spa1'||c.after==='spa2')))for(const [x,z] of it.posts)L.push([it.pos.x+x,it.pos.z+z,0.09,'big',0,it.kind]); continue; } if(c.useItem===it||")
rep("'cat',0.5*o.g.scale.x]);\n  return L; }","'big',0]);\n  for(const m of people())if(!(c.after==='rub'&&c.afterData===m)&&dist2(m.g.position,p)<4)L.push([m.g.position.x,m.g.position.z,0.26,'big',0]);\n  return L; }")
rep("if(c.outside||c.carried||c.state==='path'||d<0.6)return want;","const pth=c.state==='path'||c.outside; if(c.carried||d<0.6&&!pth||pth&&c.hopT>0)return want;")
rep("  for(const o of obstAround(c)){ const rx=o[0]-p.x, rz=o[1]-p.z, along=rx*ux+rz*uz; if(along<=0||along>Math.min(d-o[2]*0.6,sprint?3.2:2.2))continue;","  for(const o of pth?movers(c):obstAround(c)){ const rx=o[0]-p.x, rz=o[1]-p.z, along=rx*ux+rz*uz; if(along<=0||along>(pth?Math.min(d+0.5,1.7):Math.min(d-o[2]*0.6,sprint?3.2:2.2)))continue;")
rep("function steerAround(c,","function movers(c){ /* the cats and people a cat on a set route has to walk around */ const p=c.g.position, L=[]; for(const o of W.cats)if(o!==c&&o.away<=0&&!o.carried&&o.g.visible&&o.state!=='perch'&&dist2(o.g.position,p)<2.2)L.push([o.g.position.x,o.g.position.z,0.36*o.g.scale.x+0.05,'big',0]); for(const m of people())if(dist2(m.g.position,p)<2.2)L.push([m.g.position.x,m.g.position.z,0.24,'big',0]); return L; }\nfunction steerAround(c,")
# jumping over things: only low ones, and only onto a free landing
rep("  const tall=!!best&&['tree','gym','shelter'].includes(best.it.kind), H=","  if(best&&['tree','gym','shelter','spa'].includes(best.it.kind)){ c.vaultCD=1; if(c.goal&&c.state==='path')c.path=planTo(c,c.goal.x,c.goal.z); return; } /* too tall to clear: goes round */\n  const tall=false, H=")
rep("  hop(c,H,dur); c.leap=true; c.vault=true; c.vaultCD=1.6;","  if(!clearAt(c,p.x+ux*dist,p.z+uz*dist,Math.atan2(ux,uz))){ c.vaultCD=1; return; } /* somebody or something is where it would land */\n  hop(c,H,dur); c.leap=true; c.vault=true; c.vaultCD=1.6;")
rep("['tree','gym','shelter','bed','litter','spa','nip'].includes(b.it.kind)","['bed','litter','nip'].includes(b.it.kind)")
# setting a cat down
i=s.index("  for(const o of active()){ if(o!==c&&dist2(o.g.position,c.g.position)<1.9){ { const p=c.g.position, op=o.g.position, want=1.56"); j=s.index("      addBond(c,o,6); showIcon(c,'sniff',2);",i)
s=s[:i]+"""  let near=null; for(const o of active())if(o!==c&&!passing(o)&&!o.carried&&dist2(o.g.position,c.g.position)<1.9&&(!near||dist2(o.g.position,c.g.position)<dist2(near.g.position,c.g.position)))near=o;
  { const p=c.g.position; let x=p.x, z=p.z, h=c.heading; if(near){ const op=near.g.position, d=dist2(p,op), want=1.62*(c.g.scale.x+near.g.scale.x)/2, ux=d>0.05?(p.x-op.x)/d:-Math.sin(near.heading), uz=d>0.05?(p.z-op.z)/d:-Math.cos(near.heading); h=Math.atan2(-ux,-uz); if(d<want){ x=op.x+ux*want; z=op.z+uz*want; } }
    const q=clearSpot(c,x,z,h), d=Math.hypot(q.x-p.x,q.z-p.z); if(d>0.04){ c.landFrom=p.clone(); c.landTo=new V3(q.x,0,q.z); c.landK=0; c.landD=clamp(d*0.28,0.3,0.55); hop(c,0.75,c.landD+0.08); } } /* a little hop to the nearest free spot, never onto another cat */
  for(const o of near?[near]:[]){ {
"""+s[j:]
rep("c.landK=Math.min(1,c.landK+dt/0.9);","c.landK=Math.min(1,c.landK+dt/(c.landD||0.9));")
rep("if(c.landK>=1)c.landTo=null; }","if(c.landK>=1){ c.landTo=null; c.landD=0; } }")
# room at the gate: a free spot to walk to, waiting strays side by side, the carer beside the opening
rep("let m=9; for(const o of others)m=Math.min(m,dist2(o.g.position,{x:px,z:pz})); if(m>1.2)return","let m=9; for(const o of others)m=Math.min(m,dist2(o.g.position,{x:px,z:pz})); if(m>1.2&&!navObst().every(q=>Math.hypot(q[0]-px,q[1]-pz)>q[2]+0.5))m=1; if(m>1.65)return")
rep("  walkPath(c,[new V3(gx+x0,0,-h-0.35),new V3(gx+x0*0.5,0,-h+0.6),new V3(ix,0,iz-h)],'home',1); }","  const sp=freeSpot(ix,iz-h,c); walkPath(c,[new V3(gx+x0,0,-h-0.35),new V3(gx+x0*0.5,0,-h+0.6),new V3(sp.x,0,sp.z)],'home',1); }")
rep("function strayWait(c,wx,wz,ix,iz){ wx+=strayGx;","function strayWait(c,wx,wz,ix,iz){ { let k=0; while(k<5&&W.cats.some(o=>o!==c&&o.gateWait&&(o.gateGx||0)===strayGx&&!(o.mother&&o.mother===c.id)&&!(c.mother&&(o.id===c.mother||o.mother===c.mother))&&o.path!==undefined&&Math.abs((o.waitX??0)-(wx+k*0.95))<0.8))k++; wx+=k*0.95; c.waitX=wx; } wx+=strayGx;")
rep("x:rand(-.5,.5),z:-h-3.1,s:{aff:rand(25,40)","x:i?0.55:-0.55,z:-h-3.4,s:{aff:rand(25,40)")
rep("i===2?new V3(Gx+0.45,0,-h-1.05):v","i===2?new V3(Gx+(Gx?1.15:-1.15),0,-h-1.15):v")
# helpers kneel at arm's length
rep("hp.target.set(cp.x+(p.x-cp.x)/d*0.75,0,cp.z+(p.z-cp.z)/d*0.75);","const R=0.42+0.6*c.g.scale.x; hp.target.set(cp.x+(p.x-cp.x)/d*R,0,cp.z+(p.z-cp.z)/d*R);")
rep("if(d<0.7){ const k=Math.min(1,dt*3)*(0.72-d);","const R=0.4+0.6*c.g.scale.x; if(d<R){ const k=Math.min(1,dt*4)*(R+0.02-d);")
rep("window.__wm={","window.__wm={collide,clearAt,clearSpot,laneTick,")
io.open(P,'w',encoding='utf-8',newline='').write(s)
print('ok')
