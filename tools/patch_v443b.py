# v443 (reach): the low platform of the tall tree sits 0.50 from the trunk and was never reachable
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
o = "return Math.hypot(a.x+dx*t-x,a.z+dz*t-z)>0.5; }); }"
assert s.count(o) == 1
io.open(P, 'w', encoding='utf-8').write(s.replace(o, "return Math.hypot(a.x+dx*t-x,a.z+dz*t-z)>0.45; }); }"))
print('ok')
