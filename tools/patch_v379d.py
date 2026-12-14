"""v379d: a cat on its way home takes three goodbye pats, then keeps walking (no carrying it back); new badge Long Goodbyes"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep("  let hit=pickAt(e); if(!(hit&&(hit.cat||(hit.item&&hit.item.kind!=='shelter')))&&(W.tool==='hand'||W.tool==='brush')){ const nc=nearCat(e,e.pointerType!=='mouse'); if(nc)hit=nc; }",
"""  let hit=pickAt(e); if(!(hit&&(hit.cat||(hit.item&&hit.item.kind!=='shelter')))&&(W.tool==='hand'||W.tool==='brush')){ const nc=nearCat(e,e.pointerType!=='mouse'); if(nc)hit=nc; }
  if(hit&&hit.cat&&hit.cat.leaving){ const c=hit.cat; c.byeN=(c.byeN||0)+1; if(c.byeN<=6)W.stat.byePats=(W.stat.byePats||0)+1; /* going home: a few goodbye pats, but it keeps walking */
    if(c.byeN<=3){ spawnFx('h',c.g.position.clone().setY(0.9*c.g.scale.x+0.2),c.byeN,0.35); showIcon(c,'purr',1); if(c.byeN===1)Snd.chirp(); } rec('bye','pat '+c.name+' '+c.byeN); P.mode='none'; return; }""")
rep("for(const k of f.cats){ if(!W.cats.includes(k))continue; if(!f.walking&&!['bye','path'].includes(k.state)){",
    "for(const k of f.cats){ if(!W.cats.includes(k))continue; if(k.carried&&P.cat===k)dropCat(k); if(!f.walking&&!['bye','path'].includes(k.state)){")
rep("['herd','Herding Cats','Cats led together with the laser',()=>W.stat.herd||0,[3,6,10]]",
    "['herd','Herding Cats','Cats led together with the laser',()=>W.stat.herd||0,[3,6,10]],['byes','Long Goodbyes','Goodbye pats for cats going home',()=>W.stat.byePats||0,[6,24,60]]")
open(p,'w',encoding='utf-8').write(s); print('patched v379d')
