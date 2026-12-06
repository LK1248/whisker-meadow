"""v314: lessons, events and pop-ups don't overlap (found by an automated overlap scan of bot playthroughs).
- While a cat is asking for one of the first boops, no event (adoption family, stray, runaway...) or lesson starts:
  boopAsk() now counts as 'a lesson is on' (tutAny), for the first dozen asks at most so it can't hold the game up forever.
- The boop card never floats over an open menu, the new-cat greeting, or a lesson."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function boopAsk(){ return (W.stat.blinkBack||0)<2&&active().some(c=>c.gaze>0||c.blinkBackT>0); }",
    "function boopAsk(){ return (W.stat.blinkBack||0)<2&&(W.stat.gazes||0)<=12&&active().some(c=>c.gaze>0||c.blinkBackT>0); }")
rep("function tutAny(){ return !!(W.started&&(lessonOn()||tips.cur||", "function tutAny(){ return !!(W.started&&(lessonOn()||!$('#boopDemo').hidden||tips.cur||")  # the boop card is a lesson on screen
rep("if(intro.c||pl.a||br.c||tutLock())return null;", "if(intro.c||pl.a||br.c||tutLock()||!$('#modal').hidden||!$('#meet').hidden||cam.meet||tips.cur)return null;")
open(P, 'w', encoding='utf-8').write(s)
print('v314 applied')

# ---- found in the 24-run scan: more gates ----
s = open(P, encoding='utf-8').read()
EARLY = "(W.stat.blinkBack||0)<2"
# a cat's first boop asks wait for a clear screen: no stray/family/runaway, menu, tip or hint up
rep("if(s.aff>=35&&!c.carried&&!shopForce()&&!wandForce()&&!fairForce()&&!(tips.cur&&tips.cur.kind==='butt')&&",
    "if(s.aff>=35&&!c.carried&&!shopForce()&&!wandForce()&&!fairForce()&&!(tips.cur&&tips.cur.kind==='butt')&&!(EARLY&&(eventOn()||SF.on||!$('#modal').hidden||!!tips.cur||(curHint&&!hintEl.hidden)))&&".replace('EARLY',EARLY))
rep("||!$('#modal').hidden||!$('#meet').hidden||cam.meet||tips.cur)return null;", "||!$('#modal').hidden||!$('#meet').hidden||cam.meet||tips.cur||eventOn()||SF.on)return null;")
# the belly-rub tip waits for boop asks, events, the greeting and hints
rep("function bellyTipFree(){ return !SF.on&&", "function bellyTipFree(){ return !SF.on&&!boopAsk()&&!eventOn()&&$('#meet').hidden&&!(curHint&&!hintEl.hidden)&&")
# strays and runaways don't start while a menu is open or a snapshot is flying
rep("function startDropoff(gift){ if(firstAdopt()||tutQuiet()||(!gift&&tutAny()))return;", "function startDropoff(gift){ if(firstAdopt()||tutQuiet()||(!gift&&(tutAny()||!$('#modal').hidden||SF.on)))return;")
rep("if(!tutQuiet()&&!tutAny()&&!strayHold()&&!W.runaway&&", "if(!tutQuiet()&&!tutAny()&&!strayHold()&&$('#modal').hidden&&!SF.on&&!W.runaway&&")
open(P, 'w', encoding='utf-8').write(s)
print('v314b applied')

# ---- fair results / postcards wait while a cat asks for one of its first boops; a night-bought Adoption Day waits at sunrise for a clear screen ----
s = open(P, encoding='utf-8').read()
rep("  if(cardQ.length&&$('#modal').hidden&&!cam.meet&&", "  if(cardQ.length&&$('#modal').hidden&&!cam.meet&&!boopAsk()&&")
rep("  if(W.postQ.length&&W.postQ[0].t<=W.time&&$('#modal').hidden&&", "  if(W.postQ.length&&W.postQ[0].t<=W.time&&$('#modal').hidden&&!boopAsk()&&")
rep("function showCard(fn){ if(!$('#modal').hidden||", "function showCard(fn){ if(!$('#modal').hidden||boopAsk()||")
rep("if(W.stat.adayWait&&!((W.night||0)>0)){", "if(W.stat.adayWait&&!((W.night||0)>0)&&$('#modal').hidden&&$('#meet').hidden&&!SF.on&&!tutAny()&&!eventOn()){")
open(P, 'w', encoding='utf-8').write(s)
print('v314c applied')

# ---- the 4 s breather after a pop-up is tracked even while the game is paused behind it (the greeting); grayed shop hints wait for events ----
s = open(P, encoding='utf-8').read()
rep("  if(W.started&&!W.paused)update(gdt);", "  if(W.started)uiGapOk(); /* keep the breather clock running behind paused pop-ups */ if(W.started&&!W.paused)update(gdt);")
rep("if(HINT_HOLD.has(h.id)&&evBusy())continue;", "if((HINT_HOLD.has(h.id)||SHOP_FORCE.has(h.id))&&(evBusy()||W.stat.aday))continue; /* guided lessons wait for events, and for Adoption Day to end */")
open(P, 'w', encoding='utf-8').write(s)
print('v314d applied')

# ---- the boop card itself counts as an ask (after the 12-ask cap it can still be up); plain hints step aside when an event starts ----
s = open(P, encoding='utf-8').read()
rep("function boopAsk(){ return (W.stat.blinkBack||0)<2&&(W.stat.gazes||0)<=12&&active().some(c=>c.gaze>0||c.blinkBackT>0); }",
    "function boopAsk(){ return (W.stat.blinkBack||0)<2&&(((W.stat.gazes||0)<=12&&active().some(c=>c.gaze>0||c.blinkBackT>0))||!$('#boopDemo').hidden); }")
rep("  if(curHint){ hintT+=dt; const h=curHint;\n",
    "  if(curHint){ hintT+=dt; const h=curHint;\n"
    "    if(eventOn()&&!['find','pick','laserShop'].includes(h.id)&&!HINT_HOLD.has(h.id)&&!shopForce()){ hintRetry[h.id]=W.time+30; hideHint(); return; } /* a stray, family or runaway comes first */\n")
open(P, 'w', encoding='utf-8').write(s)
print('v314e applied')

# ---- auto snapshots wait out a stray arrival or a runaway ----
s = open(P, encoding='utf-8').read()
rep("&&!uiUp()&&!tutAny()&&!boopAsk(); }", "&&!uiUp()&&!tutAny()&&!boopAsk()&&!(W.dropoff&&!W.dropoff.gift)&&!W.runaway; }")
open(P, 'w', encoding='utf-8').write(s)
print('v314f applied')
