"""v273: collars sit on the neck. They used to ride low on the chest; now the band sits higher and further forward,
tilted to follow the neck, and a little snugger, with the tag hanging at the throat."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("const g=new THREE.Group(); g.position.set(0,0.06,0.42); g.rotation.x=-Math.PI/2+0.35;",
    "const g=new THREE.Group(); g.position.set(...COLLAR_AT); g.rotation.x=-Math.PI/2+COLLAR_TILT; g.scale.setScalar(COLLAR_S); /* on the neck, following its slope */")
rep("function setCollar(c,col){", "const COLLAR_AT=[0,0.15,0.47], COLLAR_TILT=0.6, COLLAR_S=0.86;\nfunction setCollar(c,col){")
open(P, 'w', encoding='utf-8').write(s)
print('v273 applied')
s = s.replace("window.__wm={", "window.__wm={renderer,scene,setCollar,", 1)
open(P, 'w', encoding='utf-8').write(s)
