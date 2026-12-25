import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:80]); s=s.replace(o,n)
rep("function earnIs(k){","""/* a player who is following the brush -> fair hint gets a longer sunset: the clock waits at dusk until the cat is off to the fair */
const EVE={c:null,held:0,idle:0,shows:0,used:false,seen:null,seenT:-99,seenC:null}, EVE_T=230, EVE_MAX=75, EVE_IDLE=20; /* EVE_T: golden light, night hasn't begun; the fair shuts at about 254 */
const FAIR_HINTS=new Set(['show0','show','earnHand','earnShow','earnPet','earnBrush0','earnBrush']);
function eveLate(){ return W.dayOn&&!EVE.c&&dayT>=EVE_T&&dayT<DAYLEN*0.9; } /* too late in the day to start teaching the fair */
function eveStart(c){ if(EVE.c||EVE.used||!c||!W.dayOn||W.stat.aday||(W.night||0)>=0.5)return; Object.assign(EVE,{c,held:0,idle:0,shows:W.stat.shows||0}); }
function eveEnd(why){ if(EVE.held>0){ EVE.used=true; rec('dusk',`held ${EVE.held.toFixed(1)}s, ${why}`); } EVE.c=null; EVE.seenT=-99; }
const touched=c=>W.time-Math.max(c.lastStroke??-99,c.brushU??-99)<0.5; /* petted or brushed just now */
function eveTick(dt){ if(dayT<EVE_T)EVE.used=false; const h=curHint;
  if(h&&FAIR_HINTS.has(h.id)&&!hintEl.hidden){ const e=h.earn?earnStep():null, c=h.earn?e&&e.c:W.cats.find(showReady); if(c)Object.assign(EVE,{seen:h.id,seenT:W.time,seenC:c}); }
  if(!EVE.c&&W.time-EVE.seenT<3){ const c=EVE.seenC, tool=EVE.seen==='earnBrush0'?'brush':EVE.seen==='earnHand'||EVE.seen==='show0'?'hand':null;
    if(tool?W.tool===tool:touched(c)||(tag.c===c&&showReady(c)))eveStart(c); }
  if(!EVE.c)return;
  if((W.stat.shows||0)>EVE.shows){ eveEnd('sent'); return; } if(W.stat.aday){ eveEnd('adoption day'); return; }
  const on=W.cats.some(touched)||(tag.c&&tag.c===EVE.c&&showReady(tag.c)&&W.time-(W.lastInput||-99)<EVE_IDLE);
  EVE.idle=on?0:EVE.idle+dt; if(EVE.idle>EVE_IDLE)eveEnd('idle'); else if(EVE.held>=EVE_MAX)eveEnd('long enough'); }
function eveHold(dt){ if(!EVE.c||dayT<EVE_T||(W.night||0)>=0.5)return false; EVE.held+=dt; return true; }
function earnIs(k){""")
rep("function updateHints(dt){ giftTick();","function updateHints(dt){ eveTick(dt); giftTick();")
rep("if(earnNext&&!h.earn)continue;","if(earnNext&&!h.earn)continue; if(FAIR_HINTS.has(h.id)&&eveLate())continue; /* the fair is about to shut: in the morning */")
rep("function applySky(dt){ if(W.dayOn&&!tutQuiet())","function applySky(dt){ if(W.dayOn&&!tutQuiet()&&!eveHold(dt))")
rep("  if(ok){ spawnFx('spark',c.g.position.clone().setY(0.9*c.g.scale.y),14,0.5,0.18); Snd.chime(); tagFor(c,4); } hintGap=8; }","  if(ok){ spawnFx('spark',c.g.position.clone().setY(0.9*c.g.scale.y),14,0.5,0.18); Snd.chime(); tagFor(c,4); eveStart(c); } hintGap=8; }")
rep("window.__wm={","window.__wm={EVE,EARN,earnStep,earnDue,eveLate,hintDone,setTool,dayAt:v=>v==null?dayT:(dayT=v),")
io.open(P,'w',encoding='utf-8',newline='').write(s)
