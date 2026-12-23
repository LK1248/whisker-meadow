# v430: on a cat tree cats go to the top level and loaf there; a fuller jump down (look over the edge, crouch, leap, soft landing)
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("function perchFree(it){ if(!it.spots)return -1;", "function perchFree(it){ if(!it.spots)return -1; if(it.kind==='tree'){ const k=it.spots.length-1; return it.occ[k]?-1:k; } /* always the top level of a cat tree */")
rep("function perchPick(it,p){ ", "function perchPick(it,p){ if(it.kind==='tree')return perchFree(it); ")
rep("c.climb={pts,i:0,t:-0.34,y:pts[0].y,down:!!down}; }", "c.climb={pts,i:0,t:down?-0.95:-0.34,y:pts[0].y,down:!!down}; }")
rep("Math.hypot(a.x+dx*t-x,a.z+dz*t-z)>0.42;", "Math.hypot(a.x+dx*t-x,a.z+dz*t-z)>0.5;")
rep("    if(q<0){ coreY=0.33;", "    if(q<0&&L.down&&L.t<-0.3){ coreY=0.42; legA=[-0.12,-0.12,0.1,0.1]; rx=0.1; hx=0.55; } /* up on its feet, looking over the edge */\n    else if(q<0){ coreY=0.33;")
rep("rx=L.up>0?-0.16:0.2; }", "rx=L.up>0?-0.16:0.3; }")
rep("if(dn){ c.landed=true; setState(c,'idle',1.5); }", "if(dn){ c.landed=true; setState(c,'idle',1.5); c.sit=false; c.landSq=0.45; }")
rep("  if(st==='perch'&&c.climb){ const L=c.climb,", "  if(c.landSq>0){ c.landSq-=dt; const u=Math.sin(Math.PI*clamp(1-c.landSq/0.45,0,1)); coreY-=0.15*u; rx+=0.14*u; legA=[-0.45*u,-0.45*u,0.55*u,0.55*u]; } /* soft landing: the legs give */\n  if(st==='perch'&&c.climb){ const L=c.climb,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
