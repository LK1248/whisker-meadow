"""v305: butt-tap lesson - only butt taps: no cat starts slow-blinking for a boop while it runs, and the lesson cat's
own boop ask is cleared. The green patch is softer. The hint hand pats with its fingertips, right on the patch's centre."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- only butt taps during the butt-tap lesson ----
rep("if(s.aff>=35&&!c.carried&&!shopForce()&&!wandForce()&&!fairForce()&&",
    "if(s.aff>=35&&!c.carried&&!shopForce()&&!wandForce()&&!fairForce()&&!(tips.cur&&tips.cur.kind==='butt')&&")
rep("if(kind==='butt'){ c.buttLike=true;",
    "if(kind==='butt'){ for(const o of active()){ o.gaze=0; o.blinkBackT=0; if(o.iconKind==='blink')o.iconT=0; } /* nothing else asked of the player meanwhile */ c.buttLike=true;")

# ---- softer green ----
rep("background:radial-gradient(closest-side,rgba(60,240,80,.75),rgba(60,240,80,.6) 70%,rgba(60,240,80,.3));"
    "box-shadow:0 0 0 5px rgba(170,255,140,1),0 0 22px 9px rgba(40,230,70,.85)}",
    "background:radial-gradient(closest-side,rgba(70,200,85,.42),rgba(70,200,85,.32) 70%,rgba(70,200,85,.12));"
    "box-shadow:0 0 0 4px rgba(150,235,130,.8),0 0 12px 4px rgba(50,190,70,.45)}")
rep("m.style.opacity=vis*(hit?1:0.8+0.15*Math.sin(t*7));", "m.style.opacity=vis*(hit?0.95:0.65+0.15*Math.sin(t*7));")

# ---- fingertips land on the centre ----
rep("return {x:o.x,y:Math.min(o.y,u.y+4),a:Math.atan2(hd.y-o.y,hd.x-o.x),vis}; }",
    "return {x:o.x,y:o.y,a:Math.atan2(hd.y-o.y,hd.x-o.x),vis}; }")
rep("const sg=Math.cos(a)>=0?1:-1, tilt=sg*0.22*lift, rot=a+Math.PI/2+tilt; /* fingertips dip a little as it comes down */\n"
    "  gh.style.opacity=0.95*vis; gh.style.transform=`translate(${x-29-Math.cos(a)*4}px,${y-44-36*lift}px) rotate(${rot}rad) scale(${hit?0.85:0.95},${hit?1.8:1.72})`; /* squashed across: seen palm-down */",
    "const sg=Math.cos(a)>=0?1:-1, tilt=sg*(0.22-0.42*lift), rot=a+Math.PI/2+tilt, sy=hit?1.8:1.72, L=24*sy; /* fingertips lead down into the pat, flick up as it lifts */\n"
    "  const fx=x-Math.cos(a+tilt)*L, fy=y-Math.sin(a+tilt)*L-3-34*lift; /* placed so the fingertips, not the palm, land on the spot */\n"
    "  gh.style.opacity=0.95*vis; gh.style.transform=`translate(${fx-29}px,${fy-29}px) rotate(${rot}rad) scale(${hit?0.85:0.95},${sy})`; /* squashed across: seen palm-down */")
open(P, 'w', encoding='utf-8').write(s)
print('v305 applied')

# ---- faster, harder pats: six quick ones (0.2 s apart) then a short rest; green a touch stronger than first tried ----
s = open(P, encoding='utf-8').read()
rep("const cyc=t%2.4, ph=cyc<1.6?(cyc%0.32)/0.32:1, hit=cyc<1.6&&ph>0.3&&ph<0.55;", "const cyc=t%1.8, ph=cyc<1.2?(cyc%0.2)/0.2:1, hit=cyc<1.2&&ph>0.3&&ph<0.6;")
rep("const gh=$('#ghost'), cyc=t%2.4, n=Math.floor(cyc/0.32), ph=cyc<1.6?(cyc%0.32)/0.32:1;", "const gh=$('#ghost'), cyc=t%1.8, ph=cyc<1.2?(cyc%0.2)/0.2:1; /* six fast pats, a short rest */")
rep("hit=cyc<1.6&&ph>=0.3&&ph<0.42;", "hit=cyc<1.2&&ph>=0.3&&ph<0.42;")
rep("fy=y-Math.sin(a+tilt)*L-3-34*lift;", "fy=y-Math.sin(a+tilt)*L-3-40*lift;")
rep("rgba(70,200,85,.42),rgba(70,200,85,.32) 70%", "rgba(70,205,85,.5),rgba(70,205,85,.38) 70%")
rep("0 0 0 4px rgba(150,235,130,.8)", "0 0 0 4px rgba(150,240,130,.9)")
open(P, 'w', encoding='utf-8').write(s)
print('v305 faster pats applied')
