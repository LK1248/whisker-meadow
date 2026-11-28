"""v210: newborn kittens stay hidden until their introduction, and the play log can explain event timing.
- Births only start when the introduction card could show right away (no lesson, card, event, petting or recent UI).
- While the short birth moment plays, it counts as an event: no family visit, stray or other event can start in it.
  (Before, the adopting family could arrive during it; the adoption lesson then held the kitten's card while the
  kitten was already walking around.)
- If the card still has to wait, the newborns stay out of sight until the card shows them.
- Log: births, introduction cards (queued, held and why, shown), events starting, and a state snapshot at export.
- Developer panel (?dev): a 'Save log' button that downloads the log as a text file."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# the birth moment is an event
rep("function eventOn(){ return !!(W.dropoff&&!W.dropoff.gift)||!!W.family||!!W.runaway||!!cam.meet||meetQ.length>0; }",
    "function eventOn(){ return !!(W.dropoff&&!W.dropoff.gift)||!!W.family||!!W.runaway||!!cam.meet||meetQ.length>0||!!FAM; }")
rep("function famHold(){ return !uiGapOk()||",
    "function famHold(){ return !!FAM||!uiGapOk()||")
# births wait until the card could show at once
rep("function tryFamily(){ if(firstAdopt()||tutQuiet()||tutAny()||cardUp()||cam.meet)return;",
    "function tryFamily(){ if(firstAdopt()||tutQuiet()||tutAny()||cardUp()||cam.meet||eventOn()||lessonBusy()||playerBusy()||petRecent()||!uiGapOk())return;")

# log births
rep("  if(!famMoment(ks,a,b,mid))meet(ks[0],'born',[a,b],ks);",
    "  rec('birth',`${a.name}+${b.name} -> ${ks.map(k=>k.name).join(',')} | ${holdWhy()}`);\n"
    "  if(!famMoment(ks,a,b,mid))meet(ks[0],'born',[a,b],ks);")

# meet: log, and keep newborns out of sight while their card waits
rep("meetQ.push({c,origin,parents,kits}); if(!cam.meet&&!playerBusy()&&!cardUp()&&!lessonBusy()&&!tutAny()&&uiGapOk()&&!petRecent())nextMeet(); }",
    "meetQ.push({c,origin,parents,kits}); const now=!cam.meet&&!playerBusy()&&!cardUp()&&!lessonBusy()&&!tutAny()&&uiGapOk()&&!petRecent();\n"
    "  rec('meetQ',`${origin} ${(kits||[c]).map(k=>k.name).join(',')} ${now?'now':'held: '+holdWhy()}`);\n"
    "  if(!now&&origin==='born')for(const k of kits||[c]){ k.unmet=true; k.away=1e9; k.g.visible=false; } /* not seen until introduced */\n"
    "  if(now)nextMeet(); }")
rep("  W.paused=true; if(!meetSaved)meetSaved=cam.want; cam.meet=m.c;",
    "  for(const k of m.kits||[m.c])if(k.unmet){ k.unmet=false; k.away=0; k.g.visible=true; }\n"
    "  rec('meetShow',`${m.origin} ${(m.kits||[m.c]).map(k=>k.name).join(',')}`);\n"
    "  W.paused=true; if(!meetSaved)meetSaved=cam.want; cam.meet=m.c;")
# a held card that is shown later goes through nextMeet too; log where queued cards get released
rep("function evBusy(){ return eventOn()||cardUp(); }",
    "function evBusy(){ return eventOn()||cardUp(); }\n"
    "// why events are being held right now (for the play log)\n"
    "function holdWhy(){ const r=[]; try{ const L=recLesson(); if(L!=='free')r.push('lesson='+L); if(cardUp())r.push('card'); if(cam.meet)r.push('meet'); if(meetQ.length)r.push('meetQ='+meetQ.length);\n"
    "  if(FAM)r.push('birthMoment'); if(W.family)r.push('family:'+W.family.state); if(W.dropoff)r.push('stray'); if(W.runaway)r.push('runaway'); if(playerBusy())r.push('playerBusy'); if(petRecent())r.push('petting');\n"
    "  if(!uiGapOk())r.push('uiGap'); if(W.paused)r.push('paused'); }catch(e){ r.push('err'); } return r.join(' ')||'none'; }")

# events starting
rep("function spawnFamily(){ const ready=W.cats.filter(readyHome); if(!ready.length)return; const h=LV().half; rec('family',ready.length?`arrive, ${ready.length} ready`:'arrive, none ready');",
    "function spawnFamily(){ const ready=W.cats.filter(readyHome); if(!ready.length)return; const h=LV().half; rec('family',`arrive, ${ready.length} ready | ${holdWhy()}`);")

# export: add a snapshot of the current state at the end
rep("function recText(){ recSave(); return 'Whisker Meadow play log  (wall s since session start | game time | event | detail)\\n'+REC.L.map(r=>r.join('\\t')).join('\\n'); }",
    "function recSnap(){ try{ return ['--- snapshot at export ---','game time '+(W.time||0).toFixed(1)+' | stars '+(W.stars||0)+' | homes '+W.homes.length+' | pace '+(W.stat.pace||1).toFixed(2),\n"
    "    'lesson: '+recLesson()+' | held by: '+holdWhy()+' | meetQ: '+meetQ.map(m=>m.origin+':'+(m.kits||[m.c]).map(k=>k.name).join(',')).join(' ; '),\n"
    "    ...W.cats.map(c=>`cat ${c.name} ${c.origin||''} age=${(c.age||0).toFixed(2)} love=${Math.round(c.s.aff)} state=${c.state}${c.unmet?' UNMET':''}${c.away>0&&!c.unmet?' away':''}${c.g.visible?'':' hidden'}`)].join('\\n'); }catch(e){ return 'snapshot failed: '+e; } }\n"
    "function recText(){ recSave(); return 'Whisker Meadow play log  (wall s since session start | game time | event | detail)\\n'+REC.L.map(r=>r.join('\\t')).join('\\n')+'\\n'+recSnap(); }\n"
    "function recDownload(){ const b=new Blob([recText()],{type:'text/plain'}), a=document.createElement('a'), d=new Date(); a.href=URL.createObjectURL(b); a.download=`whisker-meadow-log-${d.toISOString().slice(0,16).replace(/[:T]/g,'-')}.txt`; document.body.appendChild(a); a.click(); setTimeout(()=>{ URL.revokeObjectURL(a.href); a.remove(); },1000); }")

# developer panel: save the log
rep("    ['Expand',()=>{ if(W.level<LEVELS.length-1){ W.stars=Math.max(W.stars||0,5); expand(); } }]];",
    "    ['Expand',()=>{ if(W.level<LEVELS.length-1){ W.stars=Math.max(W.stars||0,5); expand(); } }],['Save log',()=>{ rec('devSaveLog'); recDownload(); }]];")
rep("window.__wm={buttTap,", "window.__wm={birth,meetQ,holdWhy,recText,buttTap,")
open(P, 'w', encoding='utf-8').write(s)
print('v210 applied')
