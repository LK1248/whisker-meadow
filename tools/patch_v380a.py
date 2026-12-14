"""v380a: pause button under "?" ; paused = darkened screen with a big play button in the middle (tap anywhere or press P to resume)"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep('  <button class="hbtn pill icon" id="bMusic"',
    '  <button class="hbtn pill icon" id="bPause" title="Pause" aria-label="Pause"><svg viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4.2" height="14" rx="1.3"/><rect x="13.8" y="5" width="4.2" height="14" rx="1.3"/></svg></button>\n  <button class="hbtn pill icon" id="bMusic"')
rep('\n<div class="dock pill" id="dock">',
    '\n<div id="pauseOv" hidden><button id="bResume" aria-label="Play"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z" fill="currentColor" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg></button></div>\n<div class="dock pill" id="dock">')
rep('[hidden]{display:none!important}',
    '[hidden]{display:none!important}\n#pauseOv{position:fixed;inset:0;z-index:40;background:rgba(18,22,40,.5);display:flex;align-items:center;justify-content:center;cursor:pointer}#bResume{width:min(36vmin,210px);height:min(36vmin,210px);border-radius:50%;border:0;background:rgba(255,250,242,.95);color:var(--pink);box-shadow:0 10px 40px rgba(0,0,0,.3);cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0 0 0 7%}#bResume svg{width:56%;height:56%}')
rep("function frame(now){ recTick();",
"""let userPaused=false; /* the player's own pause: everything stops, sound too */
function setPause(on){ if(!W.started||on===userPaused)return; userPaused=on; $('#pauseOv').hidden=!on; if(on){ Snd.purr(0); hintEl.hidden=true; if(Snd.ac)Snd.ac.suspend(); } else if(Snd.ac)Snd.ac.resume(); rec('pause',on?'on':'off'); }
$('#bPause').onclick=()=>setPause(true); $('#pauseOv').onclick=()=>setPause(false);
addEventListener('keydown',e=>{ if((e.key==='p'||e.key==='P')&&!e.repeat&&!e.ctrlKey&&!e.metaKey&&$('#modal').hidden)setPause(!userPaused); });
function frame(now){ recTick();""")
rep("last=now; const t=now/1000;\n","last=now; const t=now/1000; if(userPaused){ renderer.render(scene,camera); return; }\n")
rep("if(document.hidden)Snd.ac.suspend(); else Snd.ac.resume(); last=performance.now(); });","if(document.hidden)Snd.ac.suspend(); else if(!userPaused)Snd.ac.resume(); last=performance.now(); });")
rep("const wake=()=>{ if(Snd.ac.state!=='running'){","const wake=()=>{ if(userPaused)return; if(Snd.ac.state!=='running'){")
open(p,'w',encoding='utf-8').write(s); print('patched v380a')
# part 2: the pause button sits right under the "?" button, whatever the screen width
s=open(p,encoding='utf-8').read()
rep("#pauseOv{position:fixed;","#bPause{position:fixed;z-index:5}#pauseOv{position:fixed;")
rep("$('#bPause').onclick=()=>setPause(true);","function placePause(){ const b=$('#bPause'), r=$('#bHints').getBoundingClientRect(); if(!r.width)return; b.style.top=Math.round(r.bottom+6)+'px'; b.style.left=Math.round(r.left+(r.width-b.offsetWidth)/2)+'px'; }\nsetInterval(placePause,400); addEventListener('resize',placePause);\n$('#bPause').onclick=()=>setPause(true);")
open(p,'w',encoding='utf-8').write(s); print('patched v380a part 2')
