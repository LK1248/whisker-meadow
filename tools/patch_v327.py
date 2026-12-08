"""v327: (1) below 51% occupancy strays keep coming one after another (20 s apart instead of 40) until it's back above;
(2) the normal stray rate is ~35% higher; (3) after 2 strays and 2 adoptions, cars and people coming to the gate move 20%
faster; (4) toys lesson: every affordable toy in the shop glows (any of them counts); if no other toy is bought within 5
minutes of that first one, the toys lesson comes back once."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# (1)+(2) strays
rep("strayT=Math.min(strayT,Math.max(0.5,strayLast+40-W.time)); }", "strayT=Math.min(strayT,Math.max(0.5,strayLast+20-W.time)); } /* one after another */")
rep("return clamp(150/(open+1),18,75)*rand(0.85,1.15); }", "return clamp(100/(open+1),12,50)*rand(0.85,1.15); }")
rep("function arriveStray(){\n  const h=LV().half, room=LV().cap-W.cats.length; if(room<=0)return;",
    "function arriveStray(){\n  const h=LV().half, room=LV().cap-W.cats.length; if(room<=0)return; W.stat.strays=strayCount()+1;")
# (3) people 20% faster once the routine is familiar
rep("function updateFamilyMeshes(dt,t){ updateCars(dt); updateTreats(dt); if(!W.paused)adayTick(dt); const f=W.family; if(f)f.members.forEach((m,i)=>stepPerson(m,dt,t,i===1&&(f.state==='arrive'||f.state==='bye'))); if(W.dropoff)stepPerson(W.dropoff.p,dt,t,false);",
    "function strayCount(){ return W.stat.strays??(W.cats.filter(c=>c.origin==='stray').length+W.homes.length); }\n"
    "function updateFamilyMeshes(dt,t){ const pk=strayCount()>=2&&W.homes.length>=2?1.2:1; /* seen it twice: visitors hurry a little */ updateCars(dt*pk); updateTreats(dt); if(!W.paused)adayTick(dt); const f=W.family; if(f)f.members.forEach((m,i)=>stepPerson(m,dt*pk,t,i===1&&(f.state==='arrive'||f.state==='bye'))); if(W.dropoff)stepPerson(W.dropoff.p,dt*pk,t,false);")
# (4) toys: all toys glow, any counts
rep("const FOODS=['food','premium']; const sameGuide=(a,b)=>a===b||(FOODS.includes(a)&&FOODS.includes(b));",
    "const FOODS=['food','premium'], TOYS=['ball','tree','bed','nip','gym']; const sameGuide=(a,b)=>a===b||(FOODS.includes(a)&&FOODS.includes(b))||(TOYS.includes(a)&&TOYS.includes(b)); /* any toy answers a toys lesson */")
rep("{id:'toys',when:()=>LT()>240&&!countItems('ball')&&!countItems('tree')&&(shopCan(SHOP.find(x=>x.id==='ball'))||shopCan(SHOP.find(x=>x.id==='tree'))),el:'#bShop',g:'tap',label:()=>hIco(IC.ball),done:()=>countItems('ball')+countItems('tree')>0},",
    "{id:'toys',when:()=>LT()>240&&(W.stat.toyRep===1||(!countItems('ball')&&!countItems('tree')))&&(shopCan(SHOP.find(x=>x.id==='ball'))||shopCan(SHOP.find(x=>x.id==='tree'))),el:'#bShop',g:'tap',label:()=>hIco(IC.ball),done:()=>W.stat.toyRep===1?false:countItems('ball')+countItems('tree')>0},")
rep("W.money-=cost; it.buy(); W.stat.buys++; Snd.coin(); hud(); if($('#modal').hidden)return; openShop(sameGuide(it.id,guide)?null:guide); });",
    "W.money-=cost; it.buy(); W.stat.buys++; toyBought(it.id); Snd.coin(); hud(); if($('#modal').hidden)return; openShop(sameGuide(it.id,guide)?null:guide); });")
rep("function updateHints(dt){ tutLockTick();",
    "function toyBought(id){ if(!TOYS.includes(id))return; const st=W.stat; if(st.toyT==null)st.toyT=W.time; else if(!st.toyRep)st.toyRep=3; else if(st.toyRep===1){ st.toyRep=2; hintDone.add('toys'); } } /* 3: bought more on their own; 2: repeat done */\n"
    "function toyTick(){ const st=W.stat; if(st.toyT!=null&&!st.toyRep&&W.time-st.toyT>300){ st.toyRep=1; hintDone.delete('toys'); delete hintRetry.toys; rec('hint','toys again'); } } /* 5 minutes and no more toys: show the toys lesson once more */\n"
    "function updateHints(dt){ toyTick(); tutLockTick();")
rep("__wm={thClamp,", "__wm={thClamp,strayCount,toyBought,")
open(P, 'w', encoding='utf-8').write(s)
print('v327 applied')
