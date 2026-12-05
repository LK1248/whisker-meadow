"""v261: petting the head looks different from petting the back.
- Head, cheeks or chin: the cat turns its head toward the player, tips it up into the hand and rubs its cheek against
  it (slow side-to-side roll and turn), eyes half closed. A chin scratch lifts the chin higher.
- Back or rump: the head stays forward and dips a little, the back end lifts into the hand (a gentle arch), the tail
  goes up tall with a little quiver.
Both blend in and out over a fraction of a second, from where the hand has been in the last half second."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# remember where the hand is
rep("function petMove(c,len,zone){\n",
    "function petMove(c,len,zone){ c.touchZ=zone; c.touchT=W.time;\n")

# pose blend at the end of the pet pose
rep("    if(c.loafPet){ coreY=0.3; rx=0; rz*=0.3; legA=[1.3,1.3,-1.3,-1.3]; tailUp=-0.9+0.3*j; swish=0.08; swSpd=2.2; baseY=c.loafPet.y; hx=Math.max(hx,-0.1); } }",
    "    if(c.loafPet){ coreY=0.3; rx=0; rz*=0.3; legA=[1.3,1.3,-1.3,-1.3]; tailUp=-0.9+0.3*j; swish=0.08; swSpd=2.2; baseY=c.loafPet.y; hx=Math.max(hx,-0.1); }\n"
    "    { const fresh=W.time-(c.touchT??-9)<0.5, z=c.touchZ, onHead=fresh&&['head','cheek','chin'].includes(z), onBack=fresh&&['back','rump'].includes(z);\n"
    "      c.headK=lerp(c.headK||0,onHead?1:0,Math.min(1,dt*(onHead?4:1.8))); c.backK=lerp(c.backK||0,onBack?1:0,Math.min(1,dt*(onBack?3:1.5)));\n"
    "      const hk=c.headK, bk=c.backK;\n"
    "      if(hk>0.01){ const p=c.g.position, yaw=clamp(angDiff(c.heading,Math.atan2(camera.position.x-p.x,camera.position.z-p.z)),-0.9,0.9), rub=Math.sin(t*2.4+c.id*1.7), chin=z==='chin'?1:0;\n"
    "        /* head pets: face the player, tip up into the hand, rub a cheek side to side against it */\n"
    "        hy=lerp(hy,yaw*0.7+rub*0.32,hk); hz=lerp(hz,rub*0.42,hk); hx=lerp(hx,-0.32-0.3*chin,hk); eye=lerp(eye,0.32,hk); rz=lerp(rz,rz*0.4+rub*0.05,hk); }\n"
    "      if(bk>0.01&&!c.loafPet){ /* back pets: head forward and low, rump lifts into the hand, tail tall and quivering */\n"
    "        hy*=1-0.8*bk; hz*=1-0.7*bk; hx=lerp(hx,0.12,bk); rx=lerp(rx,0.1,bk); coreY+=0.025*bk; rz*=1-0.5*bk; tailUp=lerp(tailUp,1.45,bk); swish=lerp(swish,0.04,bk); swSpd=lerp(swSpd,14,bk); eye=lerp(eye,0.5,bk); } } }")
open(P, 'w', encoding='utf-8').write(s)
print('v261 applied')
