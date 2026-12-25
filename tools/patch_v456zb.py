import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("for(const q of people())put(q.g.position.x,q.g.position.z,0.22); return m; }","for(const q of people())if(q.rubBy!==c)put(q.g.position.x,q.g.position.z,0.22); return m; }")
rep("&&!(c.state==='boop'&&c.boopP===o)&&!(o.state==='perch'","&&!(o.state==='perch'")
rep("for(const q of catCircles(o))put(q[0],q[1],q[2]);\n","for(const q of catCircles(o))put(q[0],q[1],q[2]-(c.state==='boop'&&c.boopP===o?0.07:0));\n")
rep("'groom','flop','boop','itch','sleep','laser','chase'].includes(c.state)||c.state==='sleep'&&c.useItem","'groom','flop','boop','itch','sleep','laser','chase','stalk','play'].includes(c.state)||c.state==='sleep'&&c.useItem")
rep("if(c.jamN>=2){ const q=slipSpot(c);","if(c.jamN>=2&&c.state==='flop'&&!(S.cat===c&&P.mode==='stroke')&&!c.offer){ setState(c,'idle',rand(1,2)); c.jamN=0; } /* no room to roll over here */ else if(c.jamN>=2){ const q=slipSpot(c);")
rep("else if((c.noWay=(c.noWay||0)+1)>2){","else if((c.noWay=(c.noWay||0)+1)>1||deepAt(c,p.x,p.z)>0.15){")
rep("if(c.state!=='perch'&&c.g.parent===scene)for(const r of [0.8,1,1.25,1.6])","if(c.g.parent===scene)for(const r of [0.8,1,1.25,1.6,1.9])")
rep("  let v=1e9; for(const it of items){ const need=","  if(kind&&k<500&&W.cats.some(c=>!(c.away>0)&&!c.outside&&(kind==='shelter'?[-1.1,1.1].some(a=>[-1.1,1.1].some(b=>Math.hypot(c.g.position.x-x-a,c.g.position.z-z-b)<0.75)):Math.hypot(c.g.position.x-x,c.g.position.z-z)<solidR(kind)+0.6)))continue; /* never down on top of a cat */\n  let v=1e9; for(const it of items){ const need=")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
