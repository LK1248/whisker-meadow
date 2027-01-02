import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v518: a belly rub is 7 steps, the 7th a burst of hearts; every full ring on the way counts and makes a sound; notes 3 dB louder
rep("const BELLY_RUBS=11,","const BELLY_RUBS=7,")
rep("Snd.bstep(c.bellyN-1,end?5:1,end)","Snd.bstep(c.bellyN-1,end?8:4,end)")
rep("if(U.fun)Snd.bstep(U.n-1);","if(U.fun)Snd.bstep(U.n-1,3);")
rep("c.bellyT=W.time; c.purr=1; c.stT=Math.max(c.stT,3); return; } /* had them all: just purrs","c.bellyT=W.time; c.purr=1; c.stT=Math.max(c.stT,3); spawnFx('h',c.g.position.clone().setY(.8),1,.3); Snd.ding(); return; } /* had them all: purrs, with the usual petting sound,")
rep("S.zones={}; onStroke(c,z,false,true); } } }","if(W.tool==='hand'&&c.state==='flop'&&bellyOk(c)&&((S.zones.belly||0)>best*0.3||W.time-(c.bellyT??-99)<6&&!['head','cheek','chin'].includes(z)))z='belly'; /* a hand that strays onto the chest or a paw is still rubbing the belly */ S.zones={}; onStroke(c,z,false,true); } } }")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
