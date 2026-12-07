"""v319: keep the meadow from shrinking. Below 51% occupancy a stray is queued at once (it still waits for whatever is
happening - lessons, visitors, pop-ups - then comes straight away); below 40% the rescuer brings a mama with 2 kittens."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function strayGap(){",
    "function occ(){ return W.cats.length/Math.max(1,LV().cap); } let strayDue=false, strayLast=-1e9; /* low occupancy: a stray is owed */\n"
    "function strayGap(){")
# owed when below 51%; the timer is cut so it fires as soon as things are calm (and not within 40 s of the last stray)
rep("  strayT-=dt; if(strayT<=0){ const act=active(); const avgH=act.reduce((a,c)=>a+c.s.health,0)/Math.max(1,act.length);\n    if(!firstBye()&&!strayHold()&&!famDue()&&W.cats.length<LV().cap&&avgH>=50)startDropoff(); strayT=W.dropoff&&!W.dropoff.gift?strayGap():rand(6,10); }",
    "  if(!W.dropoff&&occ()<0.51){ if(!strayDue){ strayDue=true; rec('stray','owed '+W.cats.length+'/'+LV().cap); } strayT=Math.min(strayT,Math.max(0.5,strayLast+40-W.time)); }\n"
    "  strayT-=dt; if(strayT<=0){ const act=active(); const avgH=act.reduce((a,c)=>a+c.s.health,0)/Math.max(1,act.length);\n    if(!firstBye()&&!strayHold()&&!famDue()&&W.cats.length<LV().cap&&(avgH>=50||strayDue))startDropoff();\n"
    "    if(W.dropoff&&!W.dropoff.gift){ strayDue=false; strayLast=W.time; } strayT=W.dropoff&&!W.dropoff.gift?strayGap():strayDue?1:rand(6,10); }")
# below 40%: always the mama with two kittens (if there's room for three)
rep("if(room>=3&&Math.random()<0.25){",
    "if(room>=3&&(occ()<0.4||Math.random()<0.25)){")
rep("__wm={thClamp,", "__wm={thClamp,occ,strayInfo:()=>({strayDue,strayLast,strayT}),")
open(P, 'w', encoding='utf-8').write(s)
print('v319 applied')
