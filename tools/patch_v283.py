"""v283: prices keep up with income.
Income comes from donations, which grow with the number of well-kept cats and stars: roughly $40/min in the first
meadow, ~$180/min at 24 cats, $300-440/min in the biggest meadows. Item prices didn't grow with it, so from about the
4th meadow everything was pocket change.
- Toys, beds, roofs, cat trees, bowls and litter boxes, and their upgrades, now cost more in bigger meadows: the price
  is multiplied by 1 + 0.6 for every meadow size past the second (x1 in the first two, x1.6, x2.2, x2.8, x3.4, x4,
  x4.6). The extra-copy increase per item stays on top. Prices above $50 round to the nearest $5.
- Later meadow expansions cost more: East wing $1,500 (was 1,100), West wing $2,500 (1,600), North meadow $3,800
  (2,300), Grand sanctuary $5,400 (3,200).
- Food, premium food, treats, collars and Adoption Day are unchanged, so looking after the cats never gets pricier."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("const grow=(id,base)=>Math.round(base*Math.pow(PRICE_G[id]||1,countItems(id)));",
    "const PRICE_LV=()=>1+0.6*Math.max(0,W.level-2); /* bigger meadow, bigger income, bigger prices */\n"
    "const nicePrice=v=>v>50?Math.round(v/5)*5:Math.round(v);\n"
    "const grow=(id,base)=>nicePrice(base*Math.pow(PRICE_G[id]||1,countItems(id))*PRICE_LV());")
rep("return Math.round([0,0,80,240][n]*(k==='tree'||k==='shelter'?1.4:1)*(1+0.4*(own-1))); }",
    "return nicePrice([0,0,80,240][n]*(k==='tree'||k==='shelter'?1.4:1)*(1+0.4*(own-1))*PRICE_LV()); }")
rep("cap:30,cost:1100,", "cap:30,cost:1500,")
rep("cap:36,cost:1600,", "cap:36,cost:2500,")
rep("cap:44,cost:2300,", "cap:44,cost:3800,")
rep("cap:52,cost:3200,", "cap:52,cost:5400,")
open(P, 'w', encoding='utf-8').write(s)
print('v283 applied')
