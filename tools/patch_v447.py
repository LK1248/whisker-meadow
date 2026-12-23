# v447: garden beds, bushes, trees, rocks, mushrooms and benches keep clear of the player's things and of each other
import io, re
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)


a = s.index("function bigDecor(grp){")
b = s.index("function mergeGeo(list)", a)
f = s[a:b]


def fr(old, new):
    global f
    assert f.count(old) == 1, (f.count(old), old[:90])
    f = f.replace(old, new)


fr("if(k<=0)return; const B=bnd();", """if(k<=0)return; const B=bnd();
  const took=(W.savedItems||items).filter(i=>i.kind!=='ball'||(i.tier||W.tier.ball||1)>1).map(i=>[i.pos.x,i.pos.z,decorGap(i.kind)]);
  const free=(x,z,hw,hd=hw)=>[...took,...W.decoObst].every(o=>Math.hypot(Math.max(Math.abs(o[0]-x)-hw,0),Math.max(Math.abs(o[1]-z)-hd,0))>=o[2]+0.12); /* the box clear of every item and decoration */
  const find=(edge,m,hw,hd=hw)=>{ for(let t=0;t<14;t++){ const q=rIn(edge); if(okSpot(q.x,q.z,m)&&free(q.x,q.z,hw,hd))return q; } return null; };""")
fr("const a=rand(0,6.28), r=Math.sqrt(Math.random())*1.3; fl.push([q.x+Math.cos(a)*r,q.z+Math.sin(a)*r,Math.random()<0.7?c1:c2]);",
   "const a=rand(0,6.28), r=Math.sqrt(Math.random())*1.3, x=q.x+Math.cos(a)*r, z=q.z+Math.sin(a)*r; if(took.every(o=>Math.hypot(o[0]-x,o[1]-z)>o[2]-0.1))fl.push([x,z,Math.random()<0.7?c1:c2]);")
fr("if(Math.random()<0.35||inPond(x,z,2))continue;", "if(Math.random()<0.35||inPond(x,z,2)||!free(x,z,0.45))continue;")
fr("if(Math.random()<0.4)grp.add(mesh(G.cyl,0xe9cf7a", "if(Math.random()<0.4&&free(x+1.1,z+0.4,0.3))grp.add(mesh(G.cyl,0xe9cf7a")
fr("const q=rIn(1.5); if(!okSpot(q.x,q.z,1))continue; for(let j=0;j<3;j++)", "const q=find(1.5,1,0.85); if(!q)continue; for(let j=0;j<3;j++)")
fr("const q=rIn(1); if(!okSpot(q.x,q.z,0.5))continue; grp.add(mesh(G.sphLo,0xb9b2a6", "const q=find(1,0.5,0.35); if(!q)continue; grp.add(mesh(G.sphLo,0xb9b2a6")
fr("const q=rIn(1.5); if(!okSpot(q.x,q.z,1))continue; for(let j=0;j<6;j++)", "const q=find(1.5,1,0.55); if(!q)continue; for(let j=0;j<6;j++)")
fr("const q=rIn(3); if(!okSpot(q.x,q.z,2.5))continue; const w=rand(1.6,2.6), d=rand(0.8,1.2);", "const w=rand(1.6,2.6), d=rand(0.8,1.2), q=find(3,2.5,w/2,d/2); if(!q)continue;")
fr("const a=rand(0,6.28), bx=px+Math.cos(a)*(r+1.1), bz=pz+Math.sin(a)*(r+1.1); if(!inB(bx,bz,0.8))continue;",
   "let bx, bz, ok=false; for(let t=0;t<14&&!ok;t++){ const a=rand(0,6.28); bx=px+Math.cos(a)*(r+1.1); bz=pz+Math.sin(a)*(r+1.1); ok=inB(bx,bz,0.8)&&free(bx,bz,0.5); } if(!ok)continue;")
f = "function decorGap(k){ return ({shelter:1.65,gym:1.75,tree:1,nip:0.9,spa:1,litter:0.7,bed:0.65,ball:0.6})[k]||0.5; } /* half the room an item takes up */\n" + f
s = s[:a] + f + s[b:]
# loading: the saved things are known before the decorations are scattered
rep("  buildEnclosure(); buildDecor(); cam.want=cam.dist=LV().zoom;", "  W.savedItems=(d.items||[]).map(i=>({kind:i.kind,pos:{x:i.x,z:i.z}})); buildEnclosure(); buildDecor(); W.savedItems=null; cam.want=cam.dist=LV().zoom;")
# new and moved items keep the same distance from the decorations
rep("Math.hypot(x-ox,z-oz)<orr+0.9))continue;\n  let v=1e9;", "Math.hypot(x-ox,z-oz)<orr+(roof?1.65:minD>=2.4?1.6:0.95)))continue;\n  let v=1e9;")
rep("Math.hypot(x-ox,z-oz)<orr+r*0.8))return false;", "Math.hypot(x-ox,z-oz)<orr+(it.kind==='shelter'||it.kind==='gym'?1.5:it.kind==='tree'?0.85:r*0.8)))return false;")
rep("window.__wm={", "window.__wm={buildDecor,bigDecor,decorGap,placeSpot,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
