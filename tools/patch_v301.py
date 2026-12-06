"""v301: boop card - the hand comes from in front of the cat, the fingertip stops at the nose instead of sinking in, and it
bounces back the instant it touches. The player's first real boop pops a floating 'Boop!'."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("  const touch=2.45, near=dSeg(ph,1.55,touch)*(1-dSeg(ph,touch+0.25,3.45)), h=D.h; h.visible=ph>1.45&&ph<3.6;\n"
    "  const nose=k.head.position.clone().add(new THREE.Vector3(0,-0.07,0.25)), dir=new THREE.Vector3(0.96,0.1,0.26).normalize(); /* in from the side, so the pointing finger shows */\n"
    "  const tip=0.27, pos=nose.clone().addScaledVector(dir,tip+0.5*(1-near)); pos.y+=0.12*(1-near);\n",
    "  const touch=2.45, h=D.h; h.visible=ph>1.45&&ph<3.6;\n"
    "  const nose=k.head.position.clone().add(new THREE.Vector3(...BD_NOSE)), dir=new THREE.Vector3(...BD_DIR).normalize(); /* from in front of the cat, a little to the side so the finger shows */\n"
    "  const ap=clamp((ph-1.55)/(touch-1.55),0,1), hit0=ph-touch; /* speeds up into the nose, then jumps back the instant it touches */\n"
    "  const off=hit0<0?0.5*Math.cos(ap*Math.PI/2):hit0<0.16?0.1*(1-(1-hit0/0.16)*(1-hit0/0.16)):hit0<0.75?0.1:0.1+0.4*dSeg(ph,touch+0.75,3.45);\n"
    "  const pos=nose.clone().addScaledVector(dir,BD_TIP+off); pos.y+=0.24*Math.max(0,off-0.1);\n")
rep("const BD_PER=4.6;", "const BD_PER=4.6; let BD_DIR=[-0.66,0.05,0.75], BD_TIP=0.31, BD_NOSE=[0,-0.035,0.268];")

# ---- the first real boop: a floating 'Boop!' ----
rep("function blinkBack(c){ c.blinkBackT=0;",
    "function blinkBack(c){ if(!W.stat.blinkBack){ const s=toScreen(headOf(c).clone().add(new V3(0,0.3,0))); if(s.ok)floatAt(s.x,s.y,'Boop!','boop'); }\n  c.blinkBackT=0;")
rep(".bigSlow svg{", ".float.boop{font-size:40px;color:#e0507a}\n.bigSlow svg{")
rep('"Slower": [', '"Boop!": ["בופ!", "Boop !", "Буп!", "Boop!", "콕!", "ちょん！"],\n"Slower": [')
s = s.replace("window.__wm={", "window.__wm={demoScene,setBD:(d,t,n)=>{ BD_DIR=d; BD_TIP=t; if(n)BD_NOSE=n; },blinkBack,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v301 applied')
