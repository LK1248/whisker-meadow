# v423: kittens don't bond with adult cats (family excepted), and the pair lesson never matches them;
#       the money hints also help a cat in poor health (petting for fun, more brushing) instead of skipping it
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("function addBond(a,b,v){ bonds", "function kin(a,b){ return related(a,b)||a.mother===b.id||b.mother===a.id||(a.mother!=null&&a.mother===b.mother); }\nfunction ageGap(a,b){ return (a.age<1)!==(b.age<1)&&!kin(a,b); } /* a kitten and an unrelated adult: they don't bond */\nfunction addBond(a,b,v){ if(v>0&&ageGap(a,b))return; bonds")
rep("if(related(x,y)||sameMom(x,y)||x.mother===y.id||y.mother===x.id)continue;", "if(related(x,y)||sameMom(x,y)||x.mother===y.id||y.mother===x.id||ageGap(x,y))continue;")
rep("if(!k&&c.s.health<60)continue; }\n    if(!k)k=c.s.aff<55?'pet':c.s.groom<GROOM_FAIR||c.fleas?'brush':null;",
    "}\n    const weak=c.s.health<60; if(!k)k=c.s.aff<55?'pet':c.s.groom<(weak?70:GROOM_FAIR)||c.fleas?'brush':null; /* poor health: a good coat brings it back too */")
io.open(P, 'w', encoding='utf-8').write(s)

p = 'tools/sim/ux_bot.js'
b = io.open(p, encoding='utf-8').read()
a = "function lessonAct(){\n"
assert b.count(a) == 1
b = b.replace(a, a + "  { const R0=W.runaway, g=$('#mGo'); if(vis(g))return clickSel('#mGo','runaway'); if(R0&&R0.looking&&R0.c.state==='hiding')return tapCat(R0.c,'runaway find'); const u=W.cats.find(c=>c.state==='reunion'); if(u)return stroke(u,rnd(2,4),'runaway calm'); }\n")
io.open(p, 'w', encoding='utf-8').write(b)
print('ok')
