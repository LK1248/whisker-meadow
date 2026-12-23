"""One-off: teach the UX bot and driver the 'clueless' and 'petter' players (only follow instructions)."""
import io


def ed(p, prs):
    s = io.open(p, encoding='utf-8').read()
    for a, b in prs:
        assert s.count(a) == 1, (s.count(a), a[:60])
        s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(s)


ed('tools/sim/ux_bot.js', [
    ("function* freeAct(){ const tool=W.tool, cs=visCats(),",
     "function* freeAct(){ if(CFG.passive){ /* clueless: never acts on its own; 'petter' at most strokes a cat with the pet tool */\n"
     "    const vs=visCats(); if(CFG.passive==='petter'&&W.tool==='hand'&&vs.length&&R()<0.35){ yield* stroke(pick(vs),rnd(2,6),'free'); return; } yield Fr(rnd(1,3)); return; }\n"
     "  const tool=W.tool, cs=visCats(),"),
    ("if(R()<CFG.follow*0.8){ const a=hintAct();", "if(R()<(CFG.passive?1:CFG.follow*0.8)){ const a=hintAct();"),
    ("function econTick(){ if(!W.started)return;",
     "const ESEEN={};\nfunction econTick(){ if(!W.started)return; for(const k of ['shows','buys','brush'])if((W.stat[k]||0)!==(ESEEN[k]||0)){ if(k!=='brush'||!(W.stat.brush%5))rec('act',`${k} ${W.stat[k]} $${W.money} lvl ${W.level}`); ESEEN[k]=W.stat[k]; }\n "),
    ("{method:'POST',headers:{'Content-Type':'application/json'},body:", "{method:'POST',mode:'no-cors',body:"),
])
ed('tools/sim/ux_driver.html', [
    ("afk:{follow:0.7", "clueless:{follow:1,explore:0,distract:0,react:1.3,passive:'none',cam:0},petter:{follow:1,explore:0,distract:0.1,react:1.3,passive:'petter',cam:0},afk:{follow:0.7"),
    ("id=`ux_${String(i)", "id=`${q.get('tag')||'ux'}_${String(i)"),
])
print('bot and driver updated')
