"""v379g: playful hops go over the cushion and the litter box (big enough to see from afar), not the small balls"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep("(o[5]==='bed'||o[5]==='ball')","(o[5]==='bed'||o[5]==='litter')")
rep("a cushion or a ball in the way","a cushion or the litter box in the way")
rep("const r=itemR(it)||(it.kind==='ball'?0.2:0); if(!r)continue; /* the small ball too: something to hop over */","const r=itemR(it); if(!r||(it.kind==='ball'&&it.tier===1))continue;")
open(p,'w',encoding='utf-8').write(s); print('patched v379g')
