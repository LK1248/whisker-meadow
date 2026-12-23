# v446: a cat going crazy on catnip can't be sent to the fair
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
o = "!c.carried&&!c.outside&&!c.leaving&&c.showCD<=0&&c.age>=1&&s.health>=60"
assert s.count(o) == 1
s = s.replace(o, "!nipWild(c)&&" + o)
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
