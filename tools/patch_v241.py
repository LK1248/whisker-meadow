"""v241: a belly-up cat that isn't ready (love < 75) scratches on the 2nd hand stroke across its belly, or when the
petting meter fills, whichever comes first (before: only when the meter filled). While the belly bubble is still
being taught, it appears on the 1st stroke, so it's up before the scratch."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function finishStroke(){ if(S.cat&&S.len>=40&&W.tool!=='brush'&&W.tool!=='hand'){",
    "function finishStroke(){ bellySwipe(); if(S.cat&&S.len>=40&&W.tool!=='brush'&&W.tool!=='hand'){")
rep("function beginStroke(c,now){",
    "// guarded belly: count hand strokes across it; the 2nd one gets the scratch (the full meter still does too)\n"
    "function bellySwipe(){ const c=S.cat; if(!c||W.tool!=='hand'||S.len<40||c.state!=='flop'||c.s.aff>=75||c.trap>0)return; let z=null,best=0; for(const k in S.zones)if(S.zones[k]>best){best=S.zones[k];z=k;} if(z!=='belly')return;\n"
    "  if(W.time-(c.bellySwT??-99)>5)c.bellySw=0; c.bellySwT=W.time; c.bellySw=(c.bellySw||0)+1; rec('bellySwipe',`${c.name} ${c.bellySw}`);\n"
    "  if(c.bellySw===1&&bellyTeach()&&!(tips.cur&&tips.cur.kind==='belly'&&tips.cur.c===c)&&W.started&&!W.paused&&$('#modal').hidden&&!lessonOn()&&!evBusy()){ endTip(); showTip('belly',c,BELLY_TIP,999,false); tips.t=1; } /* the bubble is up before the scratch */\n"
    "  if(c.bellySw>=2){ c.bellySw=0; c.petProg=0; onStroke(c,'belly',false,true); } }\n"
    "function beginStroke(c,now){")
s = s.replace("window.__wm={planTo,", "window.__wm={S,finishStroke,planTo,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v241 applied')
