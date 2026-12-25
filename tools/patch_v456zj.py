import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("c.relT=W.time+0.25; const q","c.relT=W.time+((c.relN=(c.relN||0)+1)>1?0.9:0.3); if(c.relN>1)c.relN=0; const q")
# a slip that got nowhere: hop out instead
rep("const q=slipSpot(c); if(q){ c.unj=q;","const q=W.time-(c.slipT||-9)<1.2?null:slipSpot(c); if(q){ c.slipT=W.time; c.unj=q;")
rep("else if((c.noWay=(c.noWay||0)+1)>1||deepAt","else if(W.time-(c.slipT||-9)<1.2||(c.noWay=(c.noWay||0)+1)>1||deepAt")
rep("else c.vtOff=W.time+0.1;","else if(!['laser','chase','stalk'].includes(c.state))c.vtOff=W.time+0.1;")
# no room to curl up here
rep("c.heading=bh; } return; }","c.heading=bh; if(bd>0.09){ setState(c,'idle',rand(1,2)); return; } } return; }")
i=s.index("for(const c of W.cats){ const p=c.g.position; if(c.outside||c.leaving||c.carried||c.away>0||c.useItem||deepAt"); j=s.index("c.unj=null; } ",i)+len("c.unj=null; } ")
loop=s[i:j].strip(); s=s[:i]+s[j:]
rep("it.pos.copy(q); } for(let i=0;i<2;i++)makeButterfly();","it.pos.copy(q); } freeCats(); for(let i=0;i<2;i++)makeButterfly();")
rep("function expand(){","/* anybody the new scenery or furniture came down on steps aside */\nfunction freeCats(){ "+loop+" }\nfunction expand(){")
rep("if(d<1&&(out?!R.jOut:","if(d<1&&!W.cats.some(o=>o!==c&&!(o.away>0)&&!o.carried&&(Math.hypot(o.g.position.x-R.jo.x,o.g.position.z-R.jo.z)<1.1||Math.hypot(o.g.position.x-R.jump.x,o.g.position.z-R.jump.z)<0.9))&&(out?!R.jOut:")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
