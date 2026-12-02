"""v213: the first petting lesson shows how to pet before asking for it, without words.
- Two small looping picture panels float above the first cat once the camera settles:
  right (green check): a hand strokes a cat slowly, the cat purrs, rolls onto its side, and the hand rubs its belly
  while hearts rise. left (red X): a hand rubs a cat fast, its ears go back and tail lashes, it swipes at the hand
  and runs off; a big red X flashes over it.
- The three heart pips become one big heart. It pulses gently once per stroke at the cat's own stroke pace, and each
  time the ring fills it pops up and settles a little bigger and fuller than before (three fills end the lesson)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

CSS = r"""
#pips>svg.big{width:50px;height:50px;min-height:0;padding:0;margin:0;border:0;border-radius:0;background:none;box-shadow:none;transition:none;transform-origin:50% 55%;overflow:visible}#pips>svg.big path{stroke-width:1.6}
#demo{position:fixed;inset:0;pointer-events:none;z-index:6;transition:opacity .8s}
#demo .dp{position:absolute;top:calc(58px + env(safe-area-inset-top,0px));width:min(140px,34vw);background:rgba(255,250,242,.94);border-radius:18px;box-shadow:0 6px 18px rgba(30,20,45,.35);padding:4px}
#demo .dp svg{display:block;width:100%;height:auto}
#demo .badge{position:absolute;right:-8px;top:-8px;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;box-shadow:0 2px 6px rgba(0,0,0,.25)}
#demo .good .badge{background:#5fb35a}#demo .bad .badge{background:#e2574c}
#demo .badge svg{width:18px;height:18px}
#demo g{transform-box:fill-box}#demo .bad{right:calc(50% + 48px)}#demo .good{left:calc(50% + 48px)}body.demoOn #pips{top:calc(100px + env(safe-area-inset-top,0px))}
/* gentle panel: 10 s story */
.dg .loaf{animation:dgLoaf 10s infinite}@keyframes dgLoaf{0%,54%{opacity:1}60%,95%{opacity:0}99%,100%{opacity:1}}
.dg .lie{opacity:0;animation:dgLie 10s infinite}@keyframes dgLie{0%,55%{opacity:0}61%,94%{opacity:1}98%,100%{opacity:0}}
.dg .hsV{animation:dgHsV 10s infinite}@keyframes dgHsV{0%,3%{opacity:0}6%,50%{opacity:1}54%,100%{opacity:0}}
.dg .hs{animation:dgHs 2s infinite ease-in-out}@keyframes dgHs{0%{transform:translate(36px,42px)}62%{transform:translate(86px,46px)}63%,78%{transform:translate(86px,38px);opacity:0}80%{transform:translate(36px,36px);opacity:0}100%{transform:translate(36px,42px);opacity:1}}
.dg .hbV{opacity:0;animation:dgHbV 10s infinite}@keyframes dgHbV{0%,62%{opacity:0}66%,92%{opacity:1}96%,100%{opacity:0}}
.dg .hb{animation:dgHb 1.4s infinite ease-in-out}@keyframes dgHb{0%,100%{transform:translate(56px,57px)}50%{transform:translate(70px,60px)}}
.dg .purr{opacity:0;animation:dgPurr 10s infinite}@keyframes dgPurr{0%,22%{opacity:0}28%,52%{opacity:1}56%,64%{opacity:0}70%,93%{opacity:1}97%,100%{opacity:0}}
.dg .purr path{animation:dgWig .5s infinite alternate ease-in-out}@keyframes dgWig{to{transform:translateY(-1.5px)}}
.dg .hts{opacity:0;animation:dgHts 10s infinite}@keyframes dgHts{0%,64%{opacity:0}68%,93%{opacity:1}97%,100%{opacity:0}}
.dg .ht{animation:dgHt 1.6s infinite ease-out}.dg .ht:nth-child(2){animation-delay:.55s}.dg .ht:nth-child(3){animation-delay:1.1s}
@keyframes dgHt{0%{transform:translateY(0) scale(.6);opacity:0}20%{opacity:1}100%{transform:translateY(-18px) scale(1);opacity:0}}
/* rushed panel: 5 s story */
.db .cat{animation:dbRun 5s infinite}@keyframes dbRun{0%,62%{transform:translateX(0);opacity:1}82%{transform:translateX(70px);opacity:0}96%{transform:translateX(0);opacity:0}100%{opacity:1}}
.db .hsV{animation:dbHsV 5s infinite}@keyframes dbHsV{0%,2%{opacity:0}4%,52%{opacity:1}53%,100%{opacity:0}}
.db .hs{animation:dbHs .34s infinite linear}@keyframes dbHs{0%,100%{transform:translate(36px,42px)}50%{transform:translate(86px,46px)}}
.db .hf{opacity:0;animation:dbHf 5s infinite}@keyframes dbHf{0%,52%{opacity:0;transform:translate(50px,42px)}54%{opacity:1;transform:translate(50px,42px)}66%{opacity:1;transform:translate(16px,14px) rotate(-25deg)}74%,100%{opacity:0;transform:translate(16px,14px)}}
.db .ears{animation:dbEars 5s infinite;transform-origin:50% 100%}@keyframes dbEars{0%,18%{transform:none}28%,70%{transform:scaleY(.45) rotate(8deg)}80%,100%{transform:none}}
.db .tail{animation:dbTail 5s infinite;transform-origin:0% 100%}@keyframes dbTail{0%,20%{transform:none}24%{transform:rotate(-30deg)}28%{transform:rotate(20deg)}32%{transform:rotate(-30deg)}36%{transform:rotate(20deg)}40%{transform:rotate(-30deg)}44%{transform:rotate(20deg)}48%{transform:rotate(-30deg)}52%,100%{transform:none}}
.db .mad{opacity:0;animation:dbMad 5s infinite}@keyframes dbMad{0%,24%{opacity:0}28%,62%{opacity:1}66%,100%{opacity:0}}
.db .paw{opacity:0;animation:dbPaw 5s infinite;transform-origin:100% 100%}@keyframes dbPaw{0%,51%{opacity:0;transform:rotate(30deg)}54%{opacity:1;transform:rotate(-20deg)}60%{opacity:1;transform:rotate(-35deg)}63%,100%{opacity:0}}
.db .scr{opacity:0;animation:dbScr 5s infinite}@keyframes dbScr{0%,54%{opacity:0}56%,68%{opacity:1}74%,100%{opacity:0}}
.db .bigx{opacity:0;animation:dbX 5s infinite}@keyframes dbX{0%,63%{opacity:0}66%,72%{opacity:1}75%{opacity:.25}78%,84%{opacity:1}87%{opacity:.25}90%,94%{opacity:1}98%,100%{opacity:0}}
"""

rep("#pips>svg.on{transform:scale(1.25)}#pips>svg.on path{fill:#ff6f99}",
    "#pips>svg.on{transform:scale(1.25)}#pips>svg.on path{fill:#ff6f99}" + CSS.replace("\n", ""))

rep('<div id="pips" hidden></div>', '<div id="pips" hidden></div><div id="demo" hidden></div>')

JS = r"""
// first petting lesson: two wordless picture stories above the cat (gentle = right, rushed = left)
const DEMO_HAND=()=>HAND_SVG.replace(/id="h(Scr|Aid)"/g,'');
function demoCat(cls,extra){ return `<g class="${cls}"><ellipse cx="66" cy="84" rx="38" ry="5" fill="rgba(74,52,38,.12)"/>
  <g class="tail"><path d="M94 70 Q112 66 108 48" fill="none" stroke="#e8954a" stroke-width="7" stroke-linecap="round"/></g>
  <ellipse cx="64" cy="66" rx="32" ry="17" fill="#f2a65a"/><path d="M52 52 Q54 60 52 68M64 50 Q66 58 64 68M76 52 Q78 60 76 68" stroke="#e08a3c" stroke-width="3" fill="none" stroke-linecap="round"/>
  <ellipse cx="44" cy="80" rx="7" ry="4" fill="#f7c48e"/><ellipse cx="80" cy="80" rx="7" ry="4" fill="#f7c48e"/>
  <g class="ears"><path d="M19 44 L22 26 L33 38Z M35 38 L44 26 L47 44Z" fill="#f2a65a"/><path d="M22 40 L23 31 L29 37Z M38 37 L43 31 L44 40Z" fill="#ffb3c4"/></g>
  <circle cx="33" cy="50" r="15" fill="#f2a65a"/><ellipse cx="33" cy="56" rx="8" ry="5.5" fill="#fff6ea"/>
  <ellipse cx="27" cy="48" rx="2" ry="2.6" fill="#3a2a20"/><ellipse cx="39" cy="48" rx="2" ry="2.6" fill="#3a2a20"/><path d="M31 54 L35 54 L33 56Z" fill="#e67d8f"/>${extra||''}</g>`; }
const DEMO_GOOD=`<svg viewBox="0 0 120 96" class="dg">
  <g class="loaf">${demoCat('cat')}</g>
  <g class="lie"><ellipse cx="66" cy="86" rx="44" ry="5" fill="rgba(74,52,38,.12)"/>
    <path d="M100 76 Q112 80 118 74" fill="none" stroke="#e8954a" stroke-width="7" stroke-linecap="round"/>
    <path d="M44 64 L24 52 M48 66 L30 60 M88 66 L108 56 M84 68 L104 66" stroke="#f2a65a" stroke-width="8" stroke-linecap="round"/>
    <ellipse cx="66" cy="72" rx="34" ry="13" fill="#f2a65a"/><ellipse cx="64" cy="66" rx="22" ry="7" fill="#fff6ea"/>
    <circle cx="26" cy="72" r="14" fill="#f2a65a"/><path d="M15 64 L12 52 L22 60Z M30 59 L38 50 L37 63Z" fill="#f2a65a"/>
    <path d="M18 70 q3 2 6 0 M28 70 q3 2 6 0" stroke="#3a2a20" stroke-width="1.6" fill="none" stroke-linecap="round"/><ellipse cx="25" cy="77" rx="6" ry="4" fill="#fff6ea"/></g>
  <g class="purr"><path d="M8 30 q3 -3 6 0 t6 0" stroke="#c98a5c" stroke-width="1.8" fill="none" stroke-linecap="round"/><path d="M4 38 q3 -3 6 0 t6 0" stroke="#c98a5c" stroke-width="1.8" fill="none" stroke-linecap="round"/></g>
  <g class="hts">${[0,1,2].map(i=>`<path class="ht" transform-origin="${54+i*9} 52" d="M${54+i*9} 54 s-4 -2.6 -4 -5.4 a2.2 2.2 0 0 1 4 -1.3 a2.2 2.2 0 0 1 4 1.3 c0 2.8 -4 5.4 -4 5.4z" fill="#ff6f99"/>`).join('')}</g>
  <g class="hsV"><g class="hs"><g transform="translate(-14 -14) scale(.44)">${DEMO_HAND()}</g></g></g>
  <g class="hbV"><g class="hb"><g transform="translate(-14 -14) scale(.44)">${DEMO_HAND()}</g></g></g></svg>`;
const DEMO_BAD=`<svg viewBox="0 0 120 96" class="db">
  ${demoCat('cat',`<g class="mad"><path d="M50 22 l4 6 l3 -5 l3 6" stroke="#e2574c" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
    <g class="paw"><path d="M22 58 Q10 46 8 34" stroke="#f2a65a" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M4 31 l-3 -4 M8 30 l0 -5 M12 31 l3 -4" stroke="#7a5a48" stroke-width="1.6" stroke-linecap="round"/></g>`)}
  <g class="scr"><path d="M2 8 L18 26 M8 4 L24 22 M14 2 L30 18" stroke="#d81e3a" stroke-width="2.6" stroke-linecap="round"/></g>
  <g class="hsV"><g class="hs"><g transform="translate(-14 -14) scale(.44)">${DEMO_HAND()}</g></g></g>
  <g class="hf"><g transform="translate(-14 -14) scale(.44)">${DEMO_HAND()}</g></g>
  <g class="bigx"><path d="M28 14 L92 82 M92 14 L28 82" stroke="#e2574c" stroke-width="11" stroke-linecap="round"/></g></svg>`;
const DEMO_OK='<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const DEMO_NO='<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/></svg>';
function demoShow(){ const d=$('#demo'); d.innerHTML=`<div class="dp bad">${DEMO_BAD}<div class="badge">${DEMO_NO}</div></div><div class="dp good">${DEMO_GOOD}<div class="badge">${DEMO_OK}</div></div>`; d.style.opacity=0; d.hidden=false; document.body.classList.add('demoOn'); }
function demoHide(){ const d=$('#demo'); d.hidden=true; d.innerHTML=''; document.body.classList.remove('demoOn'); }
"""
rep("const intro={c:null,t:0,g0:0};", JS + "const intro={c:null,t:0,g0:0};")

# one big heart instead of three pips
rep("$('#pips').innerHTML=PIP+PIP+PIP; }",
    "$('#pips').innerHTML=PIP.replace('<svg ','<svg class=\"big\" '); intro.hn=0; intro.bump=0; intro.hb=0; demoShow(); }")
rep("  if(intro.t>2.2){ $('#pips').style.opacity=''; $('#introSkip').style.opacity=''; }",
    "  if(intro.t>2.2){ $('#pips').style.opacity=''; $('#introSkip').style.opacity=''; $('#demo').style.opacity=''; }")
rep("  const n=W.stat.good-intro.g0; [...$('#pips').children].forEach((e,i)=>e.classList.toggle('on',i<n)); if(n>=3){ endIntro(); return; }",
    "  const n=W.stat.good-intro.g0; if(n>=3){ endIntro(); return; }\n"
    "  { const hs=$('#pips>svg.big'); if(hs){ if(n>intro.hn){ intro.hn=n; intro.bump=1; } intro.bump=Math.max(0,intro.bump-dt*2.2); intro.hb=(intro.hb+dt/strokeT(c))%1; /* one slow pulse per stroke */\n"
    "    const bk=intro.bump, pop=bk>0?Math.sin((1-bk)*Math.PI)*0.45:0, sc=(1+0.3*n)*(1+pop)*(1+0.06*Math.sin(intro.hb*Math.PI*2));\n"
    "    hs.style.transform=`scale(${sc.toFixed(3)})`; const pa=hs.querySelector('path'); pa.style.fill=n?'#ff6f99':'rgba(255,255,255,.3)'; pa.style.fillOpacity=n?(0.55+0.15*n).toFixed(2):''; } }")
_a = s.index("function endIntro(){")
_m = "for(const id of ['#ghost','#pips','#introSkip'])$(id).hidden=true;"
_b = s.index(_m, _a) + len(_m)
s = s[:_b] + " demoHide();" + s[_b:]
open(P, 'w', encoding='utf-8').write(s)
print('v213 applied')
