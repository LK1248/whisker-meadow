"""v375: the more-space lesson jumps the queue. Once the meadow is full and the bigger meadow is
affordable (or the bake-sale gift just came), it shows at the next calm second: it no longer waits
out the opening-lesson window, the pause after the last lesson, the 4 s after a card closes, or a
petting session that has paused. It still waits for visitors, a runaway, an open card or menu,
and an active stroke. If a cat leaves while it is up, it can come back later (until skipped)."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

# space can come back if a cat leaves while it is up
rep("label:()=>hIco(IC.expand),done:()=>W.cats.length<LV().cap},",
    "label:()=>hIco(IC.expand),done:()=>W.cats.length<LV().cap,redo:true},")

rep("function updateHints(dt){ giftTick(); toyTick(); tutLockTick(); needTick(dt); calmTick(); paceTick(dt); const gapOk=uiGapOk();",
    """function priHint(){ /* the bigger meadow: shown at the next calm second, ahead of the usual lesson queue */
  if(curHint||hintGap>0||!W.hints||!W.started||W.paused||W.stat.aday)return null;
  if(lessonOn()||firstAdopt()||firstBye()||tips.cur||SF.on||!$('#modal').hidden||!$('#meet').hidden||cam.meet||meetQ.length||cardQ.length||cardUp())return null;
  if(eventOn()||W.runaway||boopAsk()||['stroke','catPending','carry','pinch','itemMove'].includes(P.mode))return null;
  for(const id of ['grow','space']){ const h=HINTS.find(x=>x.id===id); if(h&&!hintDone.has(id)&&!(hintRetry[id]&&W.time<hintRetry[id])&&h.when()&&!(h.done&&h.done()))return h; }
  return null; }
function showHint(h){ curHint=h; hintT=0; hintEl.className='g-'+h.g; { const L=typeof h.label==='function'?h.label():h.label, lb=hintEl.querySelector('.lab'); if(L.startsWith('<'))lb.innerHTML=L; else lb.textContent=L; } hintEl.hidden=false; }
function updateHints(dt){ giftTick(); toyTick(); tutLockTick(); needTick(dt); calmTick(); paceTick(dt); const gapOk=uiGapOk(); { const ph=priHint(); if(ph){ rec('hint','priority '+ph.id); showHint(ph); } }""")
open(p,'w',encoding='utf-8').write(s)
print('patched v375')
s=open(p,encoding='utf-8').read()
a="if(tutQuiet()||intro.c||bt.c||pl.a||br.c||firstAdopt()){ hintEl.hidden=true; return; }"
assert s.count(a)==1
s=s.replace(a,"if((tutQuiet()||intro.c||bt.c||pl.a||br.c||firstAdopt())&&!(curHint&&['space','grow'].includes(curHint.id)&&!lessonOn()&&!firstAdopt())){ hintEl.hidden=true; return; } /* the bigger-meadow lesson may run in the opening-lesson window */")
open(p,'w',encoding='utf-8').write(s); print('patched tutQuiet')
