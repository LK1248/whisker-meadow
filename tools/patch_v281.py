"""v281: bonded pairs meet the family together.
When you pick a cat for a family and its best friend (bond 65+) is also ready for a home, the friend now walks up to
the gate beside it and greets the family too, instead of appearing only at the moment of adoption. If the family says
'not quite' or leaves, both cats head back into the meadow together; if they say yes, both go home with them as before."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# pick: the friend comes along
rep("  W.pickHome=false; f.state='walking'; f.cat=c; renderFamily('Saying hello…'); tag.c=null; walkTo(c,rand(-.2,.2),-LV().half+0.85,'greet',0.9); }",
    "  W.pickHome=false; f.state='walking'; f.cat=c; renderFamily('Saying hello…'); tag.c=null;\n"
    "  const [fr,bv]=bestFriend(c); f.mate=fr&&bv>=65&&readyHome(fr)&&!fr.carried&&fr.state!=='path'?fr:null; /* a bonded pair meets the family together */\n"
    "  walkTo(c,f.mate?-0.3:rand(-.2,.2),-LV().half+0.85,'greet',0.9); if(f.mate){ tag.c=null; walkTo(f.mate,0.38,-LV().half+0.95,'greet',0.9); } }\n"
    "function mateBack(f){ const m=f&&f.mate; if(m&&!m.leaving&&['path','greet'].includes(m.state))backFromGate(m); if(f)f.mate=null; }")
# the friend arrives: stand and greet beside its buddy
rep("  else if(e==='greet'){ if(W.family&&W.family.cat===c)famGreet(c); else backFromGate(c); }",
    "  else if(e==='greet'){ if(W.family&&W.family.cat===c)famGreet(c); else if(W.family&&W.family.mate===c){ setState(c,'greet'); c.heading=Math.PI; showIcon(c,'sniff',1.3); } else backFromGate(c); }")
# adoption: take the friend that came along
rep("const [fr,bv]=bestFriend(c); f.cats=[c];\n  if(fr&&bv>=65&&readyHome(fr)){ f.cats.push(fr); W.stat.pairs++; walkTo(fr,0.55,-LV().half+0.85,'bye',1.2); }",
    "const fr=f.mate&&readyHome(f.mate)?f.mate:null; f.cats=[c]; if(f.mate&&!fr)mateBack(f);\n  if(fr){ f.cats.push(fr); W.stat.pairs++; walkTo(fr,0.55,-LV().half+0.85,'bye',1.2); }")
# not a match / family leaves: both go back
rep("floatWorld(c.g.position.clone().setY(1.2),f.scruffy?'Needs a brush':'Not quite'); backFromGate(c);",
    "floatWorld(c.g.position.clone().setY(1.2),f.scruffy?'Needs a brush':'Not quite'); backFromGate(c); mateBack(f);")
rep("if(f.cat&&!f.cat.leaving&&['path','greet'].includes(f.cat.state))backFromGate(f.cat); }",
    "if(f.cat&&!f.cat.leaving&&['path','greet'].includes(f.cat.state))backFromGate(f.cat); mateBack(f); }")
open(P, 'w', encoding='utf-8').write(s)
print('v281 applied')
s = s.replace("window.__wm={", "window.__wm={pickForHome,addBond,getBond,", 1)
open(P, 'w', encoding='utf-8').write(s)
