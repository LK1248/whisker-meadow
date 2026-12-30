import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# strays waiting behind the photo ring were frozen at the gate when a family (or a lesson) hid the ring
rep("if(held)continue; k.t-=dt; k.ring.style","if(held){ if(!W.paused&&!cam.meet&&(k.h=(k.h||0)+dt)&&(W.family||k.h>20))k.t=0; /* hidden for long, or a family is on its way: they don't wait for the ring, they just walk in */ else continue; } k.t-=dt; k.ring.style")
rep("function famHold(){ const A=!!W.stat.aday; return !!(","function strayAtGate(){ return PEEKS.length>0||W.cats.some(c=>!(c.away>0)&&!c.carried&&(c.gateWait||c.outside&&c.state==='path'&&c.pathEnd==='home')); } /* newcomers still on their way in: the next family lets them pass first */\nfunction famHold(){ const A=!!W.stat.aday; return strayAtGate()||!!(")
rep("if(W.runaway)r.push('run'); if(fairForce())","if(W.runaway)r.push('run'); if(strayAtGate())r.push('gate'); if(fairForce())")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
