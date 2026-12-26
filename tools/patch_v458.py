"""v458: two cats share the upgraded cat tree and three the full one; achievements for both."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[1] / 'whisker-meadow.html'
s = p.read_bytes().decode('utf-8')
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
# a cat sitting a platform higher or lower is out of the way: only a body's height counts
rep("lo.z+(hi.z-lo.z)*m-S.z)<0.85&&Math.abs(y-S.y)<0.95)return false; } } return true; }",
    "lo.z+(hi.z-lo.z)*m-S.z)<PERCH_NEAR&&Math.abs(y-S.y)<(y<S.y?0.72:0.66))return false; } } return true; } /* the platforms are at least 0.73 apart: a cat one level up or down is not in the way */\nconst PERCH_NEAR=0.85;")
# the top first, but if it can't be reached past the others, another free perch
rep("const goals=it.kind==='tree'&&!it.occ[top]?[top]:it.spots.map((q,i)=>i).filter(i=>!it.occ[i]);",
    "const free=it.spots.map((q,i)=>i).filter(i=>!it.occ[i]), goals=it.kind==='tree'&&free.includes(top)?[top,...free.filter(i=>i!==top)]:free;")
rep("for(const k of goals){ const T=spotW(it,k); let F=[null];",
    "for(const k of goals){ if(best&&best.k===top&&it.kind==='tree')break; const T=spotW(it,k); let F=[null];")
rep('*0.6+Math.random()*0.4; if(v<bv){',
    '*0.6+Math.random()*0.4+it.occ.reduce((m,o,i)=>{ if(!o)return m; const S=spotW(it,i); return m+Math.max(0,1.3-Math.hypot(S.x-x,S.z-z))*3; },0); /* well away from anyone already up there */ if(v<bv){')
# company: the others stay a while longer when one more joins or is on its way
rep("setState(c,'perch',rand(12,20)); c.speed=0; c.perchY=sp[1]; climbStart(c,it,k); c.useItem=it; it.occ[k]=c; return; }",
    "setState(c,'perch',rand(12,20)); c.speed=0; c.perchY=sp[1]; climbStart(c,it,k); c.useItem=it; it.occ[k]=c; perchStay(it); return; }")
rep("function treeTap(it){",
    "function perchStay(it){ for(const o of it.occ)if(o&&o.state==='perch'&&!(o.climb&&o.climb.down)&&!(o.leaveT>0))o.stT=Math.max(o.stT,rand(18,26)); } /* nice to have company up here */\nfunction treeTap(it){")
rep("const [x,z]=perchStand(c,it); c.offer=false; goTo(c,x,z,'perch',it); c.run=true; showIcon(c,'paw',1.2);",
    "const [x,z]=perchStand(c,it); if(!c.perchGo)return null; c.offer=false; goTo(c,x,z,'perch',it); c.run=true; perchStay(it); showIcon(c,'paw',1.2);")
# achievements
rep("['splash','Cannonball!','A cat leapt into the pond',",
    "['tower2','2 Cats 1 Tower','Two cats on one cat tree',()=>W.stat.tower2||0,[1,1,1]],['tower3',\"Three's Company\",'Three cats on one cat tree',()=>W.stat.tower3||0,[1,1,1]],['splash','Cannonball!','A cat leapt into the pond',")
rep("function achWatch(){ const cs=W.cats.filter(c=>!c.leaving);",
    "function achWatch(){ const cs=W.cats.filter(c=>!c.leaving);\n  if(!W.stat.tower3)for(const it of items)if(it.kind==='tree'&&it.occ){ const up=it.occ.filter(c=>c&&c.state==='perch'&&!c.climb), n=up.length; if(n>=2&&!W.stat['tower'+n]){ W.stat['tower'+n]=1; W.stat.tower2=1; rec('ach',n+' cats on one tree'); for(const c of up)spawnFx('h',c.g.position.clone().setY(c.g.position.y+0.7),3,0.3,0.3); } }")
p.write_bytes(s.encode('utf-8'))
