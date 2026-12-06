"""v308: snapshots and lessons don't overlap. No snapshot is taken while any lesson, tip bubble, hint or guided step is
up, and while the first snapshot flies to the corkboard no lesson or tip (the belly-rub one included) starts."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("$('#modal').hidden&&!tutQuiet()&&!firstBye()&&!intro.c; }", "$('#modal').hidden&&!tutQuiet()&&!firstBye()&&!intro.c&&!uiUp()&&!tutAny()&&!boopAsk(); }")
rep("function uiUp(){ return !$('#modal').hidden||", "function uiUp(){ return SF.on||!$('#modal').hidden||")
rep("function bellyTipFree(){ return W.started&&", "function bellyTipFree(){ return !SF.on&&W.started&&")
open(P, 'w', encoding='utf-8').write(s)
print('v308 applied')

# ---- belly-rub bubble: a good rub (big love) leads to TWO big hearts, so it reads as 'more love' ----
s = open(P, encoding='utf-8').read()
rep("<g class=\"row1\">${loveIco(4,2,36)}${ARROW(20)}${HEART(104,18,1.6)}</g>",
    "<g class=\"row1\">${loveIco(4,2,36)}${ARROW(20)}${HEART(97,18,1.5)}${HEART(130,18,1.5)}</g>")
open(P, 'w', encoding='utf-8').write(s)
print('v308 two hearts applied')
