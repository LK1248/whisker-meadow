import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v511: a cat on its way to its new family never stays wedged at the gate
rep("function solid(c){ return c.away<=0&&","function solid(c){ return !c.ghost&&c.away<=0&&")
rep("N=W.cats.filter(c=>!(c.away>0)&&!c.carried&&c.g.visible&&c.g.position.y<0.6","N=W.cats.filter(c=>!c.ghost&&!(c.away>0)&&!c.carried&&c.g.visible&&c.g.position.y<0.6")
rep("      if(c.pathEnd==='home'&&c.outside&&gateLeap(c,dt))break;\n","""      if(c.pathEnd==='home'&&c.outside&&gateLeap(c,dt))break;
      if(['out','bye','greet'].includes(c.pathEnd)&&!c.outside&&!(c.hopT>0)){ gateSlip(c,dt); if(c.path[0]!==wp)break; }
""")
rep("function moveToward(c,dt,speed,stop=0.15){","""/* going home with a family, but held up by a cat, the door or a corner: after a moment it slips past instead of standing there while everyone waits */
function gateSlip(c,dt){ const p=c.g.position, h=LV().half, out=c.pathEnd==='out'; if(c.ghost){ if(out&&p.z<-h-0.7)c.ghost=false; return; } if(out&&p.z<-h-0.7){ c.gsP=null; return; }
  if(!c.gsP||c.gsE!==c.pathEnd){ c.gsP=[p.x,p.z]; c.gsE=c.pathEnd; c.gsT=0; c.gsN=0; return; } c.gsT+=dt; if(c.gsT<1.2)return; const mv=Math.hypot(p.x-c.gsP[0],p.z-c.gsP[1]); c.gsT=0; c.gsP=[p.x,p.z]; c.gsN=mv<0.3?c.gsN+1:0; if(c.gsN<(out?1:2))return;
  const gx=gate2Hinge&&Math.abs(p.x-GATE2_X)<Math.abs(p.x)?GATE2_X:0; if(Math.abs(p.x-gx)>4||p.z>-h+5)return; /* only by the gate */ c.gsN=0; c.ghost=true; rec('slip',c.name+' '+c.pathEnd+' '+(p.x-gx).toFixed(1)+','+(p.z+h).toFixed(1));
  if(out){ c.path=c.path.filter(v=>v.z<-h-0.5); if(Math.abs(p.x-gx)>0.3)c.path.unshift(new V3(gx+0.05,0,-h+Math.max(0.75,Math.min(1.2,p.z+h)))); } else if(c.goal)c.path=[c.goal.clone()]; }
function moveToward(c,dt,speed,stop=0.15){""")
rep("function setState(c,st,dur=0){ c.ballGo=null;","function setState(c,st,dur=0){ c.ballGo=null; c.ghost=false; c.gsP=null;")
rep("if(f.catsGo&&k.state!=='path'&&!(k.goAt>f.byeT","if(f.catsGo&&(k.state!=='path'||k.pathEnd==='bye')&&!(k.goAt>f.byeT")
rep("k.goAt=f.byeT+(grandDay()?4:9)","k.goAt=f.byeT+(W.stat.aday?4:9)")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
