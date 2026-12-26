# v460b: a place at the bowl belongs to whoever is closer; the others pick again as they come up
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("o.after==='eat'&&o.afterData===b?o.target:null;","o.after==='eat'&&o.afterData===b&&dist2(o.g.position,b.pos)<Math.min(1.7,dist2(p,b.pos))?o.target:null;")
rep("    case 'walk': if(c.after==='play'","    case 'walk': if(c.after==='eat'&&c.afterData&&(c.eatT=(c.eatT||0)-dt)<=0){ c.eatT=0.4; const b=c.afterData, d=dist2(c.g.position,b.pos); if(d<2.2&&d>eatOff(c)+0.2){ const q=bowlSpot(c,b); if(q)c.target.set(q[0],0,q[1]); else if(d<1.7){ setState(c,'idle',rand(0.8,1.6)); break; } } } if(c.after==='play'")
open(p,'w',encoding='utf-8',newline='').write(s)
