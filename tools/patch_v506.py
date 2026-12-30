import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# a kitten could stop a hair short of its waiting spot at the gate; its turn to go in was only counted once it had arrived, so it never went in
rep("case 'path': { const wp=c.path&&c.path[0]; if(!wp&&c.gateWait){ c.speed=0; c.heading=0; c.stT=9;\n        if(!W.paused){","case 'path': { let wp=c.path&&c.path[0]; if(c.gateWait){ if(wp&&Math.hypot(wp.x-c.g.position.x,wp.z-c.g.position.z)<0.4){ pathDone(c); wp=null; } /* near enough */ if(!wp){ c.speed=0; c.heading=0; c.stT=9; }\n        if(!W.paused){")
rep("strayIn(c,c.mother&&c.inTo?(c.inTo[0]>0?1.8:0.9):0); } break; } /* waiting at the gate to be welcomed */","strayIn(c,c.mother&&c.inTo?(c.inTo[0]>0?1.8:0.9):0); if(!c.gateWait)break; } if(!wp)break; } /* waiting at the gate to be welcomed; the turn to go in also comes while still walking up */")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
