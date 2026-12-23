# v428: climbing never passes through a trunk: side perches moved clear of the trunks (tree 2-3, gym), cats pick a perch they
#       can reach by a clear leap, go up first and then over, and lie lengthwise beside the trunk; no thought bubbles in photos
import io, re
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)


# --- photos: every sprite (thought bubbles, glows) off right at the shutter
rep("pRen.render(pScene,pCam)", "pShoot()", 4)
rep("function postcard(cats){", "function pShoot(){ pScene.traverse(o=>{ if(o.isSprite)o.visible=false; }); pRen.render(pScene,pCam); } /* no thought bubbles in a photo */\nfunction postcard(cats){")

# --- shapes
rep("[[0.36,0.75,0,0.34],[0,1.6,0,0.42]]:[[-0.4,0.62,0,0.34],[0.4,1.12,0,0.34],[0,1.85,0,0.42]]", "[[0.5,0.75,0,0.34],[0,1.6,0,0.42]]:[[-0.52,0.62,0,0.34],[0.52,1.12,0,0.34],[0,1.85,0,0.42]]")
rep("{p:[0.36,0.38,0],s:[0.08,0.75,0.08]}", "{p:[0.5,0.38,0],s:[0.08,0.75,0.08]}")
rep("{p:[-0.4,0.31,0],s:[0.08,0.62,0.08]}", "{p:[-0.52,0.31,0],s:[0.08,0.62,0.08]}")
rep("{p:[0.4,0.56,0],s:[0.08,1.12,0.08]}", "{p:[0.52,0.56,0],s:[0.08,1.12,0.08]}")
rep("const lv=[[-0.7,0.65,0],[-0.7,1.35,0],[0,1.38,0],[0.7,1.16,0],[0.7,1.95,0]];", "const lv=[[-1.13,0.65,0],[-0.7,1.35,0],[0,1.38,0],[1.13,1.1,0],[0.7,1.95,0]]; /* the low ones stick out beside the trunks */")
rep("[0,0.03,0],s:[2.1,0.06,0.9]}", "[0,0.03,0],s:[2.3,0.06,0.9]}")
rep("{p:[0,1.36,0],s:[1.05,0.05,0.34]}", "{p:[0,1.36,0],s:[1.05,0.05,0.56]}")
rep("s:[0.03,0.012,0.34],cast:false}", "s:[0.03,0.012,0.56],cast:false}")
rep("for(const z of [-0.17,0.17]){ const pts=[];", "for(const z of [-0.28,0.28]){ const pts=[];")

# --- leaps
a = s.index("function climbVia(it,k,from){")
b = s.index("function perchFree(it){")
s = s[:a] + r"""function trunks(it){ const r=it.mesh?it.mesh.rotation.y:0, C=Math.cos(r), N=Math.sin(r), top=it.spots[it.spots.length-1][1]; return (it.kind==='gym'?[[-0.7*GYM_K,1.35*GYM_K],[0.7*GYM_K,1.95*GYM_K]]:[[0,top]]).map(([x,h])=>[it.pos.x+x*C,it.pos.z-x*N,h]); }
function leapClear(it,a,b){ /* no trunk taller than the landing in the way */ const dx=b.x-a.x, dz=b.z-a.z, L=dx*dx+dz*dz||1; return trunks(it).every(([x,z,h])=>{ if(h<=Math.max(a.y,b.y)+0.1)return true; const t=clamp(((x-a.x)*dx+(z-a.z)*dz)/L,0,1); return Math.hypot(a.x+dx*t-x,a.z+dz*t-z)>0.42; }); }
function climbVia(it,k,g){ /* very high: by way of another free perch */ const T=spotW(it,k); if(T.y<2.2)return []; const m=it.spots.map((q,i)=>i).filter(i=>i!==k&&!it.occ[i]).map(i=>spotW(it,i)).filter(q=>q.y<T.y-0.4&&Math.hypot(q.x-T.x,q.z-T.z)>0.7&&leapClear(it,g,q)&&leapClear(it,q,T)).sort((u,v)=>v.y-u.y)[0]; return m?[m]:[]; }
function perchPick(it,p){ const L=it.spots.map((q,i)=>i).filter(i=>!it.occ[i]&&leapClear(it,{x:p.x,y:0,z:p.z},spotW(it,i))); return L.length?pick(L):-1; }
function climbStart(c,it,k,down){ const p=c.g.position, T=spotW(it,k); let pts;
  if(!down){ const g=new V3(p.x,0,p.z); pts=[g,...climbVia(it,k,g),T]; }
  else { const R=(it.kind==='gym'?0.5*GYM_K:itemR(it))+0.55; let g=null;
    for(let i=0;i<12&&!g;i++){ const b=c.heading+(i%2?1:-1)*Math.ceil(i/2)*0.55, q=new V3(T.x+Math.sin(b)*R,0,T.z+Math.cos(b)*R); if(inB(q.x,q.z,0.4)&&leapClear(it,T,q)&&trunks(it).every(([x,z])=>Math.hypot(q.x-x,q.z-z)>0.7)&&!W.cats.some(o=>o!==c&&o.away<=0&&dist2(o.g.position,q)<0.6))g=q; }
    if(!g)g=new V3(clampX(T.x+Math.sin(c.heading)*R,0.4),0,clampZ(T.z+Math.cos(c.heading)*R,0.4)); pts=[T.clone(),g]; }
  c.climb={pts,i:0,t:-0.34,y:pts[0].y,down:!!down}; }
function climbTick(c,dt){ const L=c.climb, a=L.pts[L.i], b=L.pts[L.i+1], p=c.g.position, dx=b.x-a.x, dz=b.z-a.z, up=b.y-a.y, dur=0.42+0.1*Math.abs(up); L.t+=dt; L.up=up;
  if(Math.hypot(dx,dz)>0.05)c.heading=angLerp(c.heading,Math.atan2(dx,dz),Math.min(1,dt*9));
  if(L.t<=0){ p.x=a.x; p.z=a.z; L.y=a.y; L.q=-1; return false; } /* gathering itself */
  const q=Math.min(1,L.t/dur), h=0.16+(up>0?0.14:0.1); L.q=q; const e=up>0?1-(1-q)*(1-q):q*q, m=up>0?Math.pow(q,1.7):1-Math.pow(1-q,1.7); /* going up: up first, then over the edge; going down the other way round */
  p.x=a.x+dx*m; p.z=a.z+dz*m; L.y=a.y+up*e+Math.sin(Math.PI*q)*h;
  if(q>=1){ L.i++; L.y=b.y; L.t=-0.16; if(L.i>=L.pts.length-1)return true; } return false; }
function perchTurn(c,dt){ /* settle lengthwise beside the trunk; along the bridge */ const it=c.useItem, k=it&&it.occ?it.occ.indexOf(c):-1; if(k<0)return; const r=(it.mesh?it.mesh.rotation.y:0)+(it.kind==='gym'&&k===2?Math.PI/2:0), d=Math.cos(c.heading-r)>=0?r:r+Math.PI; c.heading=angLerp(c.heading,d,Math.min(1,dt*4)); }
""" + s[b:]
rep("if(a==='perch'&&perchFree(it)>=0){ const k=perchFree(it), sp=", "if(a==='perch'&&perchFree(it)>=0&&perchPick(it,c.g.position)>=0){ const k=perchPick(it,c.g.position), sp=")
rep("const [x,z]=approach(c,t,0.5); goTo(c,x,z,'perch',t);", "const [x,z]=approach(c,t,t.kind==='gym'?1.75:itemR(t)+0.6); goTo(c,x,z,'perch',t);")
rep("} } else if(c.stT<=0){ const it=c.useItem, k=it&&it.occ", "} } else if(c.stT>0)perchTurn(c,dt); else { const it=c.useItem, k=it&&it.occ")
rep("setCatState:setState,climbStart,scrPole,", "setCatState:setState,climbStart,scrPole,perchPick,leapClear,spotW,trunks,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
