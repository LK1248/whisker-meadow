# bonded pairs: the family waits until both cats are at the gate before it decides
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read().replace('\r\n','\n')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("walkTo(f.mate,G+0.95,-LV().half+0.95,'greet',0.9); }","const gd=k=>Math.hypot(k.g.position.x-G,k.g.position.z+LV().half); walkTo(f.mate,G+0.95,-LV().half+0.95,'greet',clamp(0.9*gd(f.mate)/Math.max(1,gd(c)),0.9,1.5)); /* a friend further off hurries */ }")
rep("function mateFlop(f,m){","""/* the bonded partner is still on its way: the family waits for it. Knocked off course, it sets out again */
function mateLate(f,dt){ const m=f.mate; if(!m||f.decided||m.state==='greet'||(f.lateT||0)>75)return false; if(!W.cats.includes(m)||m.leaving||m.outside||m.away>0){ f.mate=null; return false; }
  f.lateT=(f.lateT||0)+dt; if(!m.carried&&m.state!=='path'&&!(m.hopT>0)){ f.sendT=(f.sendT??0)-dt; if(f.sendT<=0){ f.sendT=2; walkTo(m,famGx(f)+0.95,-LV().half+0.95,'greet',1.3); } } return true; }
function mateFlop(f,m){""")
rep("f.greetT=3.4; f.decided=false; f.mateT=null;","f.greetT=3.4; f.decided=false; f.mateT=null; f.lateT=0; f.sendT=0;")
rep("if(f.state==='greet'&&f.greetT>0){ f.greetT-=dt; const c=f.cat;","if(f.state==='greet'&&f.greetT>0&&mateLate(f,dt)){ f.t-=dt; }\n    else if(f.state==='greet'&&f.greetT>0){ f.greetT-=dt; const c=f.cat;")
open(p,'w',encoding='utf-8',newline='').write(s)
