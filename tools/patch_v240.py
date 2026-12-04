"""v240: the first 3 belly offers always come with the bubble, and the cat's stats card never covers it.
- While the bubble is still being taught, a cat only offers its belly (asked-for or a spontaneous happy flop) when
  the bubble can show; otherwise it does something else.
- Safety net: rubbing a belly-up cat while the bubble is still being taught opens the bubble right there.
- A bubble that closed before the player could do anything (under 3 s, no rub) doesn't use up one of the 3.
- The stats card stays hidden for as long as the belly bubble is up (a stroke landing between frames could bring it back)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function lessonOn(){ return !!(intro.c||bt.c||pl.a||br.c); }",
    "function lessonOn(){ return !!(intro.c||bt.c||pl.a||br.c); }\n"
    "function bellyTeach(){ return (W.stat.bellyTipN??(W.stat.bellyTip?1:0))<BELLY_TIPS; } // the belly bubble still has showings left\n"
    "function bellyTipFree(){ return W.started&&!W.paused&&$('#modal').hidden&&!tips.cur&&!lessonOn()&&!tutLock()&&!tutQuiet()&&!firstAdopt()&&!evBusy()&&!shopForce()&&!wandForce()&&!fairForce(); }")
# spontaneous happy flop: while teaching, it comes with the bubble or not at all
rep("if(r<0.43&&s.aff>35&&s.fun>30&&c.age>0.3&&!(lessonOn()&&(c===intro.c||c===bt.c||c===pl.a||c===br.c))){ setState(c,'flop',rand(6,11)); return; }",
    "if(r<0.43&&s.aff>35&&s.fun>30&&c.age>0.3&&!(lessonOn()&&(c===intro.c||c===bt.c||c===pl.a||c===br.c))&&!(s.aff>=75&&bellyTeach()&&!bellyTipFree())){ const tip=s.aff>=75&&bellyTeach()&&c.age>=0.5; setState(c,'flop',tip?30:rand(6,11)); if(tip){ c.offer=true; c.petT=3; showTip('belly',c,BELLY_TIP,999,false); } return; }")
rep("if(!brush&&!W.stat.bellyTip&&(W.stat.good||0)>=10&&s.aff>=75&&c.state==='pet'&&c.age>=0.5&&!lessonOn()&&!tips.cur&&!tutLock()&&!evBusy()&&!shopForce()&&!wandForce()&&!fairForce()){",
    "if(!brush&&!W.stat.bellyTip&&(W.stat.good||0)>=10&&s.aff>=75&&c.state==='pet'&&c.age>=0.5&&bellyTipFree()){")
rep("if(r<0.28&&s.aff>=35&&c.state==='pet'&&!lessonOn()&&W.stat.bellyTip){ const tip=(W.stat.bellyTipN??1)<BELLY_TIPS&&!tips.cur&&!tutLock()&&!evBusy()&&!shopForce()&&!wandForce()&&!fairForce();",
    "if(r<0.28&&s.aff>=35&&c.state==='pet'&&!lessonOn()&&W.stat.bellyTip&&!(bellyTeach()&&!bellyTipFree())){ const tip=bellyTeach();")
# safety net in belly()
rep("  const s=c.s; if(frantic)c.over+=1;\n  { const T=tips.cur;",
    "  const s=c.s; if(frantic)c.over+=1;\n"
    "  if(bellyTeach()&&!(tips.cur&&tips.cur.kind==='belly'&&tips.cur.c===c)&&W.started&&!W.paused&&$('#modal').hidden&&!lessonOn()&&!evBusy()){ /* never a belly rub without the bubble while it's being taught */\n"
    "    endTip(); c.offer=true; c.stT=Math.max(c.stT||0,30); showTip('belly',c,BELLY_TIP,999,false); tips.t=1; }\n"
    "  { const T=tips.cur;")
# refund a bubble the player never got to use
rep("function endTip(){ if(!tips.cur)return;",
    "function endTip(){ if(!tips.cur)return; { const T=tips.cur; if(T.kind==='belly'&&!T.n&&!T.res&&tips.t<3)W.stat.bellyTipN=Math.max(0,(W.stat.bellyTipN||1)-1); }")
# stats card never over the belly bubble
rep("function updateTag(dt){\n",
    "function updateTag(dt){\n  if(tips.cur&&tips.cur.kind==='belly'){ tag.c=null; tag.el.hidden=true; return; } // the belly bubble owns that spot\n")
open(P, 'w', encoding='utf-8').write(s)
print('v240 applied')
