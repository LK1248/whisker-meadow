"""v226: rushed lesson card - the offended cat turns round and runs off to the LEFT of the card (toward its tail end,
slightly away from the viewer), instead of off to the right."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("if(run>0){ k.g.rotation.y=-1.7*dSeg(t,3.5,3.9); const go=Math.max(0,t-3.8)*3.4; k.g.position.set(-Math.sin(1.7)*go,0.06*Math.abs(Math.sin(t*16))*(go>0?1:0),-Math.cos(1.7)*go*0.3);",
    "if(run>0){ k.g.rotation.y=DB_TURN*dSeg(t,3.5,3.9); const go=Math.max(0,t-3.8)*3.4; k.g.position.set(Math.sin(DB_TURN)*go,0.06*Math.abs(Math.sin(t*16))*(go>0?1:0),Math.cos(DB_TURN)*go);")
rep("D.sh.rotation.z=-1.7*dSeg(t,3.5,3.9);", "D.sh.rotation.z=DB_TURN*dSeg(t,3.5,3.9);")
rep("const DB_ON=0.44,", "const DB_TURN=-2.75; /* runs off toward its tail end: the card's left (it's mirrored) */\nconst DB_ON=0.44,")
open(P, 'w', encoding='utf-8').write(s)
print('v226 applied')
