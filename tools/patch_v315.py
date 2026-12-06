"""v315: bonding (pair) lesson - the camera turns, easing in and out, to see the two cats side by side (never one behind the
other), and turns back afterwards. The ring gives a short pulse the moment the long-press is complete; the hand lifts 0.3 s
later, and glides over after a 0.3 s pause (was ~1.5 s and ~1 s)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- camera: side-on to the pair ----
rep("Object.assign(pl,{a,b,t:0,stage:'carry',want:cam.want,romp:false,lastDrop:W.stat.drops});",
    "Object.assign(pl,{a,b,t:0,stage:'carry',want:cam.want,romp:false,lastDrop:W.stat.drops,th0:cam.theta,thT:0,back:null});")
rep("  if(!pl.a){ pl.wait=(pl.wait||0)-dt;",
    "  if(!pl.a&&pl.back!=null){ if(camUser())pl.back=null; else { pl.thT+=dt; const e=angDiff(cam.theta,pl.back), r=1.1*Math.min(1,(pl.thT/1.5)**2); cam.theta+=e*Math.min(1,dt*r); if(Math.abs(e)<0.003)pl.back=null; } } /* turn back afterwards, easing in */\n"
    "  if(!pl.a){ pl.wait=(pl.wait||0)-dt;")
rep("  const mid=pa.clone().add(pb).multiplyScalar(0.5); if(!camUser()&&camFree())cam.target.lerp(new V3(mid.x,0.4,mid.z),Math.min(1,dt*2.5));",
    "  const mid=pa.clone().add(pb).multiplyScalar(0.5); if(!camUser()&&camFree())cam.target.lerp(new V3(mid.x,0.4,mid.z),Math.min(1,dt*2.5));\n"
    "  if(pl.stage==='carry'&&!held&&pl.th0!=null&&!camUser()&&camFree()){ const dx=pb.x-pa.x, dz=pb.z-pa.z; if(dx*dx+dz*dz>0.04){ /* look across the line between them: camera direction (sin t, cos t) perpendicular to it */\n"
    "      const t1=Math.atan2(-dz,dx), t2=t1+Math.PI, want=Math.abs(angDiff(pl.th0,t1))<Math.abs(angDiff(pl.th0,t2))?t1:t2; /* the side nearer the usual view */\n"
    "      pl.thT+=dt; const e=angDiff(cam.theta,want), r=1.1*Math.min(1,(pl.thT/1.5)**2); cam.theta+=e*Math.min(1,dt*r); } } /* starts slow, speeds up, settles */\n"
    "  if(camUser())pl.th0=null;")
rep("cam.want=Math.max(pl.want||0,LV().zoom*0.75); document.body.classList.remove('intro');",
    "cam.want=Math.max(pl.want||0,LV().zoom*0.75); document.body.classList.remove('intro'); pl.back=pl.th0; pl.thT=0;")

# ---- hand timing + ring pulse ----
rep("const cyc=pl.t%8; let x=sa.x,y=sa.y,sc=1;", "const cyc=pl.t%6.2; let x=sa.x,y=sa.y,sc=1;")
rep("if(gr){ const rp=cyc<0.3?0:cyc<1.8?(cyc-0.3)/1.5:cyc<7.3?1:0; gr.style.setProperty('--p',rp.toFixed(3)); gr.style.opacity=cyc<0.3||cyc>=7.3?0:1; }",
    "if(gr){ const rp=cyc<0.3?0:cyc<1.8?(cyc-0.3)/1.5:cyc<5.5?1:0; gr.style.setProperty('--p',rp.toFixed(3)); gr.style.opacity=cyc<0.3||cyc>=5.5?0:1;\n"
    "        const pu=cyc>=1.8&&cyc<2.15?Math.sin((cyc-1.8)/0.35*Math.PI):0; gr.style.transform=`scale(${1+0.35*pu})`; gr.style.filter=pu?`brightness(${1+0.5*pu}) drop-shadow(0 0 ${8*pu}px #ff7aa8)`:''; } /* a pulse: picked up! */")
rep("lift=ss(3.3,4.2)*(1-ss(6.9,7.3))*55, e=ss(5.1,6.9);", "lift=ss(2.1,3.0)*(1-ss(5.1,5.5))*55, e=ss(3.3,5.1);")
rep("      if(cyc<7.3){ sc=1-0.12*Math.min(1,cyc/0.3);", "      if(cyc<5.5){ sc=1-0.12*Math.min(1,cyc/0.3);")
rep("gh.style.opacity=cyc>7.5?Math.max(0,1-(cyc-7.5)/0.5)*0.9:0.9;", "gh.style.opacity=cyc>5.7?Math.max(0,1-(cyc-5.7)/0.5)*0.9:0.9;")
open(P, 'w', encoding='utf-8').write(s)
print('v315 applied')
