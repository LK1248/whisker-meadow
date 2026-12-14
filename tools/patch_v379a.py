"""v379a: lessons wait 2 s after petting, block events while up (+1.5 s), cards wait behind lessons, interrupted tips/hints come back, lesson log"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep("const UI_GAP=4, PET_GAP=4;","const UI_GAP=4, PET_GAP=2; let petUpT=-99; /* lessons wait 2 s after the finger leaves a cat */")
rep("const t=W.time-PET_GAP; return W.cats.some(c=>","const t=W.time-PET_GAP; if(petUpT>t)return true; return W.cats.some(c=>")
rep("addEventListener('pointerup',e=>{ if(!W.started||e.target!==canvas)return; rec('up'","addEventListener('pointerup',e=>{ if(!W.started||e.target!==canvas)return; if(['stroke','catPending','carry'].includes(P.mode))petUpT=W.time; rec('up'")
rep("function tutAny(){ return !!(W.started&&((W.runaway&&W.runaway.must&&!W.runaway.looking)||lessonOn()||!$('#boopDemo').hidden||tips.cur||shopForce()||wandForce()||fairForce()||firstAdopt()||(curHint&&HINT_HOLD.has(curHint.id)))); }",
"function lessonUp(){ return !!(W.started&&((W.runaway&&W.runaway.must&&!W.runaway.looking)||lessonOn()||!$('#boopDemo').hidden||tips.cur||shopForce()||wandForce()||fairForce()||firstAdopt()||(curHint&&(HINT_HOLD.has(curHint.id)||!hintEl.hidden)))); }\n"
"let lessonOffT=-99; const LESSON_TAIL=1.5; /* a lesson on screen holds strays, families, runaways, meetings and cards, and for a moment after it ends */\n"
"function tutAny(){ if(lessonUp()){ lessonOffT=W.time; return true; } return !!W.started&&W.time-lessonOffT<LESSON_TAIL; }")
rep("function evBusy(){ return eventOn()||cardUp(); }","function evBusy(){ return eventOn()||cardUp(); }\nfunction eventVis(){ return !!(W.dropoff&&!W.dropoff.gift)||!!W.family||!!W.runaway||!!cam.meet||!!FAM; } /* an event actually happening (a queued meeting doesn't count) */")
# cards wait behind lessons
rep("function showCard(fn){ if(!$('#modal').hidden||boopAsk()||cam.meet||cardQ.length||!uiGapOk()||petRecent()){ cardQ.push(fn); return; }",
    "function showCard(fn){ if(!$('#modal').hidden||boopAsk()||cam.meet||cardQ.length||!uiGapOk()||petRecent()||tutAny()){ if(tutAny())rec('card','held: lesson'); cardQ.push(fn); return; }")
rep("if(cardQ.length&&$('#modal').hidden&&!cam.meet&&!boopAsk()&&!W.paused&&uiGapOk()&&!petRecent()){","if(cardQ.length&&$('#modal').hidden&&!cam.meet&&!boopAsk()&&!W.paused&&uiGapOk()&&!petRecent()&&!tutAny()){")
rep("&&!cardQ.length&&!W.paused&&!tutQuiet()&&uiGapOk()&&!petRecent()){ const pq=W.postQ.shift()","&&!cardQ.length&&!W.paused&&!tutQuiet()&&!tutAny()&&uiGapOk()&&!petRecent()){ const pq=W.postQ.shift()")
# hints: only a real event cuts in, and the hint comes back soon after
rep("if(eventOn()&&!['find','pick','laserShop','calm'].includes(h.id)&&!HINT_HOLD.has(h.id)&&!shopForce()){ hintRetry[h.id]=W.time+30; hideHint(); return; }",
    "if(eventVis()&&!['find','pick','laserShop','calm'].includes(h.id)&&!HINT_HOLD.has(h.id)&&!shopForce()){ hintRetry[h.id]=W.time+8; hideHint('cut: event'); return; }")
rep("if(W.runaway&&h.id!=='find')continue;","if(W.runaway&&h.id!=='find')continue; if(eventVis()&&!['find','pick','laserShop','calm'].includes(h.id))continue; /* back once the event is over */")
rep("function hideHint(){ curHint=null;","function hideHint(why){ if(curHint)rec('lesson',`hint ${curHint.id} end ${why||'done'} ${hintT.toFixed(1)}s`); curHint=null;")
rep("if(h.auto&&hintT>h.auto){ PACE.res='skip'; if(!h.again)hintDone.add(h.id); else hintRetry[h.id]=W.time+20; hideHint(); return; }","if(h.auto&&hintT>h.auto){ PACE.res='skip'; if(!h.again)hintDone.add(h.id); else hintRetry[h.id]=W.time+20; hideHint('auto'); return; }")
rep("PACE.res='slow'; hintRetry[h.id]=W.time+50; hideHint(); return; }","PACE.res='slow'; hintRetry[h.id]=W.time+50; hideHint('timeout'); return; }")
rep("curHint=h; hintT=0; hintEl.className='g-'+h.g;","curHint=h; hintT=0; rec('lesson','hint '+h.id+' show'); hintEl.className='g-'+h.g;",2)
rep("if(eventOn()||W.runaway||boopAsk()||['stroke','catPending','carry','pinch','itemMove'].includes(P.mode))return null;","if(petRecent()||eventOn()||W.runaway||boopAsk()||['stroke','catPending','carry','pinch','itemMove'].includes(P.mode))return null;")
# tips
rep("function updateTips(dt){ const busy=evBusy()||tutQuiet()","function updateTips(dt){ const busy=eventVis()||(cardOpen&&!$('#modal').hidden)||tutQuiet()")
rep("if(!tips.cur){ if(busy||","if(!tips.cur){ if(busy||cardQ.length||meetQ.length||")
rep("if((T.kind==='belly'?(bellyBusy()||lessonOn()||!W.started||W.paused||!$('#modal').hidden):busy)||c.away>0||c.carried||c.outside||",
    "if((T.kind==='belly'?(bellyBusy()||lessonOn()||!W.started||W.paused||!$('#modal').hidden):busy)||c.away>0||c.carried||c.outside){ endTip('cut'); return; } /* interrupted: it comes back later */ if(")
rep("(T.kind==='butt'&&c.buttKnown&&tips.t>1.5)){ endTip(); return; }","(T.kind==='butt'&&c.buttKnown&&tips.t>3)){ endTip(); return; }")
rep("tips.cur={kind,c,dur,tap};","tips.cur={kind,c,dur,tap,first:!W.stat[kind+'Tip']}; rec('lesson','tip '+kind+' show '+c.name);")
rep("function endTip(){ if(!tips.cur)return;","function endTip(why){ if(!tips.cur)return; rec('lesson',`tip ${tips.cur.kind} end ${why||'done'} ${tips.t.toFixed(1)}s`); if(why==='cut'&&tips.cur.first&&tips.cur.kind!=='belly'){ W.stat[tips.cur.kind+'Tip']=0; if(tips.cur.kind==='flea')W.stat.fleaAgain=0; } /* never really seen: teach it again */")
# guided lessons: don't barge into a hint on screen; log their ends
rep("if(!force&&(bt.c||intro.c||pl.a||firstAdopt()||tutLock()||evBusy()||tips.cur||","if(!force&&(bt.c||intro.c||pl.a||firstAdopt()||tutLock()||evBusy()||tips.cur||(curHint&&!hintEl.hidden&&curHint.id!=='blink')||")
rep("function endBlinkTut(ok){ const c=bt.c; if(!c)return;","function endBlinkTut(ok){ const c=bt.c; if(!c)return; rec('lesson',`blink ${c.name} end ${ok?'done':bt.skipped?'skipped':'cut'} ${bt.t.toFixed(1)}s`);")
rep("function endPairTut(ok){ const {a,b}=pl; if(!a)return;","function endPairTut(ok){ const {a,b}=pl; if(!a)return; rec('lesson',`pair end ${ok?'done':'cut/skip'} ${(pl.t||0).toFixed(1)}s`);")
rep("function endBrushTut(ok){ const c=br.c; if(!c)return;","function endBrushTut(ok){ const c=br.c; if(!c)return; rec('lesson',`brush end ${ok?'done':'cut/skip'}`);")
open(p,'w',encoding='utf-8').write(s); print('patched v379a')
s=open(p,encoding='utf-8').read()
rep("const c=br.c; if(c.away>0||c.outside||c.leaving||c.carried){ endBrushTut(false)","const c=br.c; if(c.away>0||c.outside||c.leaving||c.carried){ endBrushTut('cut')")
rep("if([a,b].some(c=>c.away>0||c.outside||c.leaving)){ endPairTut(false)","if([a,b].some(c=>c.away>0||c.outside||c.leaving)){ endPairTut('cut')")
rep("rec('lesson',`pair end ${ok?'done':'cut/skip'} ${(pl.t||0).toFixed(1)}s`);","rec('lesson',`pair end ${ok==='cut'?'cut':ok?'done':'skipped'} ${(pl.t||0).toFixed(1)}s`); const cut=ok==='cut'; if(cut)ok=false;")
rep("pl.a=null; pl.done=true; W.stat.pairDone=1; W.stat.pairDoneT=W.time;","pl.a=null; if(!cut){ pl.done=true; W.stat.pairDone=1; } /* cut short by the cats: it comes back */ W.stat.pairDoneT=W.time;")
rep("rec('lesson',`brush end ${ok?'done':'cut/skip'}`);","rec('lesson',`brush end ${ok==='cut'?'cut':ok?'done':'skipped'}`); const cut=ok==='cut'; if(cut)ok=false;")
rep("br.c=null; br.done=true; W.stat.brushTut=1; W.stat.brushTutT=W.time;","br.c=null; if(!cut){ br.done=true; W.stat.brushTut=1; } W.stat.brushTutT=W.time;")
rep("function brushReady(){ return !evBusy()&&!tips.cur&&","function brushReady(){ return !evBusy()&&!tips.cur&&!(curHint&&!hintEl.hidden)&&")
rep("function pairReady(){ return !evBusy()&&!tips.cur&&","function pairReady(){ return !evBusy()&&!tips.cur&&!(curHint&&!hintEl.hidden)&&")
open(p,'w',encoding='utf-8').write(s); print('patched v379a part 2')
