# v442 (looks): no dust bubbles over a cat rolling by the catnip
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
o = " if((N.dust=(N.dust||0)-dt)<=0){ N.dust=0.7; dustPuff(c,2); }"
assert s.count(o) == 1
io.open(P, 'w', encoding='utf-8').write(s.replace(o, ""))
print('ok')
