# v395: Adoption Day keeps going after the goal, and lets more cats find homes
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:70]); s=s.replace(a,b)
# floor: keep about 40% of the cats you started the day with (was: start minus 4, so the day always stopped at 4 homes)
rep("""return Math.max(3,Math.min(Math.ceil(LV().cap/3),(A&&A.c0?A.c0:W.cats.length)-ADAY_GOAL)); } /* Adoption Day never empties the meadow */""",
"""const c0=A&&A.c0?A.c0:W.cats.length; return Math.max(3,Math.min(c0-ADAY_GOAL,Math.ceil(c0*0.4))); } /* Adoption Day never empties the meadow: about 40% of the day's starting cats stay */""")
# families keep coming after the goal is met, until dusk or the floor
rep("""function adayOpen(){ const A=W.stat.aday; return !!A&&!A.won&&W.cats.length>adayFloor(); }""",
"""function adayOpen(){ const A=W.stat.aday; return !!A&&A.t>0&&W.cats.length>adayFloor(); }""")
io.open(p,'w',encoding='utf-8').write(s); print('ok')
