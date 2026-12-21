# v408 (part 2): strays arrive even while the player is petting (laser play and carrying a cat still hold them)
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:70])
    s = s.replace(old, new)


rep("function calmHold(){ return cardUp()||playerBusy()||petRecent()||",
    "function strayBusy(){ return W.time-(W.lastInput||-99)<6&&((W.tool!=='hand'&&W.tool!=='brush')||P.mode==='carry'); } /* petting doesn't hold a stray back */\n"
    "function calmHold(){ return cardUp()||strayBusy()||")
rep("function strayCalm(){ return cardUp()||playerBusy()||petRecent()||",
    "function strayCalm(){ return cardUp()||strayBusy()||")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
