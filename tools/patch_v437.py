# v437: the camera rises to a cat being petted on the cat tree or gym; it stays up there as long as the petting goes on,
#       and leaves with a proper jump down
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


# camera height
rep("function updateCamera(dt){", """function upY(c){ return c&&c.state==='perch'?Math.max(0,c.g.position.y):0; } /* how high a cat sits on a tree or gym */
function camLift(dt){ /* rises to a petted or chosen cat up on a perch, and settles back after; starts and stops gently */ const L=cam.li||(cam.li={y:0,v:0,c:null,t:-99}), now=lessonCamCats(), c=cam.meet?null:(cam.close&&cam.close.c)||(P.mode==='stroke'&&S.cat)||PZ.c||(now&&now.length===1&&now[0])||null;
  if(c){ L.c=c; L.t=W.time; } else if(W.time-L.t>2.5)L.c=null; const g=upY(L.c), w=2.6, h=Math.min(dt,0.05); L.v+=((g-L.y)*w*w-2*w*L.v)*h; L.y+=L.v*h; if(!g&&Math.abs(L.y)+Math.abs(L.v)<0.002)L.y=L.v=0; return L.y; }
function updateCamera(dt){""")
rep("  const t=cam.target; camera.position.set(t.x+cam.dist*Math.sin(cam.phi)*Math.sin(cam.theta),t.y+",
    "  const t=cam.aim||(cam.aim=new V3()); t.copy(cam.target); t.y+=camLift(dt); camera.position.set(t.x+cam.dist*Math.sin(cam.phi)*Math.sin(cam.theta),t.y+")
rep("a=toScreen(p.clone().setY(0)), b=toScreen(p.clone().setY(0.9*c.g.scale.y));", "u=upY(c), a=toScreen(p.clone().setY(u)), b=toScreen(p.clone().setY(u+0.9*c.g.scale.y));")
rep("const q=toScreen(c.g.position.clone().setY(0.35*c.g.scale.y)); if(!q.ok)continue;", "const q=toScreen(c.g.position.clone().setY(upY(c)+0.35*c.g.scale.y)); if(!q.ok)continue;")
rep("const s=toScreen(c.g.position.clone().setY(0.4)); return !s.ok", "const s=toScreen(c.g.position.clone().setY(upY(c)+0.4)); return !s.ok")

# staying up
rep("c.speed=0; if(c.climb){ if(climbTick(c,dt)){", "c.speed=0; if(W.time-(c.petU??-99)<4&&!(c.leaveT>0)&&!(c.over>=3)){ /* being petted: no thought of leaving */ c.stT=Math.max(c.stT,3); if(c.climb&&c.climb.down&&!c.climb.i&&c.climb.t<=0)c.climb=null; } if(c.climb){ if(climbTick(c,dt)){")
rep("function walkAway(c,run=true,dist=2.6){ ", "function walkAway(c,run=true,dist=2.6){ if(c.state==='perch'){ /* from a perch: jump down */ const it=c.useItem, k=it&&it.occ?it.occ.indexOf(c):-1; if(k>=0){ if(!c.climb)climbStart(c,it,k,true); c.flick=0.8; c.over=0; c.purr=0; c.leaveT=2.2; c.petT=0; return; } } ")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
