# v426: cats leap onto the cat tree / gym (crouch, arc, perch by perch) and hop down again, instead of sliding up;
#       a cat scratching the post stays under the platform (lower stretch, and from the open side on bigger trees)
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("function perchFree(it){", """/* ---- climbing: a list of points, one leap between each two ---- */
function spotW(it,k){ const q=it.spots[k], r=it.mesh?it.mesh.rotation.y:0, C=Math.cos(r), N=Math.sin(r); return new V3(it.pos.x+q[0]*C+q[2]*N,q[1],it.pos.z-q[0]*N+q[2]*C); }
function climbVia(it,k,from){ /* free perches on the way, when the target is high */ const T=spotW(it,k), out=[]; let y=from; const mids=it.spots.map((q,i)=>i).filter(i=>i!==k&&!it.occ[i]&&it.spots[i][1]<T.y-0.3).map(i=>spotW(it,i)).sort((a,b)=>a.y-b.y);
  for(const m of mids)if(T.y-y>1.15&&m.y-y>0.35){ out.push(m); y=m.y; } return out; }
function climbStart(c,it,k,down){ const p=c.g.position, T=spotW(it,k); let pts;
  if(!down)pts=[new V3(p.x,Math.max(0,p.y),p.z),...climbVia(it,k,0),T];
  else { const via=climbVia(it,k,0).reverse(), last=via.length?via[via.length-1]:T; let a=Math.atan2(last.x-it.pos.x,last.z-it.pos.z); if(Math.hypot(last.x-it.pos.x,last.z-it.pos.z)<0.1)a=c.heading; const R=itemR(it)+0.45;
    let g=null; for(let i=0;i<8&&!g;i++){ const b=a+(i%2?1:-1)*Math.ceil(i/2)*0.8, x=last.x+Math.sin(b)*R, z=last.z+Math.cos(b)*R; if(inB(x,z,0.4)&&!W.cats.some(o=>o!==c&&o.away<=0&&dist2(o.g.position,{x,z})<0.6))g=new V3(x,0,z); } if(!g)g=new V3(clampX(last.x+Math.sin(a)*R,0.4),0,clampZ(last.z+Math.cos(a)*R,0.4)); pts=[T.clone(),...via,g]; }
  c.climb={pts,i:0,t:-0.34,y:pts[0].y,down:!!down}; }
function climbTick(c,dt){ const L=c.climb, a=L.pts[L.i], b=L.pts[L.i+1], p=c.g.position, dx=b.x-a.x, dz=b.z-a.z, up=b.y-a.y, dur=0.4+0.1*Math.abs(up); L.t+=dt; L.up=up;
  if(Math.hypot(dx,dz)>0.05)c.heading=angLerp(c.heading,Math.atan2(dx,dz),Math.min(1,dt*9));
  if(L.t<=0){ p.x=a.x; p.z=a.z; L.y=a.y; L.q=-1; return false; } /* gathering itself */
  const q=Math.min(1,L.t/dur), h=0.16+(up>0?0.14:0.1); L.q=q; const e=up>0?1-(1-q)*(1-q):q*q; /* fast off the ground, hanging near the top; the other way round going down */
  p.x=a.x+dx*q; p.z=a.z+dz*q; L.y=a.y+up*e+Math.sin(Math.PI*q)*h;
  if(q>=1){ L.i++; L.y=b.y; L.t=-0.16; if(L.i>=L.pts.length-1)return true; } return false; }
function perchFree(it){""")
rep("setState(c,'perch',rand(10,18)); c.g.position.set(it.pos.x+sp[0],0,it.pos.z+sp[2]); c.perchY=sp[1]; c.useItem=it; it.occ[k]=c; return; }",
    "setState(c,'perch',rand(12,20)); c.speed=0; c.perchY=sp[1]; climbStart(c,it,k); c.useItem=it; it.occ[k]=c; return; }")
rep("dt*(c.useItem&&c.useItem.kind==='gym'?1.2:0.5)); if(c.stT<=0)setState(c,'idle',1); break;",
    "dt*(c.useItem&&c.useItem.kind==='gym'?1.2:0.5)); c.speed=0; if(c.climb){ if(climbTick(c,dt)){ const dn=c.climb.down; c.climb=null; if(dn){ c.landed=true; setState(c,'idle',1.5); } } } else if(c.stT<=0){ const it=c.useItem, k=it&&it.occ?it.occ.indexOf(c):-1; if(k>=0)climbStart(c,it,k,true); else setState(c,'idle',1); } break;")
rep("if(c.state==='litter'||c.state==='perch'||(c.state==='sleep'&&it.kind==='bed')){", "if(c.state==='litter'||(c.state==='perch'&&!c.landed&&!(c.climb&&!c.climb.i&&!c.climb.down))||(c.state==='sleep'&&it.kind==='bed')){")
rep("  c.useItem=null; c.state=st; c.stT=dur;", "  c.landed=false; c.climb=null; c.useItem=null; c.state=st; c.stT=dur;")
rep("  if(c.leap&&c.hopT>0&&!c.carried){ const q=", """  if(st==='perch'&&c.climb){ const L=c.climb, q=L.q??-1; tailUp=0.25; swish=0.05; hx=L.up>0?-0.35:0.25; earOut=0.2;
    if(q<0){ coreY=0.33; legA=[-0.35,-0.35,0.75,0.75]; rx=L.up>0?-0.16:0.2; } /* crouch, eyes on the target */
    else { gal=true; stretch=0.14; coreY=0.44; const s1=Math.sin(Math.PI*Math.min(1,q*1.15)); rx=L.up>0?-0.75*(1-q):0.55*(1-q*0.8); legA=[-1.3*s1,-1.2*s1,1.15*s1,1.05*s1]; } }
  if(c.leap&&c.hopT>0&&!c.carried){ const q=""")
rep("  c.g.position.y=c.vault&&c.hopT>0?baseY+c.jump:", "  c.g.position.y=st==='perch'&&c.climb?c.climb.y:c.vault&&c.hopT>0?baseY+c.jump:")

# scratching
rep("const q=scrPole(n,p), off=0.3+0.26*c.g.scale.x, dx=p.x-q.x, dz=p.z-q.z, d=Math.hypot(dx,dz)||1; c.scrQ=q; goTo(",
    "const q=scrPole(n,p), off=0.3+0.26*c.g.scale.x; let dx=p.x-q.x, dz=p.z-q.z; if(n.kind==='tree'&&n.tier>=2){ const r=n.mesh?n.mesh.rotation.y:0; dx=-Math.sin(r); dz=-Math.cos(r); } /* bigger trees: from the open back side */ const d=Math.hypot(dx,dz)||1; c.scrQ=q; goTo(")
rep("function scrPole(it,p){", "function scrRoom(it){ return it.kind==='gym'?0.85*GYM_K:[1.1,1.1,1.4,1.68][it.tier||1]; } /* the platform above the scratching pad */\nfunction scrPole(it,p){")
rep("rx=-0.85; const F=-1.75, a2=on?0.16:0.03;", "const room=c.useItem&&c.useItem.pos?scrRoom(c.useItem)/c.g.scale.x:9, low=clamp((1.55-room)/0.45,0,1); /* a low platform: a lower, longer stretch under it */ rx=lerp(-0.85,-0.3,low); const F=lerp(-1.75,-1.6,low), a2=on?0.16:0.03;")
rep("0.85,0.85]; hx=0.1; coreY=0.6; eye=on?0.5:0.8;", "lerp(0.85,0.3,low),lerp(0.85,0.3,low)]; hx=lerp(0.1,0.15,low); coreY=lerp(0.6,0.46,low); eye=on?0.5:0.8;")
rep("window.__wm={RealMeow,", "window.__wm={RealMeow,setCatState:setState,climbStart,scrPole,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
