"""v292: smoother big meadows.
- The sun's shadow area follows the camera when zoomed in instead of always covering the whole meadow.
- A quality governor: if frames keep taking longer than ~20 ms, it first redraws shadows every other frame at normal (not high-DPI) resolution, then uses a
  smaller shadow map, then lowers resolution a bit more. It steps back up when there's plenty of headroom."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- sun follows the view when zoomed in ----
rep("sun.position.set(Math.cos(a)*12,9+Math.max(0,Math.sin(a))*8,7);", "SUN_OFF.set(Math.cos(a)*12,9+Math.max(0,Math.sin(a))*8,7);")
rep("scene.add(sun); scene.add(sun.target);",
    "scene.add(sun); scene.add(sun.target); const SUN_OFF=new V3(9,16,7), SH_C=new V3(); let SH_H=0;")
rep("function setShadowBounds(){ const h=ext()+6, sc=sun.shadow.camera;",
    "function setShadowBounds(hh){ const h=hh||ext()+6, sc=sun.shadow.camera; SH_H=h;")
rep("sunAz=Math.atan2(sun.position.x,sun.position.z);", "sunAz=Math.atan2(SUN_OFF.x,SUN_OFF.z);")
rep("  updateCamera(dt); renderer.render(scene,camera);\n}",
    "  updateCamera(dt); shadowFollow(); perfGov(now); if(GOV.lv>0&&(GOV.f=(GOV.f||0)+1)%2===0)renderer.shadowMap.needsUpdate=true; renderer.render(scene,camera);\n}\n"
    "function shadowFollow(){ const full=ext()+6, h=Math.min(full,Math.ceil((cam.dist*2.5+10)/4)*4); /* covers what's on screen, in 4 m steps */\n"
    "  let x=0, z=0; if(h<full){ x=Math.round(cam.target.x/2)*2; z=Math.round(cam.target.z/2)*2; } /* re-centre in 2 m steps so edges don't shimmer */\n"
    "  if(h!==SH_H)setShadowBounds(h); SH_C.set(x,0,z); sun.target.position.copy(SH_C); sun.position.copy(SUN_OFF).add(SH_C); }\n"
    "/* quality governor: slow frames -> lower resolution, then a smaller shadow map; steps back up with headroom */\n"
    "const GOV={ema:16.7,lv:0,slowT:0,fastT:0,last:0,base:Math.min(window.devicePixelRatio||1,2)};\n"
    "function govApply(){ const pr=[GOV.base,Math.min(GOV.base,1),Math.min(GOV.base,1),Math.min(GOV.base,0.8)][GOV.lv], sm=GOV.lv>=2?1024:2048; renderer.shadowMap.autoUpdate=GOV.lv===0; renderer.shadowMap.needsUpdate=true; /* level 1+: shadows every other frame */\n"
    "  if(renderer.getPixelRatio()!==pr){ renderer.setPixelRatio(pr); resize(); }\n"
    "  if(sun.shadow.mapSize.x!==sm){ sun.shadow.mapSize.set(sm,sm); if(sun.shadow.map){ sun.shadow.map.dispose(); sun.shadow.map=null; } } rec('perf','quality '+GOV.lv+' ema '+GOV.ema.toFixed(1)); }\n"
    "function perfGov(now){ const d=now-GOV.last; GOV.last=now; if(!(d>0)||d>100||document.hidden||!W.started)return; GOV.ema+=(d-GOV.ema)*0.05;\n"
    "  if(GOV.ema>20){ GOV.slowT+=d; GOV.fastT=0; if(GOV.slowT>1500&&GOV.lv<3){ GOV.lv++; GOV.slowT=0; GOV.ema=16.7; govApply(); } }\n"
    "  else { GOV.slowT=Math.max(0,GOV.slowT-d); if(GOV.ema<11&&GOV.lv>0){ GOV.fastT+=d; if(GOV.fastT>8000){ GOV.lv--; GOV.fastT=0; govApply(); } } else GOV.fastT=0; } }")
s = s.replace("window.__wm={", "window.__wm={GOV,govApply,sun,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v292 applied')
