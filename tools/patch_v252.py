"""v252: the gate only swings for cats actually crossing it (outside, coming in, running off, or leaving with their
new family) -- not when an adoptee walks up to greet the family, and not while it waits to go."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("if(c.outside||c.leaving||c.state==='path'||dz<0.15){ want=1; break; }",
    "if(c.outside||(c.state==='path'&&['out','home','hide'].includes(c.pathEnd))||dz<0.15){ want=1; break; }")
open(P, 'w', encoding='utf-8').write(s)
print('v252 applied')
