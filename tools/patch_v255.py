"""v255: a secret badge for the owl Easter egg. It sits in the badge grid as a '???' mystery until the first boop,
so it doesn't give the secret away; then it counts boops (1 / 5 / 15)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function boopOwl(o){ if(o.fly||o.flyT>0)return; o.boops++;", "function boopOwl(o){ if(o.fly||o.flyT>0)return; o.boops++; W.stat.owlBoops=(W.stat.owlBoops||0)+1; updateAch();")
rep("['kittenlove','Kitten Love','Two unrelated kittens became friends',()=>W.stat.kittenLove||0,[1,1,1]]];",
    "['kittenlove','Kitten Love','Two unrelated kittens became friends',()=>W.stat.kittenLove||0,[1,1,1]],\n  ['owls','Hoo Goes There?','Owls booped',()=>W.stat.owlBoops||0,[1,5,15]]];\nconst ACH_SECRET=new Set(['owls']); // a mystery badge until earned")
rep("ACH.map(([id,n,d,f,th])=>{ const t=W.achT[id]||0, v=f(), nx=th[t]; return `",
    "ACH.map(([id,n,d,f,th])=>{ const t=W.achT[id]||0, v=f(), nx=th[t]; if(!t&&ACH_SECRET.has(id))return `<div class=\"badge-i\"><div class=\"medal\">${CATF}</div><div><b>???</b><span>A little secret</span></div></div>`; return `")
open(P, 'w', encoding='utf-8').write(s)
print('v255 applied')
