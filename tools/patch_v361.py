"""v361: runaways happen more often, but to the right cats: wary new strays, very playful cats with lots of love, or cats that are seriously neglected/bothered"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
old="W.time-(W.lastRun||-999)>180){ const cand=active().filter(c=>(c.s.aff<22||(c.trait==='playful'&&c.age>=0.5&&Math.random()<0.5))&&!c.carried&&!c.outside&&!c.leaving&&['idle','walk'].includes(c.state)&&c.age>0.3); if(cand.length&&Math.random()<0.35)runaway(pick(cand)); } }"
new="W.time-(W.lastRun||-999)>150){ const cand=active().filter(c=>runKind(c)&&!c.carried&&!c.outside&&!c.leaving&&['idle','walk'].includes(c.state)&&c.age>0.3&&W.time-(c.ranT??-999)>480); /* the same cat doesn't bolt again for 8 min */\n    if(cand.length){ const c=pick(cand), k=runKind(c); if(Math.random()<(k==='wary'?0.45:k==='neglect'?0.5:0.3)){ c.ranT=W.time; runaway(c); } } } }"
rep(old,new)
rep("function runaway(c){",
    "/* who slips out the gate: a wary new stray that hasn't warmed up yet, a very playful cat full of love (zoomies), or a cat that's seriously neglected or bothered */\n"
    "function runKind(c){ if(c.s.aff<15||(c.s.full<12&&c.s.fun<20))return 'neglect'; { const a=W.time-(c.arrivedAt??-999); if(c.origin==='stray'&&a>75&&a<600&&c.s.aff<45)return 'wary'; } /* settled in for a bit, still not warmed up */ if(c.trait==='playful'&&c.age>=0.5&&c.s.aff>=75)return 'zoom'; return null; }\n"
    "function runaway(c){")
open(p,'w',encoding='utf-8').write(s); print('patched v361')
