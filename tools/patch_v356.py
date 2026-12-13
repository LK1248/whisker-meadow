"""v356: a mama stray and her two kittens stop overlapping: wider spots at the gate, kittens walk in a moment after mama, to their own spots beside her"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# gate spots: mama a bit further back, kittens wider at her front corners; walk-in spots beside her, not random
rep("strayWait(mama,0,-h-0.85,0,-h+2.2);","strayWait(mama,0,-h-1.05,0,-h+2.2);")
rep("strayWait(k,i?0.42:-0.42,-h-0.6,rand(-.6,.6),-h+1.8);","strayWait(k,i?0.62:-0.62,-h-0.55,i?0.75:-0.75,-h+1.55);")
# delayed walk-in for kittens
rep("function strayIn(c){ if(!c.gateWait)return; c.gateWait=false;",
    "function strayIn(c,delay){ if(!c.gateWait)return; if(delay>0){ c.inDelay=delay; return; } c.inDelay=null; c.gateWait=false;")
rep("if(!W.paused){ c.gateT=(c.gateT||0)+dt; if(c.gateT>120&&",
    "if(!W.paused){ if(c.inDelay>0&&(c.inDelay-=dt)<=0){ strayIn(c); break; } c.gateT=(c.gateT||0)+dt; if(c.inDelay==null&&c.gateT>120&&")
rep("ks.forEach(strayIn); }","ks.forEach((k,i)=>strayIn(k,i*0.9)); } /* kittens follow mama through the gate one at a time */")
open(p,'w',encoding='utf-8').write(s); print('patched v356')
s=open(p,encoding='utf-8').read()
rep("&&!meetQ.some(m=>(m.kits||[m.c]).includes(c)))strayIn(c); }","&&!meetQ.some(m=>(m.kits||[m.c]).includes(c)))strayIn(c,c.mother&&c.inTo?(c.inTo[0]>0?1.8:0.9):0); }")
open(p,'w',encoding='utf-8').write(s); print('patched v356 timeout')
