"""v267: you can boop a cat that is slow-blinking at you while holding the laser pointer (or the feather wand):
a tap on (or right next to) that cat counts as the boop instead of moving the laser dot."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("  if(W.tool==='wand'){ P.mode='wand'; wandDown(e); return; }\n  if(W.tool==='laser'){ P.mode='laser'; laserMove(e); return; }",
    "  if((W.tool==='wand'||W.tool==='laser')&&!(hit&&hit.cat)){ const nc=nearCat(e,e.pointerType!=='mouse'); if(nc&&nc.cat&&nc.cat.blinkBackT>0)hit=nc; }\n"
    "  if((W.tool==='wand'||W.tool==='laser')&&hit&&hit.cat&&hit.cat.blinkBackT>0){ P.mode='catPending'; P.cat=hit.cat; P.zone=hit.zone; return; } /* boop a blinking cat with any tool */\n"
    "  if(W.tool==='wand'){ P.mode='wand'; wandDown(e); return; }\n  if(W.tool==='laser'){ P.mode='laser'; laserMove(e); return; }")
open(P, 'w', encoding='utf-8').write(s)
print('v267 applied')
