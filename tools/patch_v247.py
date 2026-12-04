"""v247: helpers have no wages. Hiring one is the only cost; they never stop to rest for lack of pay.
(The wage timer, 'resting' state, red money pulse and wage toasts are gone. Revisit: a volunteer cottage.)"""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
# no wage timer; old saves that were 'unpaid' wake up
rep("W.payT=(W.payT??30)-dt; if(W.payT<=0){ W.payT=30; const cost=paidN()*3; if(cost){ if(W.money>=cost){ W.money-=cost; if(W.unpaid)toast('Helpers back to work'); W.unpaid=false; floatAt(70,62,'-$'+cost); hud(); } else { if(!W.unpaid)toast('Not enough for wages: helpers are resting'); W.unpaid=true; } } else W.unpaid=false; }",
    "W.unpaid=false; /* helpers have no wages (v247) */")
rep("$('#hMoney').parentElement.classList.toggle('low',paidN()>0&&W.money<paidN()*3);", "$('#hMoney').parentElement.classList.remove('low');")
rep("W.money>=8+(active().some(c=>c.s.full<35)?0:paidN()*3)", "W.money>=8")
rep("desc:'Feeds, scoops, pets "+chr(92)+"u00b7 $6/min wage'", "desc:'Feeds, scoops, pets'")
rep("<li>Helpers fill bowls, scoop and pet cats, for $6 a minute. Unpaid helpers rest.</li>", "<li>Helpers fill bowls, scoop and pet cats. Hiring one is a one-time cost.</li>")
rep('const I18N={', 'const I18N={"Feeds, scoops, pets": ["מאכיל, מנקה, מלטף", "Nourrit, nettoie, caresse", "Кормит, убирает, гладит", "Nutre, pulisce, coccola", "밥, 청소, 쓰다듬기", "ごはん・そうじ・なでなで"], '
    '"Feeds, scoops, pets · {0}/{1}": ["מאכיל, מנקה, מלטף · {0}/{1}", "Nourrit, nettoie, caresse · {0}/{1}", "Кормит, убирает, гладит · {0}/{1}", "Nutre, pulisce, coccola · {0}/{1}", "밥, 청소, 쓰다듬기 · {0}/{1}", "ごはん・そうじ・なでなで・{0}/{1}"], '
    '"Helpers fill bowls, scoop and pet cats. Hiring one is a one-time cost.": ["עוזרים ממלאים קערות, מנקים ומלטפים חתולים. משלמים עליהם פעם אחת, כששוכרים אותם.", "Les aides remplissent les gamelles, nettoient et caressent les chats. On ne les paie qu\'une fois, à l\'embauche.", "Помощники наполняют миски, убирают и гладят кошек. Платить нужно один раз, при найме.", "Gli aiutanti riempiono le ciotole, puliscono e coccolano i gatti. Si pagano una volta sola, quando li assumi.", "도우미는 밥그릇을 채우고, 청소하고, 고양이를 쓰다듬어요. 고용할 때 한 번만 내면 돼요.", "お手伝いさんはお皿をみたし、そうじして、猫をなでます。やとうときに一度はらうだけです。"], ')
open(P, 'w', encoding='utf-8').write(s)
print('v247 applied')
