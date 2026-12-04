"""v256: a cat with fleas is never picked for adoption (no house icon, not counted as ready), so a family only
comes when at least one flea-free cat is ready for a home."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function readyHome(c){ return c.age>=1&&!hasKits(c)&&!c.forever&&",
    "function readyHome(c){ return c.age>=1&&!hasKits(c)&&!c.forever&&!c.fleas&&")
open(P, 'w', encoding='utf-8').write(s)
print('v256 applied')
s = s.replace("window.__wm={", "window.__wm={readyHome,", 1)
open(P, 'w', encoding='utf-8').write(s)
