import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
old="hold=${famHold()?1:0}`); }"
assert s.count(old)==1
s=s.replace(old,"hold=${famHold()?1:0} why=${famWhy()}`); }")
old2="function famHold(){"
s=s.replace(old2,"function famWhy(){ const A=!!W.stat.aday, r=[]; if(!uiGapOk())r.push('ui:'+(SF.on?'shop':!$('#modal').hidden?'modal':cam.meet?'meet':lessonOn()?'lesson':tips.cur?'tip-'+tips.cur.kind:curHint?'hint-'+curHint.id:'gap')); if(!A&&W.homes.length&&petRecent())r.push('pet'); if(cardUp())r.push('card'); if(meetQ.length)r.push('meetQ'); if(W.dropoff&&!W.dropoff.gift)r.push('drop'); if(W.runaway)r.push('run'); if(fairForce())r.push('fair'); if(tips.cur)r.push('tip'); if(!A&&W.time-(W.lastEv??-999)<20)r.push('ev20'); if(!W.homes.length&&firstFamHold())r.push('first'); return r.join(',')||'-'; }\n"+old2,1)
io.open(P,'w',encoding='utf-8').write(s)
