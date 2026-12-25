import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
i=s.index("function spinePush("); j=s.index("function above(x,y){",i)
s=s[:i]+"""function spinePush(c,ox,oz,r,max=9){ const C=catCircles(c), p=c.g.position; let bk=0, bx=0, bz=0; for(const [a,b] of [[C[1],C[0]],[C[0],C[2]]]){ const ex=b[0]-a[0], ez=b[1]-a[1], L2=ex*ex+ez*ez||1e-6, t=clamp(((ox-a[0])*ex+(oz-a[1])*ez)/L2,0,1); let dx=a[0]+ex*t-ox, dz=a[1]+ez*t-oz, d=Math.hypot(dx,dz); const k=a[2]+(b[2]-a[2])*t+r-d; if(k<=bk+1e-4)continue;
    if(d<0.02){ const L=Math.sqrt(L2); dx=ez/L; dz=-ex/L; d=1; } bk=k; bx=dx/d; bz=dz/d; } /* the deepest contact first */
  if(!bk)return false; const k=Math.min(bk,max); p.x+=bx*k; p.z+=bz*k; return true; }
/* under a perch or a roof edge there's no room to jump high */
function lowCeil(p){ for(const it of items){ if(it.kind!=='tree'&&it.kind!=='gym'&&it.kind!=='shelter')continue; const dx=Math.abs(p.x-it.pos.x), dz=Math.abs(p.z-it.pos.z); if(it.kind==='gym'?dx<2.5&&dz<1.3:it.kind==='tree'?Math.hypot(dx,dz)<(it.tier>1?1.5:1.25):dx<2.1&&dz<2.1)return true; } return false; }
"""+s[j:]
rep("function hop(c,h,dur=0.5){","function hop(c,h,dur=0.5){ if(h>0.12&&h<1&&c.state!=='perch'&&!c.climb&&c.after!=='perch'&&lowCeil(c.g.position))h=0.12;")
rep("d=Math.hypot(dx,dz)||0.001,m=(ca[2]+cb[2])*(kiss?0.8:1);\n        if(d<m){","d0=Math.hypot(dx,dz),d=d0||0.001,m=(ca[2]+cb[2])*(kiss?0.8:1);\n        if(d0<0.02){ if(iter<3){ const an=(a.id*2.4)%6.28; if(!a.pinP&&!fixed(a)){ a.g.position.x+=Math.cos(an)*0.12; a.g.position.z+=Math.sin(an)*0.12; } if(!b.pinP&&!fixed(b)){ b.g.position.x-=Math.cos(an)*0.12; b.g.position.z-=Math.sin(an)*0.12; } } continue; } /* exactly on top of each other */\n        if(d<m){")
rep("for(const o of active())if(o!==c&&!passing(o)&&!o.carried&&dist2(o.g.position,c.g.position)<1.9","for(const o of active())if(o!==c&&!passing(o)&&!o.carried&&o.state!=='perch'&&!o.useItem&&dist2(o.g.position,c.g.position)<1.9")
rep("c.landD=clamp(d*0.28,0.3,0.55); hop(c,0.75,c.landD+0.08);","c.landD=clamp(d*0.28,0.3,0.55); hop(c,near?0.55:0.15,c.landD+0.08);")
rep("if(f.catsGo&&k.state!=='path'){ const G=famGx(f), D=doorX(G); walkPath(k,[new V3(G+rand(-.2,.2)","if(f.catsGo&&k.state!=='path'){ const G=famGx(f), D=doorX(G); walkPath(k,[...(inB(k.g.position.x,k.g.position.z,0.1)?planTo(k,G,-h+0.6):[]),new V3(G+rand(-.2,.2)")
rep("walkPath(k,[new V3(gx,0,-h+0.3),new V3(gx,0,-h-0.9-o*0.4)","walkPath(k,[...(k.g.position.z>-h+0.9?planTo(k,gx,-h+0.75):[]),new V3(gx,0,-h+0.3),new V3(gx,0,-h-0.9-o*0.4)")
# a carried cat is held clear of trees and gyms
rep("  for(const c of cs){ if(pinned(c)){ if(!c.pinP)","  for(const c of W.cats)if(c.carried&&c.g.visible)for(const it of items)if(it.kind==='tree'||it.kind==='gym')for(const q of partsOf(it))spinePush(c,q[0],q[1],Math.max(q[2],q[3]?0.46:0),0.4);\n  for(const c of cs){ if(pinned(c)){ if(!c.pinP)")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
P='tools/sim/collide_bot.js'; s=io.open(P,encoding='utf-8').read()
rep("()=>kd+' | '+(sw","()=>kd+' '+Math.max(...catCircles(a).flatMap(p=>catCircles(b).map(q=>p[2]+q[2]-Math.hypot(p[0]-q[0],p[1]-q[1])))).toFixed(2)+' h'+a.heading.toFixed(1)+' '+b.heading.toFixed(1)+' | '+(sw")
io.open(P,'w',encoding='utf-8',newline='').write(s)
