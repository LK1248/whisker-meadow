# v460d: big cats keep their paws a little further out, a cat rolling over makes room, and hops out of a jam go around the gate door
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("[C[0],0.51*s**0.5]","[C[0],0.26+0.28*s]")
rep("if(!eatsAt(c,it)){ spinePush(c,it.pos.x,it.pos.z,itemR(it)); continue; }","if(!eatsAt(c,it)){ spinePush(c,it.pos.x,it.pos.z,itemR(it)); if(c.state==='flop'&&iter===0)spinePush(c,it.pos.x,it.pos.z,itemR(it)+0.17,(c.lastDt||0.016)*0.8); continue; }")
rep("function clearSpot(c,x,z,h=c.heading,way=true){ const T=tallObst(),","function clearSpot(c,x,z,h=c.heading,way=true){ const T=tallObst().concat(leafNow()),")
open(p,'w',encoding='utf-8',newline='').write(s)
