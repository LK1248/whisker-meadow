"""v257: the new-kitten family picture always shows the cats clean: no dull coat, bed-head, leaves, twigs or fleas,
even if a parent is scruffy right now. The real cats keep their look."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("  for(const c of all){ pScene.add(c.g); c.g.visible=true; /* a parent at the fair is still in the family picture */ c.icon.visible=false; c.glow.material.opacity=0; }",
    "  for(const c of all){ pScene.add(c.g); c.g.visible=true; /* a parent at the fair is still in the family picture */ c.icon.visible=false; c.glow.material.opacity=0;\n"
    "    /* always clean in the picture */ if(c.coatMode==='dull')setCoat(c,''); if(c.scruff){ c.scruff.parts.forEach(m=>m.visible=false); c.scruff.bits.forEach(m=>m.visible=false); } if(c.fleaG)c.fleaG.forEach(m=>m.visible=false); }")
rep("c.icon.visible=v.iv; c.glow.material.opacity=v.go; c.g.visible=v.vis; c.bat=0; }\n  pCam.aspect=4/3; pCam.updateProjectionMatrix(); pRen.setSize(320,240,false);\n  return cv.toDataURL('image/png'); }catch(e){ return null; } }\n// ---- postcards",
    "c.icon.visible=v.iv; c.glow.material.opacity=v.go; c.g.visible=v.vis; c.bat=0;\n"
    "    if(c.coatMode==='dull')setCoat(c,'dull'); if(c.scruff){ const on=!!c.scruff.on; c.scruff.parts.forEach(m=>m.visible=on); c.scruff.bits.forEach(m=>m.visible=on); } if(c.fleaG)c.fleaG.forEach((m,i)=>m.visible=i<(c.fleas||0)); }\n"
    "  pCam.aspect=4/3; pCam.updateProjectionMatrix(); pRen.setSize(320,240,false);\n  return cv.toDataURL('image/png'); }catch(e){ return null; } }\n// ---- postcards")
open(P, 'w', encoding='utf-8').write(s)
print('v257 applied')
