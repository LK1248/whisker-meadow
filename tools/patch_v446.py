# v446: cat trees, the gym and the catnip planter collide by their real parts; cats stand clear before leaping up and land clear
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("function perchHead(it,k,h,sc=1){", """/* what a standing cat can bump into: [x, z, radius, is it a trunk], in the item's own frame */
const G_K=GYM_K, PARTS={tree:[null,[[0,0,0.2,1]],[[0,0,0.2,1],[0.5,0,0.35],[-0.32,0.28,0.27]],[[0,0,0.2,1],[-0.52,0,0.35],[0.52,0,0.2],[-0.32,0.28,0.27],[-0.12,0.55,0.27],[0.12,0.55,0.27]]],
  gym:[[-0.7*G_K,0,0.24,1],[0.7*G_K,0,0.24,1],[-1.13*G_K,0,0.48],[-0.06*G_K,0.32*G_K,0.3],[0.16*G_K,0.32*G_K,0.3]], nip:[[-0.42,0,0.43],[0,0,0.46],[0.42,0,0.43]]};
function partsOf(it){ const L=it.kind==='tree'?PARTS.tree[it.tier||1]:PARTS[it.kind]; if(!L)return null; const r=it.mesh?it.mesh.rotation.y:0, C=Math.cos(r), N=Math.sin(r); return L.map(q=>[it.pos.x+q[0]*C+q[1]*N,it.pos.z-q[0]*N+q[1]*C,q[2],q[3]||0]); }
function partsClear(it,x,z,h,sc,m=0.05){ const sh=Math.sin(h)*sc, ch=Math.cos(h)*sc, B=[[0.27,0.3],[-0.27,0.3],[0.6,0.26]]; return partsOf(it).every(q=>B.every(([f,r])=>Math.hypot(x+sh*f-q[0],z+ch*f-q[1])>=q[2]+r*sc+m)); }
function perchStand(c,it){ /* where to stand before leaping up: near, clear of every part, and with a free perch in reach */ const p=c.g.position, a0=Math.atan2(p.x-it.pos.x,p.z-it.pos.z), sc=c.g.scale.x;
  for(let i=0;i<21;i++){ const a=a0+(i%2?1:-1)*Math.ceil(i/2)*0.3; for(let R=1;R<2.5;R+=0.1){ const x=it.pos.x+Math.sin(a)*R, z=it.pos.z+Math.cos(a)*R; if(partsClear(it,x,z,a+Math.PI,sc,0.08)){ if(inB(x,z,0.45)&&!inPond(x,z,0.5)&&perchPick(it,{x,y:0,z})>=0)return [x,z]; break; } } }
  return approach(c,it,it.kind==='gym'?1.75:itemR(it)+0.6); }
function perchHead(it,k,h,sc=1){""")
rep("approach(c,t,t.kind==='gym'?1.75:itemR(t)+0.6)", "perchStand(c,t)")
rep("const [x,z]=approach(c,it,it.kind==='gym'?1.75:itemR(it)+0.6); c.offer=false;", "const [x,z]=perchStand(c,it); c.offer=false;")
# landing
rep("    for(let i=0;i<12&&!g;i++){ const b=c.heading+(i%2?1:-1)*Math.ceil(i/2)*0.55, q=new V3(T.x+Math.sin(b)*R,0,T.z+Math.cos(b)*R); if(inB(q.x,q.z,0.4)&&",
    "    for(let j=0;j<4&&!g;j++)for(let i=0;i<12&&!g;i++){ const b=c.heading+(i%2?1:-1)*Math.ceil(i/2)*0.55, q=new V3(T.x+Math.sin(b)*(R+j*0.2),0,T.z+Math.cos(b)*(R+j*0.2)); if(inB(q.x,q.z,0.4)&&partsClear(it,q.x,q.z,b,c.g.scale.x,0.02)&&")
# collisions
rep("      for(const it of items){ if(c.afterData===it||c.useItem===it||((air(c)", """      for(const it of items){ if(PARTS[it.kind]){ /* its real shape; the push is gentle, so nothing pops */ if(c.vault||c.useItem===it||it.kind==='nip'&&(air(c)||c.afterData===it&&(c.state==='walk'||c.state==='nip'&&!nipWild(c))))continue;
          const toScr=c.afterData===it&&c.state==='walk'&&c.after==='scratch', back=c.offIt===it, st=(c.lastDt||0.016)*(back?0.25:0.9); let hit=false;
          for(const q of partsOf(it)){ if(toScr&&q[3])continue; for(const cc of catCircles(c)){ const dx=cc[0]-q[0], dz=cc[1]-q[1], d=Math.hypot(dx,dz)||0.001, m=cc[2]+q[2]-d; if(m>0){ hit=true; const k=Math.min(m,st); c.g.position.x+=dx/d*k; c.g.position.z+=dz/d*k; } } }
          if(back&&!hit)c.offIt=null; continue; }
        if(c.afterData===it||c.useItem===it||((air(c)""")
rep("  const it=c.useItem;\n  if(it){ if(it.occupant===c)", "  const it=c.useItem; if(it&&c.state==='scratch')c.offIt=it; /* steps back from the post */\n  if(it){ if(it.occupant===c)")
# steering
rep("if(c.afterData===it||c.useItem===it||it.kind==='shelter')continue; const r=itemR(it); if(!r||(it.kind==='ball'&&it.tier===1))continue;\n",
    """if(it.kind==='shelter'||c.useItem===it||c.afterData===it&&!(it.kind==='tree'||it.kind==='gym'))continue; let r=itemR(it); if(!r||(it.kind==='ball'&&it.tier===1))continue;
    if(it.kind==='tree'&&it.tier>=2)r=0.9; if(it.kind==='gym'){ const q=partsOf(it)[2]; L.push([q[0],q[1],q[2],'big',0,it.kind]); }
""")
# people
rep("function navObst(){ const L=[]; for(const it of items){ ", "function navObst(){ const L=[]; for(const it of items){ if(it.kind==='tree'||it.kind==='gym'){ for(const q of partsOf(it))L.push([q[0],q[1],q[2]]); } ")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
