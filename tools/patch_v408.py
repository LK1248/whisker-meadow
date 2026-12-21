# v408: pacing pass for the first five minutes: the whole loop (arrive, bond, go home) fits in a short first visit
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:70])
    s = s.replace(old, new)


# 1. the first family needs 4 cats at home, also after the meadow is expanded (it used to become 5)
rep("const FIRST_ADOPT_MIN=4; // the first family waits until more than this many cats are home",
    "const FIRST_ADOPT_MIN=4; // the first family waits until this many cats are home (4 of 4, also after an expansion)")
rep("home>=Math.min(FIRST_ADOPT_MIN+1,LV().cap)", "home>=Math.min(FIRST_ADOPT_MIN,LV().cap)")

# 2. the cats you start with have already been here a while: they can be ready for a home a minute sooner
rep("W.cats[0].gazeT=9;\n",
    "W.cats[0].gazeT=9;\nfor(const c of W.cats)c.arrivedAt=-90; /* they lived here before you came: ready for a home after 60 s, not 150 s (still needs love) */\n")

# 3. the first family can arrive while the player is petting (they wait calmly at the gate), and it is not held
#    back by the long gap between events: only by lessons, cards, hints and a 20 s breather after the last event
rep("||(!A&&petRecent())||", "||(!A&&W.homes.length&&petRecent())||")
rep("function strayHold(){",
    "function firstFamHold(){ return cardUp()||lessonBusy()||!!wandForce()||!!fairForce()||!!(curHint&&HINT_HOLD.has(curHint.id))||(!W.stat.brushTut&&LT()<900)||W.time-(W.lastEv??-999)<20; } /* the first family only */\nfunction strayHold(){")
rep("if(visitT<=0&&!famHold()&&(W.homes.length||!strayHold()))spawnFamily();",
    "if(visitT<=0&&!famHold()&&(W.homes.length||!firstFamHold()))spawnFamily();")

# 4. brushing comes earlier (45 s instead of 70 s) and the first stray follows it sooner (20 s instead of 40 s)
rep("&&!W.runaway&&LT()>70&&teachOk(); ", "&&!W.runaway&&LT()>45&&teachOk(); ")
rep("W.time<(W.stat.brushTutT||0)+40", "W.time<(W.stat.brushTutT||0)+20")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
