"""v249: the family heart photo shows both parents even if one is away at the fair (away cats are hidden, the photo now shows them)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("stT:c.stT,sit:c.sit,iv:c.icon.visible,go:c.glow.material.opacity}));\n  for(const c of all){ pScene.add(c.g); c.icon.visible=false;",
    "stT:c.stT,sit:c.sit,iv:c.icon.visible,go:c.glow.material.opacity,vis:c.g.visible}));\n  for(const c of all){ pScene.add(c.g); c.g.visible=true; /* a parent at the fair is still in the family picture */ c.icon.visible=false;")
rep("c.icon.visible=v.iv; c.glow.material.opacity=v.go; c.bat=0; }\n  pCam.aspect=4/3; pCam.updateProjectionMatrix(); pRen.setSize(320,240,false);\n  return cv.toDataURL('image/png'); }catch(e){ return null; } }\n// ---- postcards",
    "c.icon.visible=v.iv; c.glow.material.opacity=v.go; c.g.visible=v.vis; c.bat=0; }\n  pCam.aspect=4/3; pCam.updateProjectionMatrix(); pRen.setSize(320,240,false);\n  return cv.toDataURL('image/png'); }catch(e){ return null; } }\n// ---- postcards")
s = s.replace("window.__wm={", "window.__wm={famPhoto,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v249 applied')
