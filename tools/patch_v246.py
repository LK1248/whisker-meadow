"""v246: two new badges, both earned in one go at the top (gold) tier.
- All Gone: every cat in the sanctuary is away at the fair at the same time (at least 3 cats).
- Kitten Love: two kittens who aren't related (not siblings, not parent and kitten) become bonded (bond 60+)
  while both are still kittens; usually a kitten here and a kitten who arrived as a stray."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("['album','Photo Album','Everyday moments caught on camera',()=>SNAPS.length,[3,7,11]]];",
    "['album','Photo Album','Everyday moments caught on camera',()=>SNAPS.length,[3,7,11]],\n"
    "  ['allgone','All Gone','Every cat at the fair at once',()=>W.stat.allGone||0,[1,1,1]],['kittenlove','Kitten Love','Two unrelated kittens became friends',()=>W.stat.kittenLove||0,[1,1,1]]];")
rep("function updateAch(){",
    "function achWatch(){ const cs=W.cats.filter(c=>!c.leaving);\n"
    "  if(!W.stat.allGone&&cs.length>=3&&cs.every(c=>c.away>0)){ W.stat.allGone=1; rec('ach','all gone'); }\n"
    "  if(!W.stat.kittenLove){ const ks=cs.filter(c=>c.age<1&&c.away<=0);\n"
    "    for(let i=0;i<ks.length&&!W.stat.kittenLove;i++)for(let j=i+1;j<ks.length;j++){ const a=ks[i], b=ks[j]; if(related(a,b)||(a.mother!=null&&a.mother===b.mother)||a.mother===b.id||b.mother===a.id)continue;\n"
    "      if(getBond(a,b)>=60){ W.stat.kittenLove=1; rec('ach',`kitten love ${a.name}+${b.name}`); spawnFx('h',a.g.position.clone().lerp(b.g.position,0.5).setY(0.9),6,0.5,0.4); break; } } } }\n"
    "function updateAch(){")
rep("extraT=1; checkCollection();", "extraT=1; checkCollection(); achWatch();")
open(P, 'w', encoding='utf-8').write(s)
s = s.replace("window.__wm={", "window.__wm={updateAch,addBond,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v246 applied')
