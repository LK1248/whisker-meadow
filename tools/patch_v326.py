"""v326: mug postcard - the cat sits on top of the dresser (it was drawn low, in front of the top drawer) and looks
down at the mug."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("const MUG_LOOK=[0.3,0], MUG_CAM=", "const MUG_LOOK=[0.85,0], MUG_RECT=[40,10,200,150], MUG_CAM=")
rep("camAt(MUG_CAM[0],MUG_CAM[1]); rect=[40,30,200,150]; }", "camAt(MUG_CAM[0],MUG_CAM[1]); rect=MUG_RECT.slice(); }")
rep("MUG_LOOK,MUG_CAM,", "MUG_LOOK,MUG_CAM,MUG_RECT,postcard,")
open(P, 'w', encoding='utf-8').write(s)
print('v326 applied')
