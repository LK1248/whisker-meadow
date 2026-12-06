"""v300: butt-tap lesson - a pulsing green patch shows exactly where the rump is, and the hint hand pats it flat
(tap-tap-tap-tap-tap, palm down) instead of clicking. The big 'Slow' warning now says 'Slower'."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- 'Slow' -> 'Slower' ----
rep("HOURGLASS+'<b>Slow</b>'", "HOURGLASS+'<b>Slower</b>'")
rep('"Slow": ["לאט", "Doucement", "Медленно", "Piano", "천천히", "ゆっくり"]',
    '"Slower": ["לאט יותר", "Plus doucement", "Медленнее", "Più piano", "더 천천히", "もっとゆっくり"]')

# ---- the green rump patch ----
rep("#tapRing.go{animation:tapRing .55s ease-out}",
    "#tapRing.go{animation:tapRing .55s ease-out}"
    "#buttMark{position:fixed;left:0;top:0;border-radius:50%;pointer-events:none;z-index:5;"
    "background:radial-gradient(closest-side,rgba(60,240,80,.75),rgba(60,240,80,.6) 70%,rgba(60,240,80,.3));"
    "box-shadow:0 0 0 5px rgba(170,255,140,1),0 0 22px 9px rgba(40,230,70,.85)}")
rep('<div id="ghost" hidden></div>', '<div id="ghost" hidden></div><div id="buttMark" hidden></div>')

rep("function tapGesture(t,x,y){",
    "/* butt-tap lesson: green patch over the rump, and a flat hand patting it: five quick pats, a short rest */\n"
    "function buttMarkTick(c,t){ const m=$('#buttMark'), L=v=>toScreen(c.core.localToWorld(new V3(...v)));\n"
    "  const o=L([0,0.24,-0.38]), f=L([0,0.24,-0.25]), b=L([0,0.24,-0.52]), u=L([0,0.33,-0.38]), d=L([0,0.14,-0.38]), hd=L([0,0.3,0.3]);\n"
    "  if(!o.ok||!f.ok||!b.ok){ m.hidden=true; return null; } m.hidden=false;\n"
    "  const rx=Math.max(18,Math.hypot(f.x-b.x,f.y-b.y)/2+6), ry=Math.max(14,Math.hypot(u.x-d.x,u.y-d.y)/2+6), ang=Math.atan2(f.y-b.y,f.x-b.x);\n"
    "  const cyc=t%2.4, ph=cyc<1.6?(cyc%0.32)/0.32:1, hit=cyc<1.6&&ph>0.3&&ph<0.55; /* in step with the hand's pats */\n"
    "  m.style.width=2*rx+'px'; m.style.height=2*ry+'px'; m.style.marginLeft=-rx+'px'; m.style.marginTop=-ry+'px';\n"
    "  m.style.transform=`translate(${o.x}px,${o.y}px) rotate(${ang}rad) scale(${hit?1.1:1})`; const pk=pickAt({clientX:o.x,clientY:o.y}), vis=pk&&pk.cat&&pk.cat!==c?0.15:1; /* another cat in front: barely there */ m.style.opacity=vis*(hit?1:0.8+0.15*Math.sin(t*7));\n"
    "  return {x:o.x,y:Math.min(o.y,u.y+4),a:Math.atan2(hd.y-o.y,hd.x-o.x),vis}; }\n"
    "function patGesture(t,x,y,a,vis=1){ const gh=$('#ghost'), cyc=t%2.4, n=Math.floor(cyc/0.32), ph=cyc<1.6?(cyc%0.32)/0.32:1;\n"
    "  const lift=ph<0.3?1-(ph/0.3)*(ph/0.3):ph<0.42?0:dS((ph-0.42)/0.58), hit=cyc<1.6&&ph>=0.3&&ph<0.42; /* drops fast, rests a beat, lifts */\n"
    "  if(Math.cos(a)>=0)a=clamp(a,-0.4,0.4); else a=Math.PI+clamp(Math.atan2(Math.sin(a-Math.PI),Math.cos(a-Math.PI)),-0.4,0.4); /* mostly level, fingers toward the head */\n"
    "  const sg=Math.cos(a)>=0?1:-1, tilt=sg*0.22*lift, rot=a+Math.PI/2+tilt; /* fingertips dip a little as it comes down */\n"
    "  gh.style.opacity=0.95*vis; gh.style.transform=`translate(${x-29-Math.cos(a)*4}px,${y-44-36*lift}px) rotate(${rot}rad) scale(${hit?0.85:0.95},${hit?1.8:1.72})`; /* squashed across: seen palm-down */\n"
    "  const ring=$('#tapRing'); ring.style.left=x+'px'; ring.style.top=y+'px'; ring.style.transform='';\n"
    "  if(hit&&!patGesture.on){ ring.classList.remove('go'); void ring.offsetWidth; ring.classList.add('go'); } patGesture.on=hit; }\n"
    "function tapGesture(t,x,y){")
rep("  if(T.tap){ const r=toScreen(c.core.localToWorld(new V3(0,BUTT_AIM[0],BUTT_AIM[1]))); if(r.ok){ $('#ghost').style.opacity=''; tapGesture(tips.t,r.x,r.y); } } }",
    "  if(T.tap){ const r=buttMarkTick(c,tips.t); if(r)patGesture(tips.t,r.x,r.y,r.a,r.vis); } }")
rep("if(tips.cur.tap||tips.cur.kind==='flea'||tips.cur.kind==='belly'){ const gh=$('#ghost'); gh.hidden=true; gh.classList.remove('tap'); gh.style.opacity=''; }",
    "if(tips.cur.tap||tips.cur.kind==='flea'||tips.cur.kind==='belly'){ const gh=$('#ghost'); gh.hidden=true; gh.classList.remove('tap'); gh.style.opacity=''; gh.style.transform=''; } $('#buttMark').hidden=true;")
s = s.replace("window.__wm={", "window.__wm={buttMarkTick,patGesture,showTip,endTip,tips,BUTT_TIP,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v300 applied')
