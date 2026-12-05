"""v280: an annoyed cat pins its ears back. Before, the warning pose only swung the ears out sideways; now, when a
cat is about to lose patience (or swats after a too-early belly rub), its ears also fold back flat against the head
- the 'airplane ears, ready to pounce' look - and spring back up once it calms down."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("swSpd=2.2, eye=1, baseY=0, earOut=0;", "swSpd=2.2, eye=1, baseY=0, earOut=0, earBack=0;")
rep("  if(warn){ swish=0.45; swSpd=9; earOut=Math.max(earOut,0.7); }",
    "  if(warn||c.trap>0){ earBack=1; earOut=Math.max(earOut,0.55); } /* pinned back: angry, ready to pounce */\n"
    "  if(warn){ swish=0.45; swSpd=9; earOut=Math.max(earOut,0.7); }")
rep("  c.ears.forEach((e,i)=>{ const sx=i?-1:1; e.rotation.z=",
    "  c.ears.forEach((e,i)=>{ const sx=i?-1:1; e.rotation.x=lerp(e.rotation.x,-EAR_BACK*earBack,Math.min(1,dt*(earBack?14:5))); e.rotation.z=")
rep("const PICK_MS=1000,", "const EAR_BACK=1.05;\nconst PICK_MS=1000,")
open(P, 'w', encoding='utf-8').write(s)
print('v280 applied')
