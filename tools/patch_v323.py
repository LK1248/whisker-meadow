"""v323: fair results waiting to be shown are saved, so a reload (or a new version loading) no longer drops the card
after the prize money was already paid. They show a few seconds after the game is loaded."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("bonds,helpers:paidN(),catId,used:[...used]};",
    "bonds,helpers:paidN(),catId,used:[...used],aw:AW.list.map(a=>Object.assign({},a))}; /* fair results not yet shown */")
rep("catch(e){ data.homes=data.homes.map((hm,i)=>i<data.homes.length-6?Object.assign({},hm,{img:null}):hm); localStorage",
    "catch(e){ data.homes=data.homes.map((hm,i)=>i<data.homes.length-6?Object.assign({},hm,{img:null}):hm); data.aw=data.aw.map(a=>Object.assign({},a,{shot:null})); localStorage")
rep("  refreshDock(); buildWandToy(); hud(); }\n// ---- per-frame extras ----",
    "  AW.list=Array.isArray(d.aw)?d.aw.filter(a=>a&&a.name):[]; AW.queued=false; AW.at=AW.list.length?W.time+6:0; /* results still owed from before the reload */\n"
    "  refreshDock(); buildWandToy(); hud(); }\n// ---- per-frame extras ----")
open(P, 'w', encoding='utf-8').write(s)
print('v323 applied')
