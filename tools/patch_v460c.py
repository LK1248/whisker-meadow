# v460c: only a cat eating or walking up to eat may reach over its bowl; for everyone else it's solid
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("if(c.useItem===it||c.afterData===it&&c.after==='eat'){ const [k,q]","if(!eatsAt(c,it)){ spinePush(c,it.pos.x,it.pos.z,itemR(it)); continue; } { const [k,q]")
rep("if(c.useItem===it||c.afterData===it&&c.state==='walk'){ m=Math.max(m,bowlDeep","if(eatsAt(c,it)){ m=Math.max(m,bowlDeep")
rep("/* how far an eater's chest","const eatsAt=(c,it)=>c.useItem===it||c.afterData===it&&c.after==='eat'&&c.state==='walk';\n/* how far an eater's chest")
rep("if(c.useItem===it||c.afterData===it&&!(it.kind==='tree'||it.kind==='gym'))continue; let r=itemR(it);","if(c.useItem===it||c.afterData===it&&!['tree','gym','bowl'].includes(it.kind))continue; let r=itemR(it);")
rep("&&c.after==='eat'&&c.afterData===it){ L.push(","&&eatsAt(c,it)){ L.push(")
open(p,'w',encoding='utf-8',newline='').write(s)
