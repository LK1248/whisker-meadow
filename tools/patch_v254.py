"""v254: the belly-rub hint bubble shows for the first 5 cats that offer their bellies (was 3)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("BELLY_TIPS=3; // the belly bubble shows for this many offers", "BELLY_TIPS=5; // the belly bubble shows for this many offers")
open(P, 'w', encoding='utf-8').write(s)
print('v254 applied')
