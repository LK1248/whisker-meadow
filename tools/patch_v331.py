"""v331: the petting lesson's green pulse shows for any pace that isn't too fast (slow petting counted as 'off' before)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("if(x>=-tol&&(c.fastM||0)<0.45)demoOk(); }", "if((c.fastM||0)<0.45)demoOk(); }")
open(P, 'w', encoding='utf-8').write(s)
print('v331 applied')
