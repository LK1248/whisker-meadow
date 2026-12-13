"""v366: a runaway's trip home goes round the outside of the fence and in through the gate (which opens and closes for it), instead of hopping back over"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("""  if(R&&R.pts){ const reached=R.pts.length-(c.pathEnd==='hide'&&c.path?c.path.length:0); back=R.pts.slice(0,Math.max(0,reached)).reverse().map(v=>v.clone()); }
  if(!back.length)back=[new V3(0,0,-h+0.6)]; back.push(new V3(rand(-1,1),0,-h+2)); walkPath(c,back,'home',1.0); }""",
"""  if(R)R.jBack=true; const p=c.g.position; back=inB(p.x,p.z,0)?[new V3(rand(-1,1),0,-h+2)]:gateRoute(p); walkPath(c,back,'home',1.0); }
/* from outside the fence: round the corners to the gate, then in */
function gateRoute(p){ const B=bnd(), h=LV().half, sd=spotSide(p.x,p.z), cx=p.x>=0?B.x1+1.4:B.x0-1.4, pts=[];
  if(sd==='s'){ pts.push(new V3(cx,0,B.z1+1.4),new V3(cx,0,B.z0-1.4)); } else if(sd==='e'||sd==='w')pts.push(new V3(sd==='e'?B.x1+1.4:B.x0-1.4,0,B.z0-1.4));
  pts.push(new V3(0,0,-h-1.0),new V3(0,0,-h+0.6),new V3(rand(-1,1),0,-h+2)); return pts; }""")
rep("c.gateWait||(W.runaway&&W.runaway.c===c))continue;","c.gateWait||(W.runaway&&W.runaway.c===c&&c.pathEnd!=='home'))continue; /* shut for the escape, open for the walk home */")
rep("function outsideHome(c){ const h=LV().half; c.outside=true; walkPath(c,[new V3(clamp(c.g.position.x*0.5,-0.4,0.4),0,-h-1.0),new V3(0,0,-h+0.6),new V3(rand(-1,1),0,-h+2)],'home',1.0); }",
    "function outsideHome(c){ c.outside=true; walkPath(c,gateRoute(c.g.position),'home',1.0); }")
open(p,'w',encoding='utf-8').write(s); print('patched v366')
