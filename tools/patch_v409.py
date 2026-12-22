# v409: the first family isn't missed: its clock runs once 4 cats are home (it comes as soon as a cat is ready),
# care tips wait while it's due, and it waits 10 s after another event instead of 20 s
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:70])
    s = s.replace(old, new)


# 1. the first family's clock runs once enough cats are home, not only while a cat is ready; it comes when one is
rep("if((rdy||W.homes.length>0)&&(W.homes.length>0||home>=Math.min(FIRST_ADOPT_MIN,LV().cap))&&",
    "if((rdy||W.homes.length>0||home>=Math.min(FIRST_ADOPT_MIN,LV().cap))&&(W.homes.length>0||home>=Math.min(FIRST_ADOPT_MIN,LV().cap))&&")
rep("visitT-=dt*(W.homes.length?(rdy?1:0.6):3); if(visitT<=0&&!famHold()&&(W.homes.length||!firstFamHold()))spawnFamily();",
    "visitT-=dt*(W.homes.length?(rdy?1:0.6):3); if(!W.homes.length)visitT=Math.max(visitT,-1); if(visitT<=0&&!famHold()&&(W.homes.length||(rdy&&!firstFamHold())))spawnFamily();")

# 2. care tips (belly, rump, fleas) wait while the first family is due and a cat is ready
rep("function updateTips(dt){ const busy=eventVis()||",
    "function firstFamDue(){ return !W.family&&!W.homes.length&&visitT<=0&&W.cats.some(readyHome); }\n"
    "function updateTips(dt){ const busy=firstFamDue()||eventVis()||")

# 3. the first family waits 10 s after another event (a stray drop-off, a card), not 20 s
rep("||!!tips.cur||(!A&&W.time-(W.lastEv??-999)<20); }",
    "||!!tips.cur||(!A&&W.time-(W.lastEv??-999)<(W.homes.length?20:10)); }")
rep("||(!W.stat.brushTut&&LT()<900)||W.time-(W.lastEv??-999)<20; }",
    "||(!W.stat.brushTut&&LT()<900)||W.time-(W.lastEv??-999)<10; }")
rep("if(!A&&W.time-(W.lastEv??-999)<20)r.push('ev20');",
    "if(!A&&W.time-(W.lastEv??-999)<(W.homes.length?20:10))r.push('ev');")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
