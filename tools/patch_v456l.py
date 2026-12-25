import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("(-nz*mx+nx*mz)*sd)*sd, tx","(-nz*mx+nx*mz)*sd), tx")
rep("const k=c.landK*c.landK*(3-2*c.landK), p=c.g.position;","const k=1-(1-c.landK)*(1-c.landK), p=c.g.position;")
rep("hop(c,near?0.55:0.15,c.landD+0.08);","hop(c,near?0.75:0.15,c.landD+0.08);")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
