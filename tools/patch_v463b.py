# v463b: the gate stays open until the whole family is through; caretakers stand a little higher so the hand reaches the top of the head
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("function gateWant(X){ const h=LV().half;","""function gateWant(X,open=0){ const h=LV().half;
  if(open>0.02){ /* already open: it stays open for the rest of the group (mama and her kittens, a pair going home) */ for(const c of W.cats)if(!(c.away>0)&&!c.carried&&(c.gateGx||0)===X&&(c.gateWait?c.inDelay>0:c.outside&&c.state==='path'&&c.pathEnd==='home'&&Math.hypot(c.g.position.x-X,c.g.position.z+h)<4))return 1;
    const f=W.family; if(f&&f.catsGo&&f.cats&&famGx(f)===X&&f.cats.some(k=>W.cats.includes(k)&&!(k.away>0)&&!k.carried&&k.g.position.z>-h))return 1; }""")
rep("want=gateWant(X), N=","want=gateWant(X,open), N=")
rep("L=hy-1.55;","L=hy-1.38;")
rep("clamp((p.y+1.48-H.y)*0.9,-0.55,0.4)","clamp((p.y+1.48-H.y)*0.9,-0.45,0.4)")
open(p,'w',encoding='utf-8',newline='').write(s)
