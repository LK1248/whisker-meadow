# v465: step-aside check uses petRecent; the other shop lessons wait too
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
a="&&!S.cat&&P.mode==='none'){ PACE.res='slow'; hintRetry[h.id]=W.time+HINT_AWAY;"
assert s.count(a)==1
s=s.replace(a,"&&!petRecent()){ PACE.res='slow'; if(SHOP_FORCE.has(h.id))for(const id of SHOP_FORCE)hintRetry[id]=Math.max(hintRetry[id]||0,W.time+180); hintRetry[h.id]=W.time+HINT_AWAY;")
open(p,'w',encoding='utf-8',newline='').write(s)
