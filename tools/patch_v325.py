"""v325: when a family is picking, house icons over cats of the type they hope for get a gold badge, are a bit bigger and
pulse; other ready cats keep a plain badge, a little dimmer (they can still be chosen - a very loving cat may win them over).
Toggle text: 'Looking for a home'."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep('"Can find a home": ["יכול למצוא בית", "Peut être adopté", "Может найти дом", "Può trovare casa", "입양 갈 수 있어요", "里親を探せる"]',
    '"Looking for a home": ["מחפש בית", "Cherche une famille", "Ищет дом", "Cerca casa", "가족을 찾고 있어요", "里親募集中"]')
rep("c.forever?'Forever home here':'Can find a home'", "c.forever?'Forever home here':'Looking for a home'")

# icon: gold badge for a wished-for type
rep("    const tr=kind.slice(6), base=iconTexture('house'), c=document.createElement('canvas'); c.width=c.height=128; const x=c.getContext('2d'); x.drawImage(base.image,0,0);\n"
    "    x.fillStyle='#fff'; x.strokeStyle='#e8d9c6'; x.lineWidth=3; x.beginPath(); x.arc(99,84,24,0,7); x.fill(); x.stroke();",
    "    const [tr,mt]=kind.slice(6).split(':'), base=iconTexture('house'), c=document.createElement('canvas'); c.width=c.height=128; const x=c.getContext('2d'); x.drawImage(base.image,0,0);\n"
    "    x.fillStyle=mt?'#ffe58a':'#fff'; x.strokeStyle=mt?'#f0a81e':'#e8d9c6'; x.lineWidth=mt?6:3; x.beginPath(); x.arc(99,84,mt?25:24,0,7); x.fill(); x.stroke(); /* gold: the type the family hopes for */")
rep("c.icon.material.map=iconTexture(kind==='house'&&TRAIT_SVG[c.trait]?'house:'+c.trait:kind);",
    "c.icon.material.map=iconTexture(kind==='house'&&TRAIT_SVG[c.trait]?'house:'+c.trait+(famWish(c)?':m':''):kind);")
rep("function dist2(a,b){", "function famWish(c){ const f=W.family; return !!(f&&f.want&&W.homes.length&&c.trait===f.want); } /* the type this family hopes for */\nfunction dist2(a,b){")
# bigger + pulsing for matches, dimmer otherwise, while picking
rep("c.icon.scale.setScalar(0.42*far*(c.iconKind==='house'?1.25:1)); }",
    "c.icon.scale.setScalar(0.42*far*(c.iconKind==='house'?(W.pickHome&&famWish(c)?1.45:1.25):1)); }")
rep("if(c.iconKind==='house'&&c.icon.visible){ c.iconT=0.5; c.icon.material.opacity=0.75+0.25*Math.cos(W.time*Math.PI*2/0.8); } }",
    "if(c.iconKind==='house'&&c.icon.visible){ c.iconT=0.5; c.icon.material.opacity=famWish(c)||!W.homes.length?0.75+0.25*Math.cos(W.time*Math.PI*2/0.8):0.7; } }")
open(P, 'w', encoding='utf-8').write(s)
print('v325 applied')
