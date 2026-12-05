"""v264: a cat's house icon (shown while a family is choosing) carries a small badge with the cat's type icon - the
same icon the family's wish uses - so players can match calm/playful/shy/cuddly/curious at a glance."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("  if(iconTex[kind])return iconTex[kind];\n",
    "  if(iconTex[kind])return iconTex[kind];\n"
    "  if(kind.startsWith('house:')){ /* house + the cat's type badge (the svg loads async, then the texture refreshes) */\n"
    "    const tr=kind.slice(6), base=iconTexture('house'), c=document.createElement('canvas'); c.width=c.height=128; const x=c.getContext('2d'); x.drawImage(base.image,0,0);\n"
    "    x.fillStyle='#fff'; x.strokeStyle='#e8d9c6'; x.lineWidth=3; x.beginPath(); x.arc(99,84,24,0,7); x.fill(); x.stroke();\n"
    "    const t=new THREE.CanvasTexture(c); iconTex[kind]=t; const im=new Image(); im.onload=()=>{ x.drawImage(im,99-17,84-17,34,34); t.needsUpdate=true; };\n"
    "    im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 24 24\" width=\"68\" height=\"68\">${TRAIT_SVG[tr]||''}</svg>`); return t; }\n")
rep("c.icon.material.map=iconTexture(kind);", "c.icon.material.map=iconTexture(kind==='house'&&TRAIT_SVG[c.trait]?'house:'+c.trait:kind);")
open(P, 'w', encoding='utf-8').write(s)
print('v264 applied')
