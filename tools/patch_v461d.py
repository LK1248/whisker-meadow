# v461d: the gateway starts further in for long cats: their nose no longer stops them at the fence line of an open gate
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("if(p.z>-h+0.95||Math.abs(p.x-g)>=1.6)fence(c); else { const m=0.3+Math.max(0,p.z+h-0.1)*0.9;","const lk=Math.max(0,c.g.scale.x*0.72+0.3-0.95); if(p.z>-h+0.95+lk||Math.abs(p.x-g)>=1.6)fence(c); else { const m=0.3+Math.max(0,p.z+h-0.1-lk)*0.9;")
open(p,'w',encoding='utf-8',newline='').write(s)
