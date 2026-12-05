"""v275: in the 'keeps staring at the mug' postcard the cat looks down at the mug instead of up at the ceiling."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("else if(scene==='dresser'){ cardPose(a,'idle',true,1.25,c=>{ c.bat=0.5; animateCat(c,0.02,W.time); });",
    "else if(scene==='dresser'){ cardPose(a,'idle',true,1.25,c=>{ c.bat=0.5; animateCat(c,0.02,W.time); c.head.rotation.set(MUG_LOOK[0],MUG_LOOK[1],0); });")
rep("function cardPose(c,state,sit,rotY,extra){", "const MUG_LOOK=[1.05,0];\nfunction cardPose(c,state,sit,rotY,extra){")
open(P, 'w', encoding='utf-8').write(s)
print('v275 applied')
