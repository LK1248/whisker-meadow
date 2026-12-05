"""v266: cats on a set path (to the gate for an adoption, to a family, back home...) that get stuck vault over the
obstacle: if a cat has barely moved for 0.8 s while it still has somewhere to go, it hops up and over. While vaulting
it passes over items, cat trees, other cats and helpers (never ponds). It can vault again after a short rest, and the
old re-plan still runs if vaulting doesn't free it."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("      if(!wp){ pathDone(c); break; }\n      if(c.plan){",
    "      if(!wp){ pathDone(c); break; }\n"
    "      { c.vaultT=(c.vaultT||0)+dt; c.vaultCD=Math.max(0,(c.vaultCD||0)-dt); if(c.vaultT>0.8){ const moved=c.vaultP?Math.hypot(c.vaultP.x-c.g.position.x,c.vaultP.z-c.g.position.z):1;\n"
    "          if(moved<0.12&&c.hopT<=0&&c.vaultCD<=0&&Math.hypot(wp.x-c.g.position.x,wp.z-c.g.position.z)>0.3){ hop(c,0.55,0.7); c.leap=true; c.vault=true; c.vaultCD=1.6; rec('vault',c.name); } /* stuck: jump over it */\n"
    "          c.vaultP=c.g.position.clone(); c.vaultT=0; } }\n"
    "      if(c.plan){")
# while vaulting, pass over everything but ponds
rep("      for(const it of items){ if(c.afterData===it||c.useItem===it||(air(c)&&it.kind!=='tree'&&it.kind!=='shelter'))continue;",
    "      if(c.vault&&!(c.hopT>0))c.vault=false;\n"
    "      for(const it of items){ if(c.afterData===it||c.useItem===it||(air(c)&&((it.kind!=='tree'&&it.kind!=='shelter')||c.vault)))continue;")
rep("      for(const hp of helpers){ const hpp=hp.g.position; for(const cc of catCircles(c)){",
    "      for(const hp of helpers){ if(c.vault)break; const hpp=hp.g.position; for(const cc of catCircles(c)){")
open(P, 'w', encoding='utf-8').write(s)
print('v266 applied')
