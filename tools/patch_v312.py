"""v312: the cat's stats card (with its fair ribbon) stays hidden during the butt-tap lesson, as it does in the belly one."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "if(T.kind==='belly')tag.c=null; // the cat's card would cover the bubble"
if s.count(old) != 1: sys.exit('no match')
s = s.replace(old, "if(T.kind==='belly'||T.kind==='butt')tag.c=null; // the cat's card (and its fair ribbon) would cover the bubble and distract")
open(P, 'w', encoding='utf-8').write(s)
print('v312 applied')
