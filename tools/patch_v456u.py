import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("function placeSpot(minD=1.4,","""/* room left between a thing standing here and everything around it, less what a cat needs to walk through */
const solidR=k=>k==='gym'?1.7:k==='tree'?0.8:k==='litter'?0.62:k==='bed'?0.55:k==='bowl'?0.34:k==='spa'?0.55:k==='ball'?0.5:k==='nip'?0.3:0.42;
function gapAt(kind,x,z){ const P=[-1.1,1.1], C=(k,X,Z)=>k==='shelter'?P.flatMap(a=>P.map(b=>[X+a,Z+b,0.1])):[[X,Z,solidR(k)]], A=C(kind,x,z); let g=9; for(const it of items)if(Math.hypot(it.pos.x-x,it.pos.z-z)<5)for(const a of A)for(const b of C(it.kind,it.pos.x,it.pos.z))g=Math.min(g,Math.hypot(a[0]-b[0],a[1]-b[1])-a[2]-b[2]-0.72); return g; }
function placeSpot(minD=1.4,""")
rep("if(v>0)return new V3(x,0,z); if(v>bv){ bv=v;","if(v>0)return new V3(x,0,z); if(kind){ const g=gapAt(kind,x,z); v=g<0?g*10-100:Math.min(v,0); } if(v>bv){ bv=v;")
rep("m=c.state==='flop'?0.82*","m=c.state==='flop'?0.96*")
rep("a.state==='pet'||b.state==='pet'?0.04:0)","!kiss&&['pet','boop'].some(k=>a.state===k||b.state===k)?0.04:0)")
rep("if((c.jamC=(c.jamC||0)+1)<4)continue;","if((c.jamC=(c.jamC||0)+1)<3)continue;")
rep("function laneTick(dt){","""function laneTick(dt){ /* helpers keep the gateway free for cats on their way through */
  for(const m of helpers){ const p=m.g.position, h=LV().half; if(p.z<-h+1.3)for(const X of gate2Hinge?[0,GATE2_X]:[0])if(Math.abs(p.x-X)<0.95&&W.cats.some(c=>c.state==='path'&&c.pathEnd!=='hide'&&!(c.away>0)&&Math.hypot(c.g.position.x-X,c.g.position.z+h)<2.2)){ p.x+=(p.x<X?-1:1)*dt*1.8; p.z+=dt*0.8; } }
 """)
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
