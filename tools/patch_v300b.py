"""v300 (part 2): the boop lesson and the shop/wand/fair lessons don't step on each other. A shop lesson (which greys
the screen) waits while a cat is slow-blinking for a boop, and cats don't start slow-blinking at the player while
one of those lessons holds the screen. The boop card stays hidden then too."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("if(HINT_HOLD.has(h.id)&&evBusy())continue; /* guided lessons wait for events */",
    "if(HINT_HOLD.has(h.id)&&evBusy())continue; /* guided lessons wait for events */ if((SHOP_FORCE.has(h.id)||HINT_HOLD.has(h.id))&&active().some(c=>c.gaze>0||c.blinkBackT>0))continue; /* not while a cat is asking for a boop */")
rep("if(s.aff>=35&&!c.carried&&['idle','pet','shelter','watch'].includes(c.state)&&c.gaze<=0&&",
    "if(s.aff>=35&&!c.carried&&!shopForce()&&!wandForce()&&!fairForce()&&['idle','pet','shelter','watch'].includes(c.state)&&c.gaze<=0&&")
rep("if(intro.c||pl.a||br.c)return null;", "if(intro.c||pl.a||br.c||tutLock())return null;")
open(P, 'w', encoding='utf-8').write(s)
print('v300b applied')
