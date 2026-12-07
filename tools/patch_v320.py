"""v320: food lesson in the shop - both foods (Kibble and Premium) glow and each has the tapping hand."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("const gd=it.id===guide, gd2=!gd&&!!guide&&sameGuide(it.id,guide)&&can;",
    "const gd=it.id===guide, fg=!!guide&&FOODS.includes(guide)&&FOODS.includes(it.id), gd2=!gd&&!!guide&&sameGuide(it.id,guide)&&(can||fg); /* a food lesson points at both foods */")
rep("${gd?`<svg class=\"gHand\" viewBox=\"0 0 64 64\">",
    "${gd||fg?`<svg class=\"gHand\" viewBox=\"0 0 64 64\">")
open(P, 'w', encoding='utf-8').write(s)
print('v320 applied')
