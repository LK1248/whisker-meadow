"""v204: picking a cat up takes a 1 s long press instead of 0.45 s. The ring appears after 0.2 s and fills over 0.8 s."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("    if(e>130){ r.hidden=false; r.style.transform=`translate(${P.hx}px,${P.hy}px)`; r.style.setProperty('--p',clamp((e-130)/320,0,1)); }\n    if(e>450)startCarry(P.cat); }",
    "    if(e>PICK_SHOW){ r.hidden=false; r.style.transform=`translate(${P.hx}px,${P.hy}px)`; r.style.setProperty('--p',clamp((e-PICK_SHOW)/(PICK_MS-PICK_SHOW),0,1)); }\n    if(e>PICK_MS)startCarry(P.cat); }")
rep("function startCarry(c){", "const PICK_MS=1000, PICK_SHOW=200; // long press to pick a cat up (ms), and when its ring appears\nfunction startCarry(c){")
open(P, 'w', encoding='utf-8').write(s)
print('v204 applied')
