"""v242: a tool button that pulses to say 'press me' (brush lesson, flea tip, any locked lesson) is gold, not the pink
of the selected tool, so it doesn't look like the Pet button. Once pressed it turns the usual selected pink."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("body.tutLock .tool.tutOk:not(.on){animation:pulse 1.1s ease-in-out infinite;background:#ffe3ec;color:var(--pinkd);box-shadow:0 0 0 3px var(--pink)}",
    "body.tutLock .tool.tutOk:not(.on){animation:pulse 1.1s ease-in-out infinite;background:#ffefb8;color:#b06d0c;box-shadow:0 0 0 3px #f6c443}")
rep(".tool.tutGlow{animation:tutGlow 1.1s ease-in-out infinite;background:#fff6d6}",
    ".tool.tutGlow:not(.on),body.tutLock .tool.tutOk.tutGlow:not(.on){animation:tutGlow 1.1s ease-in-out infinite;background:#ffefb8;color:#b06d0c}")
open(P, 'w', encoding='utf-8').write(s)
print('v242 applied')
