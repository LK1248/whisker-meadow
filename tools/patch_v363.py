"""v363: the first runaway is a lesson: everything else waits until the player presses Go look; then the paw prints show at the gate and the camera is free again"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("#missing .fam{display:flex;align-items:center;gap:10px}",
    "#missing .fam{display:flex;align-items:center;gap:10px}#runBlock{position:fixed;inset:0;z-index:5;background:rgba(40,28,50,.22);touch-action:none}#missing.must #mGo{animation:wmPulse 1.1s ease-in-out infinite}")
rep("R.notified=true; W.stat.runNotes=(W.stat.runNotes||0)+1; renderMissing();",
    "R.notified=true; R.must=!W.stat.runLesson; W.stat.runNotes=(W.stat.runNotes||0)+1; renderMissing();")
rep("function renderMissing(){ const el=$('#missing'), R=W.runaway; if(!R||R.c.state==='path'&&R.c.pathEnd==='home'){ el.hidden=true; return; } el.hidden=false;",
    "function runBlock(on){ let b=$('#runBlock'); if(on&&!b){ b=document.createElement('div'); b.id='runBlock'; for(const ev of ['pointerdown','pointermove','pointerup','wheel','touchstart','contextmenu'])b.addEventListener(ev,e=>{ e.stopPropagation(); if(ev!=='pointermove')e.preventDefault(); },{passive:false}); document.body.appendChild(b); } if(b)b.hidden=!on; $('#missing').classList.toggle('must',!!on); } /* first runaway: only Go look can be pressed */\n"
    "function renderMissing(){ const el=$('#missing'), R=W.runaway; if(!R||R.c.state==='path'&&R.c.pathEnd==='home'){ el.hidden=true; runBlock(false); return; } el.hidden=false; runBlock(!!(R.must&&!R.looking));")
rep("$('#mGo').onclick=()=>{ R.looking=true;","$('#mGo').onclick=()=>{ if(R.must){ R.must=false; W.stat.runLesson=1; } R.looking=true;")
rep("function comeHome(c){ const R=W.runaway, h=LV().half; clearTrail(); $('#missing').hidden=true;","function comeHome(c){ const R=W.runaway, h=LV().half; clearTrail(); $('#missing').hidden=true; runBlock(false);")
rep("function tutAny(){ return !!(W.started&&(lessonOn()||","function tutAny(){ return !!(W.started&&((W.runaway&&W.runaway.must&&!W.runaway.looking)||lessonOn()||")
open(p,'w',encoding='utf-8').write(s); print('patched v363')
s=open(p,encoding='utf-8').read()
rep("  const R=W.runaway;\n  if(R){ R.t+=dt;","  const R=W.runaway; if(!R&&document.getElementById('runBlock')&&!$('#runBlock').hidden)runBlock(false); /* never leave the lesson blocker up */\n  if(R){ R.t+=dt;")
open(p,'w',encoding='utf-8').write(s); print('safety')
