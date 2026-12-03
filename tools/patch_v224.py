"""v224: belly rubs.
- Every cat that offers its belly lies in the full stretch (legs reaching forward and back), whatever its love; the
  curled 'not sure' pose stays only for flops that aren't an offer.
- The wordless belly bubble (big love -> big heart, small love -> claws) shows for the first 3 belly offers, not just
  the first one, so the player sees it with cats of different love before it stops."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("const free=!c.carried&&!(c.trap>0), inv=free&&c.s.aff>=75, grd=free&&!inv;",
    "const free=!c.carried&&!(c.trap>0), inv=free&&(c.s.aff>=75||c.offer), grd=free&&!inv; /* any cat offering its belly stretches out */")
rep("if(r<0.28&&s.aff>=35&&c.state==='pet'&&!lessonOn()&&W.stat.bellyTip){ setState(c,'flop',7); c.offer=true; c.petT=3; }",
    "if(r<0.28&&s.aff>=35&&c.state==='pet'&&!lessonOn()&&W.stat.bellyTip){ const tip=(W.stat.bellyTipN??1)<BELLY_TIPS&&!tips.cur&&!tutLock()&&!evBusy()&&!shopForce()&&!wandForce()&&!fairForce(); setState(c,'flop',tip?30:7); c.offer=true; c.petT=3; if(tip)showTip('belly',c,BELLY_TIP,999,false); }")
rep("W.stat[kind+'Tip']=1; }", "W.stat[kind+'Tip']=1; if(kind==='belly')W.stat.bellyTipN=(W.stat.bellyTipN||0)+1; }")
rep("const tips={cur:null,t:0};", "const tips={cur:null,t:0}, BELLY_TIPS=3; // the belly bubble shows for this many offers")
open(P, 'w', encoding='utf-8').write(s)
print('v224 applied')
