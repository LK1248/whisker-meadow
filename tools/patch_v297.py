"""v297: petting lesson, 'too fast' card - a proper swat: the cat crouches and twists toward the hand, cocks its paw out
to the side, swipes fast, swipes again, then recovers and bolts. It now runs off toward about half past ten on the card."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("const DB_TURN=-2.75; /* runs off toward its tail end: the card's left (it's mirrored) */",
    "const DB_TURN=-2.35; /* runs off up and to the left on the card (it's mirrored): about half past ten */")
rep("  if(swipe||t>=3.49&&t<4.24){ const sw=Math.sin(Math.PI*clamp((t-3.49)/0.6,0,1)); k.legs[0].rotation.x=-2.1*sw; k.legs[0].rotation.z=0.65*sw; k.head.rotation.x=-0.1; }\n",
    "  if(t>=3.15&&t<4.2){ /* the swat: crouch and twist toward the hand, paw cocked out to the side, two fast swipes, recover */\n"
    "    const a=dSeg(t,3.15,3.45), r=dSeg(t,3.8,4.14), w=a*(1-r), L=k.legs[0];\n"
    "    const seg=(t0,t1,x0,x1)=>lerp(x0,x1,dS(clamp((t-t0)/(t1-t0),0,1))); /* paw pose: cocked out to the side, up at the hand, drop a little, up again */\n"
    "    const lx=t<3.45?-1.2*a:t<3.58?seg(3.45,3.58,-1.2,-3.0):t<3.66?seg(3.58,3.66,-3.0,-1.9):t<3.75?seg(3.66,3.75,-1.9,-2.9):-2.9*(1-r), lz=t<3.45?1.1*a:t<3.58?seg(3.45,3.58,1.1,0.3):t<3.66?seg(3.58,3.66,0.3,0.8):t<3.75?seg(3.66,3.75,0.8,0.35):0.35*(1-r);\n"
    "    const hit=(t>=3.45&&t<3.62?Math.sin(Math.PI*(t-3.45)/0.17):0)+(t>=3.66&&t<3.79?0.7*Math.sin(Math.PI*(t-3.66)/0.13):0);\n"
    "    L.rotation.x=lx; L.rotation.z=lz; L.scale.y=k.legS[0]*(1+0.15*w); /* reaching up */\n"
    "    k.legs[1].rotation.z=-0.18*w; k.legs[1].rotation.x=0.15*w; /* the other front leg braces */\n"
    "    k.core.rotation.y=(0.4*a+0.12*hit)*(1-r); k.core.rotation.x=-0.12*w-0.2*hit; k.core.rotation.z=-0.12*w; k.core.position.y+=0.03*hit-0.02*w; /* rears and leans into it */\n"
    "    k.head.rotation.x=-0.14*w; k.head.rotation.z=-0.15*w; }\n")
s = s.replace("window.__wm={", "window.__wm={demoBad,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v297 applied')
