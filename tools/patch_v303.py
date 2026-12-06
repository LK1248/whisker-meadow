"""v303: a belly-up cat that isn't ready for a belly rub lies stretched out like the others instead of tucking its paws in
(ears back and a flicking tail still say 'careful'). Belly rubs climb the chime scale, one step per rub, like butt taps."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("else if(grd){ rz=2.3; legA=[1.15,1.05,-0.8,-0.9]; swish=0.55; swSpd=4.5; earOut=0.55; eye=0.95; hx=0.15; } /* not sure yet: paws tucked, ears back, tail flicking */",
    "else if(grd){ rz=2.25; legA=[-0.8,-0.75,0.7,0.65]; swish=0.55; swSpd=4.5; earOut=0.55; eye=0.95; hx=0.15; } /* not sure yet: stretched out too, but ears back, wide eyes and a flicking tail */")
rep("spawnFx('h',c.g.position.clone().setY(.8),2); Snd.ding(); return; }",
    "spawnFx('h',c.g.position.clone().setY(.8),2); if(W.time-(c.bellyT??-99)>BUTT_RESET)c.bellyN=0; c.bellyT=W.time; Snd.step(c.bellyN||0); c.bellyN=(c.bellyN||0)+1; return; } /* each rub a step up the scale, like butt taps */")
open(P, 'w', encoding='utf-8').write(s)
print('v303 applied')
