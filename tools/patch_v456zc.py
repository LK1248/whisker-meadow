import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("put(q[0],q[1],q[2]-(c.state==='boop'&&c.boopP===o?0.07:0));\n","put(q[0],q[1],q[2]-(c.state==='boop'&&c.boopP===o?0.07:0));\n  for(const o of W.cats)if(o!==c&&o.landTo&&!(o.away>0)&&!(c.state==='boop'&&c.boopP===o))put(o.landTo.x,o.landTo.z,0.45*o.g.scale.x); /* someone is about to land there */\n")
rep("p.x+=dx/d*k; p.z+=dz/d*k; if(c.pinP){ c.pinP.x=p.x; c.pinP.z=p.z; } }\n","const d1=deepAt(c,p.x,p.z); p.x+=dx/d*k; p.z+=dz/d*k; if(deepAt(c,p.x,p.z)>Math.max(0.06,d1+0.03)){ p.x-=dx/d*k; p.z-=dz/d*k; c.unj=null; continue; } if(c.pinP){ c.pinP.x=p.x; c.pinP.z=p.z; } }\n")
rep("const pinned=c=>!c.carried&&(","const pinned=c=>!c.carried&&!c.landTo&&(")
rep("for(const it of items.slice())if(inPond(it.pos.x,it.pos.z,0.8)){","for(const c of W.cats){ const p=c.g.position; if(c.outside||c.leaving||c.carried||c.away>0||c.useItem||deepAt(c,p.x,p.z)<0.05)continue; const q=clearSpot(c,p.x,p.z); p.x=q.x; p.z=q.z; c.unj=null; } for(const it of items.slice())if(inPond(it.pos.x,it.pos.z,0.8)){")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
