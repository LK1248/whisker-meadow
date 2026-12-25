import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("(kiss?0.88:1)+(fixed(a)||fixed(b)?0.04:0)","(kiss?0.95:1)+(fixed(a)||fixed(b)||a.state==='pet'||b.state==='pet'?0.04:0)")
rep("heavy=c=>c.gateWait","heavy=c=>c.landTo?0.05:c.gateWait")
rep("c.landHi=!!near&&!lowCeil(p); c.landTo=","c.landLo=[0,0.35,0.7,1].some(k=>lowCeil({x:p.x+(q.x-p.x)*k,z:p.z+(q.z-p.z)*k})); c.landHi=!!near&&!c.landLo; c.landTo=")
rep("hop(c,near?0.75:0.15,c.landD+0.08);","hop(c,c.landLo?0.1:near?0.75:0.15,c.landD+0.08);")
rep("c.landFrom.y*(1-c.landK*(c.landHi?c.landK*c.landK:1))","c.landFrom.y*(1-(c.landHi?c.landK**3:Math.min(1,c.landK*1.9)))")
# a boop partner and the thing a cat is busy with don't count as being stuck
rep("for(const o of W.cats)if(o!==c&&!(o.away>0)&&!o.carried&&o.g.visible&&Math.hypot(o.g.position.x-x,o.g.position.z-z)<2.4)for(const q of catCircles(o))put","for(const o of W.cats)if(o!==c&&!(o.away>0)&&!o.carried&&o.g.visible&&!(c.state==='boop'&&c.boopP===o)&&!(o.state==='perch'&&o.g.position.y>0.5)&&Math.hypot(o.g.position.x-x,o.g.position.z-z)<2.4)for(const q of catCircles(o))put")
rep("it.kind==='ball'&&it.tier===1||it.kind==='nip')continue; if(PARTS[it.kind])for","it.kind==='ball'&&it.tier===1||it.kind==='nip'||c.useItem===it||c.afterData===it&&c.after)continue; if(PARTS[it.kind])for")
a=s.index("  if(busy||jamBusy)for(const c of cs){ if(c.jamT!==W.time"); b=s.index("  for(const c of cs)if(c.unj){",a)
s=s[:a]+"""  for(const c of cs){ if((c.jamC=(c.jamC||0)+1)<4)continue; c.jamC=0; if(!['idle','walk','pet','watch','groom','flop','boop','itch','sleep','laser','chase'].includes(c.state)||c.state==='sleep'&&c.useItem||c.hopT>0||c.landTo||(c.unjT||0)>W.time||cs.some(o=>o!==c&&o.unj&&dist2(o.g.position,c.g.position)<2.2))continue; const p=c.g.position; if(deepAt(c,p.x,p.z)<0.05){ c.jamN=0; continue; } c.jamN=(c.jamN||0)+1; if(c.jamN>=2){ const q=slipSpot(c); if(q){ c.unj=q; c.unjT=W.time+0.45; } c.jamN=0; } }
"""+s[b:]
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
