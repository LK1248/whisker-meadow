"""v218:
- Helper lesson: it now notices a sanctuary that is slipping while the player is busy with the cats: hungry cats, scruffy
  cats, fleas, dirty litter, empty bowls. ~45 s of that while playing marks the sanctuary as needing help; the guided
  'buy a helper' hint then appears as soon as the player can afford one (it waits for the money) and never once a
  helper is hired.
- Toys: if the meadow still has no toy or cat tree a few minutes in, a guided shop hint offers one (again waiting
  until it is affordable).
- Bond lesson: never picks two related cats (siblings, parent and kitten); prefers kittens from different mothers."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- neglect watch ----
rep("function needTick(dt){ const cs=active(), hungry=cs.filter(c=>c.s.full<30).length, fleas=cs.filter(c=>c.fleas).length; W.needT=hungry>2||fleas>1?(W.needT||0)+dt:Math.max(0,(W.needT||0)-dt*0.5); }",
    "function needTick(dt){ const cs=active(), hungry=cs.filter(c=>c.s.full<30).length, fleas=cs.filter(c=>c.fleas).length, scruffy=cs.filter(c=>c.s.groom<25).length;\n"
    "  const bowls=items.filter(i=>i.kind==='bowl'), empty=bowls.length&&bowls.every(i=>!i.portions)&&cs.some(c=>c.s.full<50), litter=items.some(i=>i.kind==='litter'&&i.dirt>=3);\n"
    "  const slipping=hungry>=2||fleas>1||scruffy>=2||empty||litter, playing=cs.some(c=>(c.lastStroke??-99)>W.time-25||(c.buttAnimT??-99)>W.time-25); /* busy with the cats while chores pile up */\n"
    "  W.needT=slipping&&playing?(W.needT||0)+dt:Math.max(0,(W.needT||0)-dt*0.5); if(W.needT>45&&!W.stat.needHelp){ W.stat.needHelp=1; rec('needHelp',`hungry ${hungry} scruffy ${scruffy} fleas ${fleas} empty ${!!empty} litter ${litter}`); } }")
rep("{id:'helper',when:()=>!paidN()&&(W.cats.length>8||(W.needT||0)>60)&&shopCan(SHOP.find(x=>x.id==='helper')),",
    "{id:'toys',when:()=>LT()>240&&!countItems('ball')&&!countItems('tree')&&(shopCan(SHOP.find(x=>x.id==='ball'))||shopCan(SHOP.find(x=>x.id==='tree'))),el:'#bShop',g:'tap',label:()=>hIco(IC.ball),done:()=>countItems('ball')+countItems('tree')>0},\n"
    "  {id:'helper',when:()=>!paidN()&&(W.cats.length>8||W.stat.needHelp)&&shopCan(SHOP.find(x=>x.id==='helper')),")
rep("const SHOP_FORCE=new Set(['shop','helper','roof','space']);", "const SHOP_FORCE=new Set(['shop','helper','roof','space','toys']);")
rep("if(why==='helper')return 'helper';", "if(why==='helper')return 'helper'; if(why==='toys')return can('ball')?'ball':'tree';")

# ---- bond lesson: unrelated pair, kittens first ----
rep("  const cs=active().filter(ok).sort((x,y)=>y.s.aff-x.s.aff); if(cs.length<2)return false; const a=cs[0];\n"
    "  const b=cs.slice(1).sort((x,y)=>dist2(x.g.position,a.g.position)-dist2(y.g.position,a.g.position))[0];",
    "  const cs=active().filter(ok); if(cs.length<2)return false; let best=null, bs=-Infinity; /* never two related cats; kittens (from different mothers) first */\n"
    "  const sameMom=(x,y)=>x.mother!=null&&x.mother===y.mother;\n"
    "  for(let i=0;i<cs.length;i++)for(let j=i+1;j<cs.length;j++){ const x=cs[i], y=cs[j]; if(related(x,y)||sameMom(x,y)||x.mother===y.id||y.mother===x.id)continue;\n"
    "    const sc=((x.age<1)+(y.age<1))*100+(x.s.aff+y.s.aff)*0.5-Math.sqrt(dist2(x.g.position,y.g.position))*2; if(sc>bs){ bs=sc; best=x.s.aff>=y.s.aff?[x,y]:[y,x]; } }\n"
    "  if(!best)return false; const [a,b]=best;")
open(P, 'w', encoding='utf-8').write(s)
print('v218 applied')
s = s.replace("window.__wm={DM,demoShow,boxPhoto,arriveStray,", "window.__wm={DM,demoShow,boxPhoto,arriveStray,startPairTut,endPairTut,pl,shopForce,guidePick,curHintId:()=>curHint&&curHint.id,", 1)
open(P, 'w', encoding='utf-8').write(s)
