# v443: a cat keeps facing the way it jumped; only beside a taller trunk does it turn, and no further than it must
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


a = s.index("function perchTurn(c,dt,v=4){"); b = s.index("\n", a)
s = s[:a] + """function perchHead(it,k,h,sc=1){ /* the heading nearest to h that keeps the body off any taller trunk (and along the bridge) */ const S=spotW(it,k), r=it.mesh?it.mesh.rotation.y:0, tr=trunks(it).filter(q=>q[2]>S.y+0.1);
  const ok=a=>{ if(it.kind==='gym'&&k===2&&Math.abs(Math.cos(a-r-Math.PI/2))<0.9)return false; const sx=Math.sin(a), sz=Math.cos(a); return tr.every(([x,z])=>{ const dx=x-S.x, dz=z-S.z, u=clamp(dx*sx+dz*sz,-0.5*sc,0.5*sc); return Math.hypot(dx-sx*u,dz-sz*u)>0.12+0.28*sc; }); };
  for(let i=0;i<=32;i++)for(const g of i?[1,-1]:[1])if(ok(h+g*i*0.1))return h+g*i*0.1; return h; }
function perchTurn(c,dt,v=4){ const it=c.useItem, k=it&&it.occ?it.occ.indexOf(c):-1; if(k<0)return; c.heading=angLerp(c.heading,perchHead(it,k,c.perchH??c.heading,c.g.scale.x),Math.min(1,dt*v)); }""" + s[b:]
rep("if(up>0&&L.i===L.pts.length-2&&L.t>dur*0.3)perchTurn(c,dt,16); /* swings round beside the trunk before landing */ else if(Math.hypot(dx,dz)>0.05)c.heading=",
    "if(up>0&&L.i===L.pts.length-2&&Math.hypot(dx,dz)>0.05)c.perchH=Math.atan2(dx,dz); /* stays facing the way it jumped */ if(up>0&&L.i===L.pts.length-2&&L.t>dur*0.3)perchTurn(c,dt,16); /* beside a trunk it swings round just enough before landing */ else if(Math.hypot(dx,dz)>0.05)c.heading=")
rep("  c.climb={pts,i:0,", "  if(!down)c.perchH=null; c.climb={pts,i:0,")
rep("return L.length?pick(L):-1; }", "if(!L.length)return -1; const g={x:p.x,y:0,z:p.z}, wt=L.map(i=>{ const T=spotW(it,i), f=climbVia(it,i,g)[0]||g, h=Math.atan2(T.x-f.x,T.z-f.z); return Math.exp(-2.5*Math.abs(angDiff(h,perchHead(it,i,h)))); }); /* rather one that needs no turning */ let r=Math.random()*wt.reduce((a,b)=>a+b,0); for(let i=0;i<L.length;i++){ r-=wt[i]; if(r<=0)return L[i]; } return L[L.length-1]; }")
rep("setCatState:setState,brushScrub,", "setCatState:setState,perchHead,brushScrub,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
