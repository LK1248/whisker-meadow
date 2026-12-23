# v434: cats also scratch the trunks of real trees inside the fence (third meadow and up)
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("W.decoObst=[]; if(k<=0)return;", "W.decoObst=[]; W.trunkIts=[]; if(k<=0)return;")
rep("grp.add(t); W.decoObst.push([x,z,0.3,'big',0]);", "grp.add(t); W.decoObst.push([x,z,0.3,'big',0]); W.trunkIts.push({kind:'trunk',pos:new V3(x,0,z),k:t.scale.x,occupant:null});")
rep("function scrRoom(it){ return ", "function scrRoom(it){ return it.kind==='trunk'?1.3*it.k:")
rep("const n=nearest(items.filter(i=>(i.kind==='tree'||i.kind==='gym')&&!i.occupant),c); if(n&&dist2(n.pos,p)<8){ const q=scrPole(n,p), off=0.3+0.26*c.g.scale.x;",
    "const n=pick([...items.filter(i=>i.kind==='tree'||i.kind==='gym'),...(W.trunkIts||[])].filter(i=>!i.occupant&&dist2(i.pos,p)<8)); if(n){ const q=scrPole(n,p), off=0.3+0.26*c.g.scale.x+(n.kind==='trunk'?0.18*n.k-0.19:0);")
rep("if(a==='scratch'&&it&&items.includes(it)&&!it.occupant){", "if(a==='scratch'&&it&&(it.kind==='trunk'||items.includes(it))&&!it.occupant){")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
