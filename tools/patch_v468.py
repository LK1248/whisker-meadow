p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read().replace('\r\n','\n')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
# after the tenth stray: a small picture with a timer ring instead of stopping play
rep('</div><button class="big" id="mOk">Hello!</button></div></div>','</div><button class="big" id="mOk">Hello!</button></div></div><div id="peek"></div>')
rep('#meet .nm{','''#peek{position:fixed;right:calc(14px + env(safe-area-inset-right,0px));bottom:calc(18px + env(safe-area-inset-bottom,0px));z-index:6;width:92px;height:92px;pointer-events:none}#meet:not([hidden])~#peek,#peek.off{display:none}
#peek button{position:absolute;inset:0;width:92px;height:92px;min-height:0;padding:0;border-radius:50%;background:var(--cream);box-shadow:0 3px 0 rgba(74,52,38,.12),0 8px 22px rgba(74,52,38,.28);pointer-events:auto;cursor:pointer;animation:pop .3s ease-out}#peek button.b{transform:translate(-16px,-34px);animation:none}
#peek img{position:absolute;left:9px;top:9px;width:74px;height:74px;border-radius:50%;object-fit:cover;background:#e6f0df}#peek svg{position:absolute;inset:0;width:92px;height:92px;transform:rotate(-90deg)}#peek circle{fill:none;stroke-width:6;stroke:#f0e2cf}#peek circle+circle{stroke:#ff8fb0;stroke-linecap:round;stroke-dasharray:100 100}
@media(max-width:640px){#peek{bottom:calc(98px + env(safe-area-inset-bottom,0px))}}
#meet .nm{''')
rep("if(kits)kits.forEach(coatNow); meetQ.push(","if(kits)kits.forEach(coatNow); if((origin==='stray'||origin==='mama')&&strayCount()>PEEK_FROM){ peekAdd({c,origin,parents,kits}); return; } meetQ.push(")
rep("let meetCur=null;\n","""let meetCur=null;
/* later strays don't stop play: a small picture with a timer ring in the corner. Tapped in time, it opens the usual welcome; left alone, the stray just walks in */
const PEEK_FROM=10, PEEK_T=5, PEEKS=[];
function peekAdd(m){ const ks=m.kits||[m.c], b=document.createElement('button'), k={m,ks,t:PEEK_T,b}; b.setAttribute('aria-label','Stray cat');
  const im=m.origin==='mama'?famPhoto([m.c],ks.filter(q=>q!==m.c)):portrait(m.c); b.innerHTML=`${im?`<img alt="" src="${im}">`:PAWS}<svg viewBox="0 0 92 92"><circle cx="46" cy="46" r="42"/><circle cx="46" cy="46" r="42" pathLength="100"/></svg>`;
  k.ring=b.querySelectorAll('circle')[1]; b.onclick=()=>{ if(!PEEKS.includes(k)||peekHeld())return; peekDrop(k); rec('peek','tapped '+ks.map(q=>q.name).join(',')); meetQ.unshift(m); nextMeet(); };
  PEEKS.push(k); $('#peek').prepend(b); peekStack(); rec('peek','shown '+ks.map(q=>q.name).join(',')); Snd.pop(); }
function peekStack(){ PEEKS.forEach((k,i)=>k.b.classList.toggle('b',i>0)); }
function peekDrop(k){ PEEKS.splice(PEEKS.indexOf(k),1); k.b.remove(); peekStack(); }
function peekHeld(){ return W.paused||!!cam.meet||!!ACT.cur||SF.on||!$('#modal').hidden||lessonOn()||!!tutLock()||!!tips.cur||firstAdopt(); } /* a lesson or something else is on screen: the ring waits */
function peekTick(dt){ if(!PEEKS.length)return; const held=peekHeld(); $('#peek').classList.toggle('off',held);
  for(const k of PEEKS.slice()){ if(!k.ks.some(c=>c.gateWait&&W.cats.includes(c))){ peekDrop(k); continue; } if(held)continue; k.t-=dt; k.ring.style.strokeDashoffset=100*(1-Math.max(0,k.t)/PEEK_T);
    if(k.t<=0){ peekDrop(k); rec('peek','walks in '+k.ks.map(q=>q.name).join(',')); k.ks.forEach((c,i)=>strayIn(c,i*0.9)); } } }
""")
rep("function uiUp(){ return !!ACT.cur||","function uiUp(){ return !!ACT.cur||PEEKS.length>0||")
rep("||meetQ.length>0||!!FAM; }\nfunction calmTick","||meetQ.length>0||PEEKS.length>0||!!FAM; }\nfunction calmTick")
rep("if(meetQ.length)r.push('meetQ='+meetQ.length);\n","if(meetQ.length)r.push('meetQ='+meetQ.length); if(PEEKS.length)r.push('peek='+PEEKS.length);\n")
rep("  W.time+=dt;\n  if(P.mode==='catPending'","  W.time+=dt; peekTick(dt);\n  if(P.mode==='catPending'")
rep("window.__wm={GAMES,","window.__wm={PEEKS,GAMES,")
open(p,'w',encoding='utf-8',newline='').write(s)
