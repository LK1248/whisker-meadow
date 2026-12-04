"""v250: strays (and a mama with kittens) walk up to the gate and wait outside it until their welcome card is shown
and closed; only then does the gate swing open and they walk in."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- arrival: walk up to the gate and wait outside ----
rep("x:0,z:-h+0.45,s:{aff:rand(15,25),full:35", "x:0,z:-h-2.8,s:{aff:rand(15,25),full:35")
rep("goTo(mama,0,-h+2.2,null);", "strayWait(mama,0,-h-0.85,0,-h+2.2);")
rep("x:rand(-.5,.5),z:-h+0.5,s:{aff:rand(25,40)", "x:rand(-.5,.5),z:-h-3.1,s:{aff:rand(25,40)")
rep("goTo(k,rand(-.6,.6),-h+1.8,null);", "strayWait(k,i?0.42:-0.42,-h-0.6,rand(-.6,.6),-h+1.8);")
rep("x:rand(-0.3,0.3),z:-h+0.45,", "x:rand(-0.3,0.3),z:-h-2.8,", 2)
rep("goTo(c,rand(-1,1),-h+2.4,null);", "strayWait(c,0,-h-0.8,rand(-1,1),-h+2.4);", 2)
rep("function heartBetween(a,b){",
    "// a stray waits just outside the gate until it has been welcomed (its card shown and closed), then walks in\n"
    "function strayWait(c,wx,wz,ix,iz){ c.outside=true; c.gateWait=true; c.gateT=0; c.inTo=[ix,iz+LV().half]; c.heading=0; walkPath(c,[new V3(wx,0,wz)],'gateWait',0.9); }\n"
    "function strayIn(c){ if(!c.gateWait)return; c.gateWait=false; const h=LV().half, [ix,iz]=c.inTo||[0,2], x0=c.g.position.x*0.4;\n"
    "  walkPath(c,[new V3(x0,0,-h-0.35),new V3(x0*0.5,0,-h+0.6),new V3(ix,0,iz-h)],'home',1); }\n"
    "function heartBetween(a,b){")
rep("  else if(e==='home'){ c.outside=false;", "  else if(e==='gateWait'){ setState(c,'path'); c.heading=0; }\n  else if(e==='home'){ c.outside=false;")
rep("case 'path': { const wp=c.path&&c.path[0]; if(!wp){ pathDone(c); break; }",
    "case 'path': { const wp=c.path&&c.path[0]; if(!wp&&c.gateWait){ c.speed=0; c.heading=0; c.stT=9;\n"
    "        if(!W.paused){ c.gateT=(c.gateT||0)+dt; if(c.gateT>120&&!(meetCur&&(meetCur.kits||[meetCur.c]).includes(c))&&!meetQ.some(m=>(m.kits||[m.c]).includes(c)))strayIn(c); } break; } /* waiting at the gate to be welcomed */\n"
    "      if(!wp){ pathDone(c); break; }")
# gate stays shut while a stray only waits outside it
rep("if(c.away>0||c.carried)continue; const p=c.g.position, dx=p.x, dz=p.z+h", "if(c.away>0||c.carried||c.gateWait)continue; const p=c.g.position, dx=p.x, dz=p.z+h")
# ---- welcome card closed: in they come ----
rep("function nextMeet(){\n  const m=meetQ.shift();", "let meetCur=null;\nfunction nextMeet(){\n  const m=meetQ.shift(); meetCur=m||null;")
rep("$('#mOk').onclick=()=>{ const q=meetQ.splice(0);", "$('#mOk').onclick=()=>{ if(meetCur)(meetCur.kits||[meetCur.c]).forEach(strayIn); const q=meetQ.splice(0);")
s = s.replace("window.__wm={", "window.__wm={arriveStray,meetQ,strayIn,nextMeet,holdWhy,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v250 applied')
