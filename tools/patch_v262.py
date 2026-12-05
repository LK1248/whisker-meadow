"""v262: more breeds among the special arrivals (meadow 3 and up)
- Turkish Angora: pure white, fluffy tail, one blue eye and one yellow eye (odd eyes can pass to kittens).
- Russian Blue: slim blue-grey, green eyes, tall ears.
- Abyssinian: ruddy ticked coat, big ears, long legs, gold-green eyes.
- British Shorthair: round, chunky and plush blue-grey with copper eyes and small ears.
- Norwegian Forest Cat: big brown tabby with a ruff, ear tufts and a very bushy tail.
- Egyptian Mau: silver with dark spots, green eyes.
- The Scottish Fold no longer arrives as a new stray (cats you already have stay)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("fold:{body:0xa3abb6,belly:0xe0e4ea,stripe:0x6e7782,rare:1}};",
    "fold:{body:0xa3abb6,belly:0xe0e4ea,stripe:0x6e7782,rare:1},\n"
    "  angora:{body:0xfbf9f5,belly:0xffffff,stripe:0xece6dc,rare:1},russianblue:{body:0x8592a3,belly:0xa9b3c1,stripe:0x707d8f,rare:1},abyssinian:{body:0xc8834a,belly:0xeac29a,stripe:0x8e5730,rare:1},\n"
    "  british:{body:0x939eac,belly:0xb9c1cc,stripe:0x7d8896,rare:1},norwegian:{body:0x9a7656,belly:0xeee2d0,stripe:0x4a3524,rare:1},mau:{body:0xa7abaf,belly:0xd6d9dc,stripe:0x4b4744,rare:1}};")
rep("  fold:{name:'Scottish Fold',pattern:'solid',eye:0xe08a2a,len:0.94,leg:0.92,size:1.0,ear:0.75,fold:1,round:1.12}};",
    "  fold:{name:'Scottish Fold',pattern:'solid',eye:0xe08a2a,len:0.94,leg:0.92,size:1.0,ear:0.75,fold:1,round:1.12,noArrive:1},\n"
    "  angora:{name:'Turkish Angora',pattern:'solid',eye:0x5fb8f2,eye2:0xf2c232,len:1.08,leg:1.04,size:0.98,ear:1.15,bushy:1.45},\n"
    "  russianblue:{name:'Russian Blue',pattern:'solid',eye:0x6fcf5a,len:1.08,leg:1.1,size:0.97,ear:1.2},\n"
    "  abyssinian:{name:'Abyssinian',pattern:'solid',eye:0xc9b13a,len:1.1,leg:1.16,size:0.96,ear:1.4},\n"
    "  british:{name:'British Shorthair',pattern:'solid',eye:0xe8932a,len:0.98,leg:0.92,size:1.12,ear:0.82,round:1.15},\n"
    "  norwegian:{name:'Norwegian Forest Cat',pattern:'tabby',eye:0x8fd14f,len:1.1,leg:1.05,size:1.18,ear:1.1,ruff:1,tufts:1,bushy:1.7},\n"
    "  mau:{name:'Egyptian Mau',pattern:'solid',eye:0x8fd14f,len:1.08,leg:1.12,size:0.98,ear:1.15,spots:16}};")
rep("function exoticCoat(){ const owned=new Set(W.cats.map(c=>c.coat.base)), all=Object.keys(BREEDS), pool=all.filter(b=>!owned.has(b)); const b=pick(pool.length?pool:all); return {base:b,pattern:BREEDS[b].pattern,eye:BREEDS[b].eye}; }",
    "function exoticCoat(){ const owned=new Set(W.cats.map(c=>c.coat.base)), all=Object.keys(BREEDS).filter(b=>!BREEDS[b].noArrive), pool=all.filter(b=>!owned.has(b)); const b=pick(pool.length?pool:all), B=BREEDS[b]; return B.eye2?{base:b,pattern:B.pattern,eye:B.eye,eye2:B.eye2}:{base:b,pattern:B.pattern,eye:B.eye}; }")
# odd eyes: the cat's left eye uses eye2
rep("    add(e,G.sph,cat.coat.eye,[0,0,0],[0.062,0.074,0.035],'head');",
    "    add(e,G.sph,sx<0&&cat.coat.eye2?cat.coat.eye2:cat.coat.eye,[0,0,0],[0.062,0.074,0.035],'head');")
rep("  if(Math.random()<0.15)pattern=pick(PATTERNS); if(Math.random()<0.1)eye=pick(EYES); if(base==='jet'&&Math.random()<0.5)pattern='solid'; return fixCoat({base,pattern,eye}); }",
    "  if(Math.random()<0.15)pattern=pick(PATTERNS); if(Math.random()<0.1)eye=pick(EYES); if(base==='jet'&&Math.random()<0.5)pattern='solid';\n"
    "  const odd=[x,y].find(p=>p.eye2), k=fixCoat({base,pattern,eye}); if(odd&&Math.random()<0.4&&['white','angora'].includes(k.base)){ k.eye=odd.eye; k.eye2=odd.eye2; } /* odd eyes run in white cats */ return k; }")
open(P, 'w', encoding='utf-8').write(s)
print('v262 applied')
