# v448: a cat walks up right beside the perch it is going for, then leaps; no more long flights
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)


a = s.index("function perchStand(c,it){")
b = s.index("function perchHead(it,k,h,sc=1){", a)
s = s[:a] + """const LEAP_MAX=1.6; /* the longest leap up, sideways */
function perchStand(c,it){ /* picks a perch and the place right beside it to leap from, clear of every part */ const p=c.g.position, sc=c.g.scale.x, top=it.spots.length-1; let best=null, bv=1e9;
  const goals=it.kind==='tree'&&!it.occ[top]?[top]:it.spots.map((q,i)=>i).filter(i=>!it.occ[i]);
  const open=(x,z)=>inB(x,z,0.45)&&!inPond(x,z,0.5)&&items.every(o=>o===it||(o.kind==='ball'&&(o.tier||1)===1)||Math.hypot(o.pos.x-x,o.pos.z-z)>decorGap(o.kind)*0.8+0.2)&&(W.decoObst||[]).every(o=>Math.hypot(o[0]-x,o[1]-z)>o[2]+0.3);
  for(const k of goals){ const T=spotW(it,k); let F=[null]; if(T.y>=2.2){ const v=it.spots.map((q,i)=>i).filter(i=>i!==k&&!it.occ[i]).map(i=>spotW(it,i)).filter(q=>{ const h=Math.hypot(q.x-T.x,q.z-T.z); return q.y<T.y-0.4&&h>0.45&&h<LEAP_MAX&&leapClear(it,q,T); }); if(v.length)F=v; } /* very high: by way of a lower perch */
    for(const via of F){ const Q=via||T; for(let i=0;i<16;i++){ const a=i*Math.PI/8; for(let R=0.5;R<LEAP_MAX;R+=0.1){ const x=Q.x+Math.sin(a)*R, z=Q.z+Math.cos(a)*R; if(!partsClear(it,x,z,a+Math.PI,sc,0.04))continue; if(!open(x,z)||!leapClear(it,{x,y:0,z},Q))break;
        const h=via?Math.atan2(T.x-via.x,T.z-via.z):a+Math.PI, v=R*3+Math.hypot(x-p.x,z-p.z)*0.5+Math.abs(angDiff(h,perchHead(it,k,h)))*0.6+Math.random()*0.4; if(v<bv){ bv=v; best={it,k,via,x,z,R}; } break; } } } }
  c.perchGo=best; return best?[best.x,best.z]:approach(c,it,it.kind==='gym'?1.75:itemR(it)+0.6); }
function perchReady(c,it){ /* there, and the way up is still free? */ const G=c.perchGo; if(!G||G.it!==it||it.occ[G.k])return false; const Q=G.via||spotW(it,G.k), p=c.g.position; if(G.via&&it.spots.some((q,i)=>it.occ[i]&&Math.hypot(spotW(it,i).x-Q.x,spotW(it,i).z-Q.z)<0.1))return false;
  return Math.hypot(Q.x-p.x,Q.z-p.z)<G.R+0.25&&leapClear(it,{x:p.x,y:0,z:p.z},Q); }
""" + s[b:]
rep("  if(a==='perch'&&perchFree(it)>=0&&perchPick(it,c.g.position)>=0){ const k=perchPick(it,c.g.position), sp=it.spots[k];",
    """  if(a==='perch'&&it&&it.spots&&perchFree(it)>=0&&items.includes(it)&&!perchReady(c,it)&&(c.perchTry=(c.perchTry||0)+1)<4){ const [x,z]=perchStand(c,it); if(c.perchGo){ goTo(c,x,z,'perch',it); return; } } /* not close enough: walks right up to it */
  if(a==='perch'){ c.perchTry=0; if(!it||!it.spots||!perchReady(c,it)){ setState(c,'idle',rand(1,2)); return; } }
  if(a==='perch'){ const k=c.perchGo.k, sp=it.spots[k];""")
rep("pts=[g,...climbVia(it,k,g),T]; }", "const G=c.perchGo; pts=G&&G.it===it&&G.k===k?[g,...(G.via?[G.via]:[]),T]:[g,...climbVia(it,k,g),T]; c.perchGo=null; }")
rep("window.__wm={", "window.__wm={perchStand,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
