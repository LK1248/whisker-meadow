"""v390: chasing the laser is exercise: each pounce gives +1 health right away and 20 s of 'fit' (up to 3 min),
which lifts the health the cat settles toward by 6 while it lasts."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)
rep("""  if(c.nourT>0)c.nourT-=dt;""","""  if(c.nourT>0)c.nourT-=dt; if(c.fitT>0)c.fitT-=dt;""")
rep("""+(c.nourT>0?6:0); { const d=(ht-s.health)*dt*0.04;""","""+(c.nourT>0?6:0)+(c.fitT>0?6:0); /* laser exercise */ { const d=(ht-s.health)*dt*0.04;""")
rep("""s.fun=Math.min(100,s.fun+3.5); W.stat.laserP++;""","""s.fun=Math.min(100,s.fun+3.5); s.health=Math.min(100,s.health+1); c.fitT=Math.min(180,(c.fitT||0)+20); W.stat.laserP++;""")
open(p,'w',encoding='utf-8').write(s); print('ok')
