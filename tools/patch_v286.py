"""v286: no leaping into ponds.
A stuck cat's leap now checks its whole flight line: if any of it would cross or land in a pond (or leave the
meadow), the cat doesn't leap - it works out a new way around instead."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("  const tall=!!best&&['tree','gym','shelter'].includes(best.it.kind), dist=Math.min(best?clamp(best.t+best.r+0.45,0.6,3):0.9,L+0.5), dur=tall?1.1:0.75;\n",
    "  const tall=!!best&&['tree','gym','shelter'].includes(best.it.kind), dist=Math.min(best?clamp(best.t+best.r+0.45,0.6,3):0.9,L+0.5), dur=tall?1.1:0.75;\n"
    "  for(let k=1;k<=8;k++){ const x=p.x+ux*dist*k/8, z=p.z+uz*dist*k/8; if(inPond(x,z,0.3)||!inB(x,z,0.2)){ c.vaultCD=1.6; if(c.goal&&c.state==='path')c.path=planTo(c,c.goal.x,c.goal.z); rec('vault',c.name+' no: pond'); return; } } /* never into or over a pond */\n")
open(P, 'w', encoding='utf-8').write(s)
print('v286 applied')
