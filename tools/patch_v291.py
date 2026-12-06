"""v291: bonded pairs both roll over.
When a bonded pair meets a family together and the family is a match, the partner rolls onto its back for them too,
a moment after the chosen cat, with its own purr and hearts."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("else if(W.family&&W.family.mate===c){ setState(c,'greet'); c.heading=Math.PI;",
    "else if(W.family&&W.family.mate===c){ setState(c,'greet'); c.greetFlop=0; c.heading=Math.PI;")
rep("function mateBack(f){ const m=f&&f.mate; if(m&&!m.leaving",
    "function mateFlop(f,m){ m.greetFlop=Math.random()<0.6?2:1; const fm=f.members[0].g.position, cp=m.g.position, fd=Math.atan2(fm.x-cp.x,fm.z-cp.z); m.heading=fd+BELLY_SIDE*(m.greetFlop===2?1.45:1.25); m.purr=1; showIcon(m,'h',1.8); spawnFx('h',cp.clone().setY(0.7),3,0.4,0.3); } /* the bonded partner rolls over too */\n"
    "function mateBack(f){ const m=f&&f.mate; if(m)m.greetFlop=0; if(m&&!m.leaving")
rep("f.greetT=3.4; f.decided=false; c.greetFlop=0;", "f.greetT=3.4; f.decided=false; f.mateT=null; c.greetFlop=0;")
rep("    if(f.state==='greet'&&f.greetT>0){ f.greetT-=dt; const c=f.cat;\n",
    "    if(f.state==='greet'&&f.greetT>0){ f.greetT-=dt; const c=f.cat;\n"
    "      { const m=f.mate; if(f.decided&&f.match&&m&&m.state==='greet'&&!m.greetFlop){ f.mateT=(f.mateT??rand(0.2,0.5))-dt; if(f.mateT<=0)mateFlop(f,m); } }\n")
rep("if(f.greetT<=0&&f.match&&f.state==='greet'){ c.greetFlop=0; adoptOK(c); }",
    "if(f.greetT<=0&&f.match&&f.state==='greet'){ c.greetFlop=0; if(f.mate)f.mate.greetFlop=0; adoptOK(c); }")
s = s.replace("window.__wm={", "window.__wm={mateFlop,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v291 applied')
s = open(P, encoding='utf-8').read()
rep("walkTo(c,f.mate?-0.3:rand(-.2,.2),-LV().half+0.85,'greet',0.9); if(f.mate){ tag.c=null; walkTo(f.mate,0.38,-LV().half+0.95,'greet',0.9); }",
    "walkTo(c,f.mate?-0.6:rand(-.2,.2),-LV().half+0.85,'greet',0.9); if(f.mate){ tag.c=null; walkTo(f.mate,0.95,-LV().half+0.95,'greet',0.9); } /* room for both to roll over */")
open(P, 'w', encoding='utf-8').write(s)
print('v291b applied')
