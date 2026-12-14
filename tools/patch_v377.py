"""v377: (1) the toys shop lesson puts the palm next to every highlighted toy, like the food lesson.
(2) out of meals with 3+ hungry cats: a gentle pointer (not a locked lesson) at the shop (kibble), ahead of the bigger-meadow lesson, every time
meals run out. If kibble isn't affordable, a neighbour drops off just enough for one bag."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

# (1) palm on every highlighted item
rep("${gd||fg?`<svg class=\"gHand\"","${gd||fg||gd2?`<svg class=\"gHand\"")

# (2) the out-of-food lesson
rep("const SHOP_FORCE=new Set(['shop','helper','roof','space','toys','grow']);",
    "const SHOP_FORCE=new Set(['shop','helper','roof','space','toys','grow','buyFood']);")
rep("if(why==='space'||why==='grow')return 'expand';",
    "if(why==='space'||why==='grow')return 'expand'; if(why==='buyFood')return 'food';")
rep("  {id:'calm',when:",
    "  {id:'buyFood',when:()=>outOfFood(),el:'#bShop',g:'tap',label:()=>hIco(IC.food),done:()=>(W.food||0)+(W.premium||0)>0,redo:true},\n  {id:'calm',when:")
rep("function reuTutCat(){",
    """function outOfFood(){ return W.started&&(W.food||0)<=0&&!((W.premium||0)>0)&&active().length>0; }
function foodAid(){ /* can't afford a bag of kibble: a neighbour drops off just enough */ const it=SHOP.find(x=>x.id==='food'), need=it.cost()-W.money; if(need<=0)return;
  W.money+=need; hud(); Snd.coin(); W.stat.foodAid=(W.stat.foodAid||0)+1; rec('foodAid','$'+need); const jp=W.jarPos?W.jarPos.clone().setY(1.2):new V3(0,1.5,-LV().half-1); floatWorld(jp,'+$'+need); toast(`${hIco(IC.food,26)} A neighbour chipped in for kibble! +$${need}`,'badge',3600); }
function reuTutCat(){""")
# in priHint: food first, ahead of the bigger meadow
rep("  for(const id of ['grow','space']){ const h=HINTS.find(x=>x.id===id); if(h&&!hintDone.has(id)",
    "  for(const id of ['buyFood','grow','space']){ if(id!=='buyFood'&&outOfFood())break; /* food before the bigger meadow */ const h=HINTS.find(x=>x.id===id); if(h&&!hintDone.has(id)")
rep("&&h.when()&&!(h.done&&h.done()))return h; }\n  return null; }","&&h.when()&&!(h.done&&h.done())){ if(id==='buyFood')foodAid(); return h; } }\n  return null; }")
rep("label:()=>hIco(IC.food),done:()=>(W.food||0)+(W.premium||0)>0,redo:true},","label:()=>hIco(IC.food),done:()=>(W.food||0)+(W.premium||0)>0,redo:true,pri:true},")
rep("  for(const h of HINTS){ if(hintDone.has(h.id)||","  for(const h of HINTS){ if(h.pri)continue; /* shown only through priHint */ if(hintDone.has(h.id)||")
# a skipped food lesson comes back the next time meals run out
rep("function userClose(){ const g=shopForce(); if(g&&curHint&&document.querySelector('#mbox [data-buy]')){ rec('skip','shop:'+g); hintDone.add(curHint.id); hideHint(); }",
    "function userClose(){ const g=shopForce(); if(g&&curHint&&document.querySelector('#mbox [data-buy]')){ rec('skip','shop:'+g); if(curHint.id==='buyFood')hintRetry.buyFood=W.time+120; else hintDone.add(curHint.id); hideHint(); }")
rep("if((tutQuiet()||intro.c||bt.c||pl.a||br.c||firstAdopt())&&!(curHint&&['space','grow','calm'].includes(curHint.id)",
    "if((tutQuiet()||intro.c||bt.c||pl.a||br.c||firstAdopt())&&!(curHint&&['space','grow','calm','buyFood'].includes(curHint.id)")
open(p,'w',encoding='utf-8').write(s)
print('patched v377')
s=open(p,encoding='utf-8').read()
a="  if(curHint&&(shopForce()||wandForce()||fairForce())){ hintDone.add(curHint.id);"
assert s.count(a)==1
s=s.replace(a,"  if(curHint&&curHint.id==='buyFood'){ hintRetry.buyFood=W.time+120; hideHint(); return; } /* comes back if meals are still out */\n"+a)
open(p,'w',encoding='utf-8').write(s); print('patched skip')
# v377b: only when 3+ cats are hungry, and never blocking: a pointer, not a locked lesson
s=open(p,encoding='utf-8').read()
def rep2(a,b):
    global s
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
rep2("const SHOP_FORCE=new Set(['shop','helper','roof','space','toys','grow','buyFood']);","const SHOP_FORCE=new Set(['shop','helper','roof','space','toys','grow']); /* the food pointer is never forced: neglect stays possible */")
rep2("function outOfFood(){ return W.started&&(W.food||0)<=0&&!((W.premium||0)>0)&&active().length>0; }",
     "function outOfFood(){ return W.started&&(W.food||0)<=0&&!((W.premium||0)>0)&&active().filter(c=>!c.outside&&c.s.full<30).length>2; } /* no meals left and 3+ hungry cats */")
open(p,'w',encoding='utf-8').write(s); print('patched v377b')
