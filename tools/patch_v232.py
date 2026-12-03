"""v232: the belly bubble stays while the player tries.
- Big love: each good belly rub gives the 'big love -> big heart' row a small pulse; after 3 good rubs the bubble fades.
  The guiding hand goes away after the first rub. If the player stops rubbing for 8 s the bubble fades anyway.
- Small love: the cat scratches and runs off, but the bubble stays where it was for 2 s with the
  'small love -> claws' row pulsing and the other row dimmed, so the player sees why."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("const BELLY_TIP=`<svg viewBox=\"0 0 160 84\">${loveIco(4,2,36)}${ARROW(20)}${HEART(104,18,1.6)}<g class=\"row2\">",
    "const BELLY_TIP=`<svg viewBox=\"0 0 160 84\"><g class=\"row1\">${loveIco(4,2,36)}${ARROW(20)}${HEART(104,18,1.6)}</g><g class=\"row2\">")
rep("@keyframes tipPulse{50%{transform:scale(1.22)}}",
    "@keyframes tipPulse{50%{transform:scale(1.22)}}#tip .row1,#tip .row2{transition:opacity .25s}#tip .row1.pop{animation:tipPop .7s ease-in-out;transform-box:fill-box;transform-origin:center}@keyframes tipPop{40%{transform:scale(1.14)}}#tip.hl1 .row2,#tip.hl2 .row1{opacity:.3}")
rep("{ const T=tips.cur; if(T&&T.kind==='belly'&&T.c===c&&!T.res&&tips.t<1)return; /* the stroke that started the lesson doesn't count */ if(T&&T.kind==='belly'&&T.c===c&&!T.res){ T.res=s.aff>=75?'ok':'scratch'; T.dur=tips.t+(T.res==='ok'?1.8:1.35); $('#ghost').hidden=true; if(T.res==='scratch'){ const r2=$('#tip .row2'); if(r2)r2.classList.add('pulse'); } } }",
    "{ const T=tips.cur; if(T&&T.kind==='belly'&&T.c===c&&!T.res&&tips.t<1)return; /* the stroke that started the lesson doesn't count */\n"
    "    if(T&&T.kind==='belly'&&T.c===c&&!T.res){ const el=$('#tip'); $('#ghost').hidden=true;\n"
    "      if(s.aff>=75){ T.n=(T.n||0)+1; T.lastRub=tips.t; el.classList.add('hl1'); const r1=$('#tip .row1'); if(r1){ r1.classList.remove('pop'); void el.offsetWidth; r1.classList.add('pop'); } if(T.n>=3){ T.res='ok'; T.dur=tips.t+1.4; } } /* 3 good rubs, a pulse each */\n"
    "      else { T.res='scratch'; T.dur=tips.t+2; T.fix=true; el.classList.add('hl2'); const r2=$('#tip .row2'); if(r2)r2.classList.add('pulse'); } } } /* bubble holds still while the cat runs off */")
rep("(T.kind==='belly'&&!T.res&&c.state!=='flop')", "(T.kind==='belly'&&!T.res&&(c.state!=='flop'||(T.n&&tips.t-T.lastRub>8)))")
rep("    if(tips.t>0.8){ const gh=$('#ghost'); if(gh.hidden){", "    if(tips.t>0.8&&!T.n){ const gh=$('#ghost'); if(gh.hidden){")
rep("if(T.kind==='belly'&&!T.res){ c.stT=", "if(T.kind==='belly'&&!T.res){ c.stT=")
rep("  const top=toScreen(c.g.position.clone().setY(1.35*c.g.scale.x+0.45)); if(!top.ok)return; const el=$('#tip'), w=el.offsetWidth, hh=el.offsetHeight;\n"
    "  el.style.transform=`translate(${clamp(top.x-w/2,8,innerWidth-w-8)}px,${clamp(top.y-hh,60,innerHeight-hh-90)}px)`;",
    "  const top=toScreen(c.g.position.clone().setY(1.35*c.g.scale.x+0.45)), el=$('#tip'); if(!top.ok&&!(T.fix&&T.tr))return; const w=el.offsetWidth, hh=el.offsetHeight;\n"
    "  if(!(T.fix&&T.tr))T.tr=`translate(${clamp(top.x-w/2,8,innerWidth-w-8)}px,${clamp(top.y-hh,60,innerHeight-hh-90)}px)`; el.style.transform=T.tr;")
rep("tips.cur=null; $('#tip').hidden=true;", "tips.cur=null; $('#tip').hidden=true; $('#tip').classList.remove('hl1','hl2');")
rep("window.__wm={DM,", "window.__wm={belly,showTip,tips,BELLY_TIP,DM,")
open(P, 'w', encoding='utf-8').write(s)
print('v232 applied')
