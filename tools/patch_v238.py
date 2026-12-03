"""v238: a true black cat ('jet': all-black, gold or green eyes, always solid) joins the pool of strays and kittens.
The starting cats are unchanged (Pepper stays a black tuxedo). A solid 'black' coat now becomes jet."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("mainecoon:{body:0x8c6a4c,", "jet:{body:0x1f1c1f,belly:0x282427,stripe:0x141214},mainecoon:{body:0x8c6a4c,")
rep("orange:'Ginger',black:'Black',", "orange:'Ginger',black:'Black',jet:'Black',")
rep("function randomCoat(){ let base=Math.random()<0.05?pick(['lilac','golden']):pick(['orange','black','grey','cream','white']); let pattern=pick(PATTERNS); if(base==='white'&&pattern!=='calico')pattern='solid'; return {base,pattern,eye:pick(EYES)}; }",
    "// a true black cat (jet) is always solid with gold or green eyes; a solid 'black' becomes jet, a patterned jet becomes 'black'\n"
    "function fixCoat(c){ if(c.base==='white'&&c.pattern!=='calico')c.pattern='solid'; if(c.base==='black'&&c.pattern==='solid')c.base='jet'; if(c.base==='jet'&&c.pattern!=='solid')c.base='black'; if(c.base==='jet'&&c.eye===0x6ec3f0)c.eye=pick([0xf2b632,0x8fd14f,0xd9a441]); return c; }\n"
    "function randomCoat(){ let base=Math.random()<0.05?pick(['lilac','golden']):pick(['orange','black','grey','cream','white','jet']); let pattern=base==='jet'?'solid':pick(PATTERNS); return fixCoat({base,pattern,eye:pick(EYES)}); }")
rep("if(Math.random()<0.15)base=pick(['orange','black','grey','cream','white']);", "if(Math.random()<0.15)base=pick(['orange','black','grey','cream','white','jet']);")
rep("if(Math.random()<0.1)eye=pick(EYES); if(base==='white'&&pattern!=='calico')pattern='solid'; return {base,pattern,eye}; }",
    "if(Math.random()<0.1)eye=pick(EYES); if(base==='jet'&&Math.random()<0.5)pattern='solid'; return fixCoat({base,pattern,eye}); }")
rep("c.coat.base==='black'?FLEA_M2:FLEA_M", "(c.coat.base==='black'||c.coat.base==='jet')?FLEA_M2:FLEA_M")
open(P, 'w', encoding='utf-8').write(s)
print('v238 applied')
