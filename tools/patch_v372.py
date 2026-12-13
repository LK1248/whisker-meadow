"""v372: strays refill a half-empty meadow even when a family visit is due; neglect runaways are rarer: at most one every 10 minutes across the meadow, and a cat that came home on its own waits 15 minutes before it can bolt again"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("if(cand.length){ const c=pick(cand), k=runKind(c); if(Math.random()<",
    "if(cand.length){ const c=pick(cand), k=runKind(c); if(k==='neglect'&&W.time-(W.lastRun||-999)<600){} /* neglect: one runaway per 10 min at most, the meadow's other signals do the rest */ else if(Math.random()<")
rep("if(R.t>240&&c.state==='hiding')comeHome(c);","if(R.t>240&&c.state==='hiding'){ c.ranT=W.time+420; comeHome(c); } /* came back on its own: 15 min before it can bolt again */")
open(p,'w',encoding='utf-8').write(s); print('patched v372')
s=open(p,encoding='utf-8').read()
rep("if(!firstBye()&&!strayHold()&&!famDue()&&W.cats.length<LV().cap&&(avgH>=50||strayDue))startDropoff();",
    "if(!firstBye()&&!strayHold()&&(!famDue()||strayDue)&&W.cats.length<LV().cap&&(avgH>=50||strayDue))startDropoff(); /* a meadow under half full gets its stray even when a family is due (the family waits for the drop-off) */")
open(p,'w',encoding='utf-8').write(s); print('strays refill a half-empty meadow')
s=open(p,encoding='utf-8').read()
rep("{ c.ranT=W.time; runaway(c); }","{ c.ranT=W.time; rec('runaway',`${c.name} ${k} aff ${Math.round(c.s.aff)} full ${Math.round(c.s.full)} fun ${Math.round(c.s.fun)} trait ${c.trait}`); runaway(c); }")
open(p,'w',encoding='utf-8').write(s); print('runaway kind logged')
