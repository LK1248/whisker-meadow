"""v258: belly bubble
- No longer hidden just because something is going on in the background (a family visiting, a stray waiting at the
  gate, a drop-off): only a card or window on screen, a lesson or the runaway pause it.
- The 5 showings count only bubbles the player actually rubbed with; a bubble that ends without a rub is given back."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function bellyTipFree(){ return W.started&&!W.paused&&$('#modal').hidden&&!tips.cur&&!lessonOn()&&!tutLock()&&!tutQuiet()&&!firstAdopt()&&!evBusy()&&",
    "function bellyBusy(){ return cardUp()||!!cam.meet||!!W.runaway||!!FAM; } // only what is actually on screen; a family waiting at the gate doesn't count\n"
    "function bellyTipFree(){ return W.started&&!W.paused&&$('#modal').hidden&&!tips.cur&&!lessonOn()&&!tutLock()&&!tutQuiet()&&!firstAdopt()&&!bellyBusy()&&")
rep("W.started&&!W.paused&&$('#modal').hidden&&!lessonOn()&&!evBusy()){ /* never a belly rub without the bubble while it's being taught */",
    "W.started&&!W.paused&&$('#modal').hidden&&!lessonOn()&&!bellyBusy()){ /* never a belly rub without the bubble while it's being taught */")
rep("if(c.bellySw===1&&bellyTeach()&&!(tips.cur&&tips.cur.kind==='belly'&&tips.cur.c===c)&&W.started&&!W.paused&&$('#modal').hidden&&!lessonOn()&&!evBusy()){",
    "if(c.bellySw===1&&bellyTeach()&&!(tips.cur&&tips.cur.kind==='belly'&&tips.cur.c===c)&&W.started&&!W.paused&&$('#modal').hidden&&!lessonOn()&&!bellyBusy()){")
# updateTips: the belly bubble only ends for what blocks it
rep("  const T=tips.cur, c=T.c; tips.t+=dt; if(busy||",
    "  const T=tips.cur, c=T.c; tips.t+=dt; if((T.kind==='belly'?(bellyBusy()||lessonOn()||!W.started||W.paused||!$('#modal').hidden):busy)||")
# count only bubbles that were rubbed
rep("if(T.kind==='belly'&&!T.n&&!T.res&&tips.t<3)W.stat.bellyTipN", "if(T.kind==='belly'&&!T.n&&!T.res)W.stat.bellyTipN")
open(P, 'w', encoding='utf-8').write(s)
print('v258 applied')
s = s.replace("window.__wm={", "window.__wm={bellyBusy,bellyTeach,", 1)
open(P, 'w', encoding='utf-8').write(s)
