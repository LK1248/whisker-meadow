"""v231: stray-in-a-box picture - framed lower (the head sits nearer the middle, not against the top) and ~8% closer."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "pCam.fov=30; pCam.position.set(0.6*sc,1.35*sc,3.15*sc); pCam.lookAt(0,0.6*sc,0);"
if s.count(old) != 1: sys.exit('match')
s = s.replace(old, "pCam.fov=27.6; pCam.position.set(0.6*sc,1.4*sc,3.15*sc); pCam.lookAt(0,0.76*sc,0);")
open(P, 'w', encoding='utf-8').write(s)
print('v231 applied')
