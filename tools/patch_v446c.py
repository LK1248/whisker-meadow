# v446: scratch a little further from the gym's fat pad; walking targets are never under a platform
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("(n.kind==='trunk'?0.18*n.k-0.19:0)", "(n.kind==='trunk'?0.18*n.k-0.19:n.kind==='gym'?0.09:0)")
rep(" c.target.set(tx,0,tz); setState(c,'walk',12); c.after=after;", """ if(after!=='perch'&&after!=='scratch')for(let k=0;k<2;k++)for(const it of items){ if(it.kind!=='tree'&&it.kind!=='gym')continue; for(const q of partsOf(it)){ const dx=tx-q[0], dz=tz-q[1], d=Math.hypot(dx,dz)||0.01, m=q[2]+0.6*c.g.scale.x; if(d<m){ tx=clampX(q[0]+dx/d*m,0.4); tz=clampZ(q[1]+dz/d*m,0.4); } } } /* not under a platform */
  c.target.set(tx,0,tz); setState(c,'walk',12); c.after=after;""")
rep("window.__wm={", "window.__wm={goTo,partsOf,showReady,enterShow,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
