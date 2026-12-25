import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("for(const q of navObst())for(const b of B)if(","for(const q of navObst().concat(...items.filter(i=>PARTS[i.kind]&&i.kind!=='nip'&&Math.hypot(i.pos.x-x,i.pos.z-z)<4).map(partsOf)))for(const b of B)if(")
rep("else if(kind==='tree')edge=1.45;","else if(kind==='tree')edge=Math.min(1.75,LV().half*0.5);")
io.open(P,'w',encoding='utf-8',newline='').write(s)
