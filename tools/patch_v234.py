"""v234: a stray mama with kittens is welcomed in one card (a family picture of the mama and her kittens, all three
names, all three stat cards) instead of three cards a few seconds apart."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("meet(mama,'mama',null); kids.forEach(k=>meet(k,'withmama',[mama])); }",
    "meet(mama,'mama',[mama],[mama,...kids]); } /* one welcome for the whole family */")
rep("const kits=m.kits||[m.c]; $('#mName').textContent=kits.map(k=>k.name).join(' & ');",
    "const kits=m.kits||[m.c], nm=kits.map(k=>k.name); $('#mName').textContent=nm.length>2?nm.slice(0,-1).join(', ')+' & '+nm[nm.length-1]:nm.join(' & ');")
rep("im=m.origin==='born'?famPhoto(m.parents.filter(p=>p.g.parent),kits):boxPhoto(m.c); $('#meet').classList.toggle('box',m.origin!=='born');",
    "fam=m.origin==='born'||m.origin==='mama', im=m.origin==='born'?famPhoto(m.parents.filter(p=>p.g.parent),kits):m.origin==='mama'?famPhoto([m.c],kits.filter(k=>k!==m.c)):boxPhoto(m.c); $('#meet').classList.toggle('box',!fam);")
rep("`${gate}<span>Found at the gate</span>`)+`<span>\\u00b7 ${coatName(m.c.coat)}${m.c.age<1?' kitten':''} \\u00b7 ${m.c.trait}</span>`;",
    "`${gate}<span>Found at the gate</span>`)+(m.origin==='mama'?'':`<span>\\u00b7 ${coatName(m.c.coat)}${m.c.age<1?' kitten':''} \\u00b7 ${m.c.trait}</span>`);")
rep("$('#mRoster').innerHTML=", "$('#mRoster').classList.toggle('many',kits.length>=3); $('#mRoster').innerHTML=")
rep("#meet .roster{grid-template-columns:repeat(auto-fit,minmax(150px,220px));justify-content:center}",
    "#meet .roster{grid-template-columns:repeat(auto-fit,minmax(150px,220px));justify-content:center}#meet .roster.many{grid-template-columns:repeat(3,minmax(0,150px))}#meet .roster.many .rc small{display:none}")
open(P, 'w', encoding='utf-8').write(s)
print('v234 applied')
