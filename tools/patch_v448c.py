# v448: takes off from just outside the platform's edge, never through it from below
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
o = "for(let R=0.5;R<LEAP_MAX;R+=0.1)"
assert s.count(o) == 1
s = s.replace(o, "for(let R=0.55+0.35*sc;R<LEAP_MAX;R+=0.1)")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
