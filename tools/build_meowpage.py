"""Build all-meows.html: every meow in the game, played by the game's own sound code, to pick out bad ones."""
import io
import re

s = io.open('whisker-meadow.html', encoding='utf-8').read()


def cut(a, b):
    i = s.index(a)
    return s[i:s.index(b, i)]


clips = cut('const MEOWS=[', 'const Snd={')
mew = cut('  mew(p,loud,u,t0){', '  chirp(){')
n = len(re.findall(r'^(?:const MEOWS=)?\[+[\d.]+,"', clips, re.M))
page = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>All the meows</title>
<meta name="claude:search" content="A sound page that plays every cat meow used in the Whisker Meadow game, each at the pitches the game uses, with real recordings to compare for the kitten, so favourites can be marked. Green meadow, rounded buttons. Also known as a meow soundboard.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&family=Nunito:wght@600;700&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#bfe58f,#1f3323);--card:light-dark(#fffaf2,#2c2521);--ink:light-dark(#4a3426,#fbeedd);--sub:light-dark(#75604f,#d0bba6);--pink:#d63b6c;--btn:light-dark(#f3e4d0,#46392f)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:600 16px/1.5 Nunito,sans-serif}
main{max-width:720px;margin:auto;padding:28px 16px 120px}
h1{font:700 clamp(32px,8vw,46px)/1.05 Fredoka,sans-serif;margin:0 0 8px}
p{margin:0 0 20px}
section{background:var(--card);border-radius:24px;padding:16px;margin:0 0 14px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px 14px;align-items:center}
section.bad{outline:4px solid var(--pink)}
button{font:700 16px Fredoka,sans-serif;color:var(--ink);background:var(--btn);border:0;border-radius:16px;min-height:46px;padding:8px 14px;cursor:pointer}
button:focus-visible{outline:3px solid #2f7fd0;outline-offset:2px}
.play{width:68px;height:68px;border-radius:50%;background:var(--pink);color:#fff;font-size:26px;padding:0}
.on{box-shadow:0 0 0 5px light-dark(#ffb3c8,#8a3553)}
h2{font:700 24px/1.1 Fredoka,sans-serif;margin:0}small{color:var(--sub);font-size:14px}
.row{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:8px}.row button{flex:1 1 90px}
.mark{flex-basis:100%!important;background:none;border:2px solid var(--btn)}
.bad .mark{background:var(--pink);border-color:var(--pink);color:#fff}
footer{position:fixed;inset:auto 0 0;background:var(--card);padding:14px 16px;text-align:center;font:700 18px Fredoka,sans-serif;box-shadow:0 -4px 18px #0002}
</style></head><body><main>
<h1>All the meows</h1>
<p>The big button plays a meow at its normal pitch. The game also shifts the pitch with the cat's mood, so try the others too. Kitten A, B and C are real recordings to compare with the kitten sound in the game now. Mark the ones you like.</p>
<div id="list"></div></main><footer id="sum" aria-live="polite">Nothing marked yet</footer>
<script>
""" + clips + """const S={ac:null,sfx:null,
""" + mew + """};
{ const N=__N__, KEY='wm_meow_marks2'; let marks=[]; try{ marks=JSON.parse(localStorage.getItem(KEY)||'[]'); }catch(e){}
  /* [name, pitch, loudness, urgency]: the settings the game uses */
  const MOODS=[['Normal',1,.8,0],['Grumpy',.78,.9,0],['Happy',1.3,.8,0],['Calling, lost',1.3,1.1,1]];
  let src=null;
  const start=()=>{ if(!S.ac){ S.ac=new (window.AudioContext||window.webkitAudioContext)(); S.sfx=S.ac.createGain(); S.sfx.gain.value=3; S.sfx.connect(S.ac.destination); RealMeow.load(S.ac); } S.ac.resume(); };
  const play=(i,m,b)=>{ start(); const [,p,l,u]=MOODS[m]; if(i<N){ const all=RealMeow.b; RealMeow.b=[all[i]]; RealMeow.last=-1; RealMeow.play(S,p,l,u,0); RealMeow.b=all; } else if(i===N)S.mew(p,l,u,0); else kitten(i-N-1,p,l,u);
    b.classList.add('on'); setTimeout(()=>b.classList.remove('on'),900); };
  /* a real meow played faster and higher, to try as the kitten's voice */
  const kitten=(k,p,l,u)=>{ const ac=S.ac, m=RealMeow.b[k], t=ac.currentTime+.01, rate=Math.pow(Math.max(.75,Math.min(1.35,p)),.8)*1.45, use=Math.min(m.buf.duration,(u>.05?.6:.75)*rate), d=use/rate, v=m.k*l*.75, a=ac.createBufferSource(), g=ac.createGain(); a.buffer=m.buf; a.playbackRate.value=rate; g.gain.setValueAtTime(0,t); g.gain.linearRampToValueAtTime(v,t+.025); g.gain.setValueAtTime(v,t+d-.14); g.gain.linearRampToValueAtTime(0,t+d); a.connect(g); g.connect(S.sfx); a.start(t,0,use); a.stop(t+d+.03); };
  const name=i=>i<N?'Meow '+(i+2):i===N?'Kitten now':'Kitten '+'ABC'[i-N-1];
  const about=i=>i<N?'Real recording, grown cats':i===N?'Made-up mew, in the game today':'Real: meow '+(i-N+1)+', higher and shorter';
  const list=document.getElementById('list'), sum=document.getElementById('sum');
  list.innerHTML=Array.from({length:2*N+1},(_,i)=>`<section data-i="${i}"><button class="play" data-m="0" aria-label="Play ${name(i)}">&#9654;</button><div><h2>${name(i)}</h2><small>${about(i)}</small></div><div class="row">${MOODS.slice(1).map((m,k)=>`<button data-m="${k+1}">${m[0]}</button>`).join('')}<button class="mark">I like this one</button></div></section>`).join('');
  const show=()=>{ for(const s of list.children){ const on=marks.includes(+s.dataset.i); s.classList.toggle('bad',on); s.querySelector('.mark').textContent=on?'Liked (tap to undo)':'I like this one'; s.querySelector('.mark').setAttribute('aria-pressed',on); } sum.textContent=marks.length?'Tell Claude: I like '+marks.slice().sort().map(name).join(', '):'Nothing marked yet'; };
  list.onclick=e=>{ const b=e.target.closest('button'); if(!b)return; const i=+b.closest('section').dataset.i; if(b.classList.contains('mark')){ marks=marks.includes(i)?marks.filter(x=>x!==i):[...marks,i]; try{ localStorage.setItem(KEY,JSON.stringify(marks)); }catch(e){} show(); } else play(i,+b.dataset.m,b); };
  show(); }
</script></body></html>
"""
assert n == 3, n
io.open('all-meows.html', 'w', encoding='utf-8').write(page.replace('__N__', str(n)))
print('all-meows.html', n, 'recordings')
