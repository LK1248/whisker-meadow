"""v304 (part 2): while the boop card is still being taught (fewer than 2 boops back) and a cat is slow-blinking for a
boop, no other lesson starts - not the pair lesson, the brush lesson, the tip bubbles, or any hint."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function earlyDone(){", "function boopAsk(){ return (W.stat.blinkBack||0)<2&&active().some(c=>c.gaze>0||c.blinkBackT>0); } /* a cat is asking for a boop while boops are still being taught */\nfunction earlyDone(){")
rep("if(brushReady()&&uiGapOk()&&!petRecent())startBrushTut();", "if(brushReady()&&uiGapOk()&&!petRecent()&&!boopAsk())startBrushTut();")
rep("if(pairReady()&&uiGapOk()&&!petRecent())startPairTut();", "if(pairReady()&&uiGapOk()&&!petRecent()&&!boopAsk())startPairTut();")
rep("if(!tips.cur){ if(busy||!W.stat.brushTut||curHint||hintGap>0||!uiGapOk()||petRecent())return;",
    "if(!tips.cur){ if(busy||!W.stat.brushTut||curHint||hintGap>0||!uiGapOk()||petRecent()||boopAsk())return;")
rep("if((SHOP_FORCE.has(h.id)||HINT_HOLD.has(h.id))&&active().some(c=>c.gaze>0||c.blinkBackT>0))continue; /* not while a cat is asking for a boop */",
    "if(((SHOP_FORCE.has(h.id)||HINT_HOLD.has(h.id))&&active().some(c=>c.gaze>0||c.blinkBackT>0))||boopAsk())continue; /* not while a cat is asking for a boop */")
s = s.replace("window.__wm={", "window.__wm={boopAsk,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v304b applied')
