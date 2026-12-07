"""v318: purr vibration (Android). While the hand is on a purring cat the phone gives a very light 25 Hz buzz,
slowly alternating between two gentle levels (faked with pulse width: the web can't set amplitude).
Vibration On/Off sits next to Music in the settings; saved."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep('"Music": ["מוזיקה", "Musique", "Музыка", "Musica", "음악", "音楽"]',
    '"Music": ["מוזיקה", "Musique", "Музыка", "Musica", "음악", "音楽"], "Vibration": ["רטט", "Vibration", "Вибрация", "Vibrazione", "진동", "振動"]')

# purr buzz: every 1.2 s queue a 1.2 s pattern of 40 ms cycles; levels alternate low / a touch stronger
rep("  let purr=0; for(const c of W.cats)if(c.away<=0)purr=Math.max(purr,c.purr*(handOn(c)?1:0.3)); Snd.purr(purr*0.9);\n}",
    "  let purr=0, hp=0; for(const c of W.cats)if(c.away<=0){ purr=Math.max(purr,c.purr*(handOn(c)?1:0.3)); if(handOn(c))hp=Math.max(hp,c.purr); } Snd.purr(purr*0.9); purrBuzz(hp,dt);\n}\n"
    "const VIB={on:true,t:0,lv:1,go:false}; try{ VIB.on=localStorage.getItem('wm_vib')!=='0'; }catch(e){}\n"
    "function purrBuzz(hp,dt){ const want=VIB.on&&!!navigator.vibrate&&P.type!=='mouse'&&hp>0.35&&!document.hidden;\n"
    "  if(!want){ if(VIB.go){ VIB.go=false; try{ navigator.vibrate(0); }catch(e){} } return; }\n"
    "  VIB.t-=dt; if(VIB.go&&VIB.t>0)return; VIB.go=true; VIB.t=1.2; VIB.lv^=1; const on=VIB.lv?6:4, pat=[]; /* lowest, then the next level up */\n"
    "  for(let i=0;i<30;i++)pat.push(on,40-on); pat.pop(); try{ navigator.vibrate(pat); }catch(e){} }")
rep("else if(W.paused){ Snd.purr(0); hintEl.hidden=true; }",
    "else if(W.paused){ Snd.purr(0); purrBuzz(0,dt); hintEl.hidden=true; }")

# setting row
rep("<div class=\"hrow\"><span>Music</span><button id=\"sMus\">${Snd.musicOn?'On':'Off'}</button></div>",
    "<div class=\"hrow\"><span>Music</span><button id=\"sMus\">${Snd.musicOn?'On':'Off'}</button></div>${navigator.vibrate?`<div class=\"hrow\"><span>Vibration</span><button id=\"sVib\">${VIB.on?'On':'Off'}</button></div>`:''}")
rep("$('#bMusic').classList.toggle('off',!Snd.musicOn); };\n  document.querySelectorAll('[data-tab]')",
    "$('#bMusic').classList.toggle('off',!Snd.musicOn); };\n"
    "  if($('#sVib'))$('#sVib').onclick=()=>{ VIB.on=!VIB.on; try{ localStorage.setItem('wm_vib',VIB.on?'1':'0'); }catch(e){} $('#sVib').textContent=VIB.on?'On':'Off'; if(VIB.on&&navigator.vibrate)try{ navigator.vibrate([5,35,5,35,5]); }catch(e){} };\n"
    "  document.querySelectorAll('[data-tab]')")
rep("__wm={thClamp,", "__wm={thClamp,purrBuzz,VIB,ptr:P,")
open(P, 'w', encoding='utf-8').write(s)
print('v318 applied')
