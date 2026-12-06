"""v311: boop card - the cat keeps its eyes about a third open the whole time, slow-blinking (sometimes nearly shut,
sometimes a little less), and only opens them after the boop. The hand comes in more slowly, settles to a stop above the
nose, pauses, then boops and pulls back."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("  const b=(ph-0.3)/1.6, eye=b<0||b>1?1:b<0.35?1-b/0.35*0.92:b<0.6?0.08:0.08+(b-0.6)/0.4*0.92; /* the slow blink */\n"
    "  const touch=2.45, h=D.h; h.visible=ph>1.45&&ph<3.6;",
    "  const touch=2.75, h=D.h; h.visible=ph>1.15&&ph<3.85;\n"
    "  const sb=(c,w,d)=>{ const x=(ph-c)/w; return x>-1&&x<1?d*(0.5+0.5*Math.cos(Math.PI*x)):0; }; /* one slow blink: centre, half-width, depth */\n"
    "  const lid=0.33-sb(0.7,0.45,0.27)-sb(1.75,0.5,0.2)-sb(2.4,0.3,0.12); /* a third open, slow blinks of different depth */\n"
    "  const eye=ph<touch+0.2?lid:ph<touch+0.7?lerp(lid,1,dS((ph-touch-0.2)/0.5)):ph>BD_PER-0.5?lerp(1,0.33,dS((ph-BD_PER+0.5)/0.5)):1; /* opens only after the boop */")
rep("const ap=dSeg(ph,1.55,2.2), in0=1-(1-ap)*(1-ap)*(1-ap), dn=ph<2.2?0:ph<touch?Math.pow((ph-2.2)/(touch-2.2),2):1-dSeg(ph,touch,touch+0.14);",
    "const ap=clamp((ph-1.25)/1.1,0,1), in0=1-Math.pow(1-ap,4), dn=ph<2.5?0:ph<touch?Math.pow((ph-2.5)/(touch-2.5),2):1-dSeg(ph,touch,touch+0.16); /* slower in, settling to a stop, a beat's pause, then the boop */")
rep("const back=0.07*dSeg(ph,touch+0.1,touch+0.45)+0.45*dSeg(ph,3.05,3.45),", "const back=0.07*dSeg(ph,touch+0.1,touch+0.45)+0.45*dSeg(ph,3.35,3.75),")
open(P, 'w', encoding='utf-8').write(s)
print('v311 applied')
