// Whisker Meadow UX bot: plays the real game through pointer events on the canvas and clicks on the DOM, as one of
// many player personas, on a simulated clock, and records the game's own play log plus 'bot' intent lines.
// Runs inside tools/sim/ux.html (built by build_ux.py). URL: ux.html?seed=N&cfg=<json>&id=<name>
(function(){
const DT=1/30, Fr=s=>Math.max(1,Math.round(s/DT));
const q=new URLSearchParams(location.search);
const CFG=Object.assign({speed:1,oneDir:false,cam:1,follow:0.8,explore:0.2,distract:0.2,skip:0,react:1.2,mins:7},JSON.parse(q.get('cfg')||'{}'));
const RID=q.get('id')||'ux_test';
const R=()=>Math.random(), rnd=(a,b)=>a+(b-a)*R(), pick=a=>a[Math.floor(R()*a.length)];
const cv=canvas; cv.setPointerCapture=()=>{}; cv.releasePointerCapture=()=>{}; cv.hasPointerCapture=()=>false;
let pid=100;
const held=new Map();
function releaseAll(){ for(const [id,[x,y]] of [...held])pe('pointerup',x,y,id); }
function pe(type,x,y,id){ if(!isFinite(x)||!isFinite(y)){ const h=held.get(id); x=h?h[0]:innerWidth/2; y=h?h[1]:innerHeight/2; } if(type==='pointerup')held.delete(id); else held.set(id,[x,y]); cv.dispatchEvent(new PointerEvent(type,{pointerId:id,clientX:x,clientY:y,pointerType:'touch',button:0,buttons:type==='pointerup'?0:1,isPrimary:true,bubbles:true,cancelable:true})); }
const note=t=>rec('bot',t);
const vis=el=>!!el&&!el.hidden&&!el.disabled&&el.getClientRects().length>0&&getComputedStyle(el).visibility!=='hidden';
const TOP=70, BOT=110;
function scr(v){ if(!v)return null; const s=toScreen(v); return s.ok&&s.x>8&&s.x<innerWidth-8&&s.y>TOP&&s.y<innerHeight-BOT?s:null; }
const headW=c=>c.head.localToWorld(new V3(0,0.15,0.05)), midW=c=>c.core.localToWorld(new V3(0,0.2,0)), tailW=c=>c.core.localToWorld(new V3(0,0.22,-0.38));
const ok=c=>c&&!c.carried&&(!c.outside||c.state==='reunion')&&!c.leaving&&c.away<=0;
function vP(c){ return 2.5*Math.max(60,Math.min(400,catScreenH(c)))*tempoOf(c); }
function* wait(s){ yield Fr(s); }
function* tapXY(x,y,why){ note(`${why} tap@${Math.round(x)},${Math.round(y)}`); const el=document.elementFromPoint(x,y);
  if(el&&el!==cv&&!cv.contains(el)){ const b=el.closest('button,.tool,summary,[data-buy]')||el; b.click(); yield Fr(0.3); return; }
  const id=++pid; pe('pointerdown',x,y,id); yield Fr(rnd(0.06,0.14)); pe('pointerup',x,y,id); yield Fr(0.25); }
function* clickSel(sel,why){ const el=$(sel); if(!vis(el)){ yield* wait(0.3); return; } note(`${why} click ${sel}`); el.click(); yield Fr(rnd(0.3,0.7)); }
function* tapCat(c,why){ const p=scr(headW(c))||scr(midW(c)); if(!p){ yield* panTo(c.g.position,why); return; } yield* tapXY(p.x,p.y,why); }
function* tapZone(c,zone,why){ for(let k=0;k<12;k++){ const t=k/11, w=headW(c).lerp(tailW(c).add(new V3(0,0,0)),0.4+t*0.75), p=scr(w); if(!p)continue; const h=pickAt({clientX:p.x,clientY:p.y}); if(h&&h.cat===c&&h.zone===zone){ yield* tapXY(p.x,p.y,why+' '+zone); return; } }
  yield* tapCat(c,why+' (no '+zone+')'); }
// drag the meadow so a world point comes toward the middle of the screen (needed even by players who never move the camera)
function* panTo(w,why){ const s=toScreen(w); let dx=innerWidth/2-s.x, dy=innerHeight/2-s.y; if(!s.ok){ dx=-dx; dy=-dy; } const L=Math.hypot(dx,dy)||1, k=Math.min(1,260/L); dx*=k; dy*=k;
  note(`${why} pan-to`); yield* drag(innerWidth/2-dx/2,innerHeight/2-dy/2,dx,dy,0.5); }
function* drag(x,y,dx,dy,secs){ const id=++pid, n=Fr(secs); pe('pointerdown',x,y,id); yield 1; for(let i=1;i<=n;i++){ pe('pointermove',x+dx*i/n,y+dy*i/n,id); yield 1; } pe('pointerup',x+dx,y+dy,id); yield Fr(0.2); }
function* pan(){ for(let k=0;k<10;k++){ const x=rnd(50,innerWidth-50), y=rnd(TOP+60,innerHeight-BOT-60); if(!pickAt({clientX:x,clientY:y})&&!nearCat({clientX:x,clientY:y},true)){ const a=rnd(0,6.28), L=rnd(60,220); note('free pan'); yield* drag(x,y,Math.cos(a)*L,Math.sin(a)*L,rnd(0.3,0.8)); return; } } yield* wait(0.5); }
function* pinch(){ const cx=innerWidth/2, cy=innerHeight/2, a=++pid, b=++pid, d0=rnd(50,90), d1=d0*(R()<0.5?rnd(1.5,2.4):rnd(0.4,0.7)), n=Fr(0.5); note('free pinch');
  pe('pointerdown',cx-d0,cy,a); pe('pointerdown',cx+d0,cy,b); yield 1; for(let i=1;i<=n;i++){ const d=d0+(d1-d0)*i/n; pe('pointermove',cx-d,cy,a); pe('pointermove',cx+d,cy,b); yield 1; } pe('pointerup',cx-d1,cy,a); pe('pointerup',cx+d1,cy,b); yield Fr(0.3); }
// petting / brushing: persona speed, one-way (lift and restart) or back-and-forth
function* stroke(c,secs,why,brush){ note(`${why} ${brush?'scrub':'pet'} ${c.name} x${CFG.speed}${CFG.oneDir&&!brush?' oneway':''}`);
  const end=W.time+secs; let dir=1, id=0, x=0, y=0;
  while(W.time<end&&ok(c)&&!W.paused){
    let a=scr(headW(c)), b=scr(tailW(c)); if(a&&b&&Math.hypot(a.x-b.x,a.y-b.y)<45){ const m=scr(midW(c))||a, r=Math.min(60,Math.max(30,catScreenH(c)*0.3)); a={x:m.x-r*0.6,y:m.y-r}; b={x:m.x+r*0.6,y:m.y+r*0.4}; } /* facing the camera: rub across the body */ if(!a||!b){ if(id){ pe('pointerup',x,y,id); id=0; } yield* panTo(c.g.position,why); continue; }
    const p0=dir>0?a:b, p1=dir>0?b:a, L=Math.hypot(p1.x-p0.x,p1.y-p0.y); if(L<20){ if(id){ pe('pointerup',x,y,id); id=0; } yield* wait(0.3); continue; }
    const v=(brush?0.7:1)*CFG.speed*vP(c)*rnd(0.85,1.15), n=Math.max(2,Math.round(L/v/DT));
    if(!id){ id=++pid; x=p0.x; y=p0.y; pe('pointerdown',x,y,id); yield 1; }
    for(let i=1;i<=n;i++){ x=p0.x+(p1.x-p0.x)*i/n+rnd(-2,2); y=p0.y+(p1.y-p0.y)*i/n+rnd(-2,2); pe('pointermove',x,y,id); yield 1; if(P.mode!=='stroke'&&P.mode!=='catPending')break; }
    if(P.mode==='carry'){ pe('pointerup',x,y,id); id=0; note('accidental carry'); yield* wait(0.3); continue; }
    if(CFG.oneDir&&!brush){ pe('pointerup',x,y,id); id=0; yield Fr(rnd(0.12,0.5)); } else dir=-dir; }
  if(id)pe('pointerup',x,y,id); yield Fr(0.2); }
function* carry(c,toW,why){ const p=scr(midW(c)); if(!p){ yield* panTo(c.g.position,why); return; } note(`${why} carry ${c.name}`); const id=++pid; pe("pointerdown",p.x,p.y,id); yield Fr(1.15); /* the game lifts after PICK_MS (1 s) */
  if(P.mode!=='carry'){ pe('pointerup',p.x,p.y,id); note('carry failed mode='+P.mode); yield Fr(0.3); return; }
  const t=toScreen(toW); const tx=Math.max(20,Math.min(innerWidth-20,t.x)), ty=Math.max(TOP+20,Math.min(innerHeight-BOT,t.y)), n=Fr(rnd(0.6,1.2));
  for(let i=1;i<=n;i++){ pe('pointermove',p.x+(tx-p.x)*i/n,p.y+(ty-p.y)*i/n,id); yield 1; } yield Fr(0.15); pe('pointerup',tx,ty,id); yield Fr(0.4); }
function* wave(why){ const cs=active().filter(ok); const c=pick(cs); const w=c?c.g.position.clone().add(new V3(rnd(-1,1),0,rnd(-1,1))):cam.target.clone(); const p=scr(w)||{x:innerWidth/2,y:innerHeight/2};
  note(`${why} wand wave`); const id=++pid; pe('pointerdown',p.x,p.y,id); const n=Fr(rnd(1.5,3)); for(let i=1;i<=n;i++){ pe('pointermove',p.x+Math.sin(i*0.25)*70,p.y+Math.cos(i*0.17)*25,id); yield 1; } pe('pointerup',p.x,p.y,id); yield Fr(0.3); }
function nearW(b,a){ const d=new V3(a.g.position.x-b.g.position.x,0,a.g.position.z-b.g.position.z); if(d.lengthSq()<1e-4)d.set(1,0,0); d.normalize().multiplyScalar(0.8); return b.g.position.clone().add(d); }
function visCats(){ return active().filter(ok).filter(c=>scr(midW(c))); }

// ---- what the game is asking for right now (a lesson / lock / tip), as an action ----
function lessonAct(){
  { const R0=W.runaway, g=$('#mGo'); if(vis(g))return clickSel('#mGo','runaway'); if(R0&&R0.looking&&R0.c.state==='hiding')return tapCat(R0.c,'runaway find'); const u=W.cats.find(c=>c.state==='reunion'); if(u)return stroke(u,rnd(2,4),'runaway calm'); }
  if(intro.c)return stroke(intro.c,rnd(2,5),'lesson pet');
  if(bt.c){ if(bt.c.blinkBackT>0)return tapCat(bt.c,'lesson blink'); return wait(0.4); }
  if(pl.a){ if(pl.stage==='carry')return carry(pl.a,nearW(pl.b,pl.a),'lesson pair'); return wait(0.5); }
  if(br.c){ if(W.tool!=='brush')return clickSel('[data-tool=brush]','lesson brush'); return stroke(br.c,rnd(2,4),'lesson brush',true); }
  if(firstAdopt()){ if(W.pickHome){ const c=W.cats.find(readyHome); if(c)return tapCat(c,'lesson adopt'); } else if(vis($('#fPick')))return clickSel('#fPick','lesson adopt'); return wait(0.8); }
  if(W.family&&W.family.atGate&&!firstAdopt()){ if(W.pickHome){ const c=W.cats.find(readyHome); if(c)return tapCat(c,'family pick'); } else if(vis($('#fPick'))&&W.cats.some(readyHome))return clickSel('#fPick','family'); }
  const g=shopForce(); if(g)return clickSel('#bShop','lesson shop');
  if(tips.cur&&tips.cur.kind==='butt')return tapZone(tips.cur.c,'rump','tip butt');
  if(tips.cur&&tips.cur.kind==='flea'){ if(W.tool!=='brush')return clickSel('[data-tool=brush]','tip flea'); return stroke(tips.cur.c,rnd(2,4),'tip flea',true); }
  const wf=wandForce(); if(wf==='pick')return clickSel('[data-tool=wand]','lesson wand'); if(wf)return wave('lesson wand');
  const ff=fairForce(); if(ff==='hand')return clickSel('[data-tool=hand]','lesson fair'); if(ff){ if(vis($('#tShow')))return clickSel('#tShow','lesson fair'); const c=W.cats.find(showReady); if(c)return tapCat(c,'lesson fair'); }
  return null; }
function hintXY(){ const m=/translate\(([-\d.]+)px,\s*([-\d.]+)px\)/.exec(hintEl.style.transform||''); return m?{x:+m[1],y:+m[2]}:null; }
function hintAct(){ const h=curHint; if(!h||hintEl.hidden)return null; const p=hintXY(); if(!p)return null; const why='hint '+h.id;
  if(h.g==='tap')return tapXY(p.x,p.y,why);
  const hit=pickAt({clientX:p.x,clientY:p.y})||nearCat({clientX:p.x,clientY:p.y},true);
  if(h.g==='stroke'){ if(W.tool==='wand')return wave(why); if(hit&&hit.cat)return stroke(hit.cat,rnd(2,5),why,W.tool==='brush'); return tapXY(p.x,p.y,why+' (no cat)'); }
  if(h.g==='hold'&&hit&&hit.cat){ const o=active().filter(c=>c!==hit.cat&&ok(c))[0]; return carry(hit.cat,o?nearW(o,hit.cat):cam.target.clone(),why); }
  return tapXY(p.x,p.y,why); }
function* modalAct(){ const mb=$('#mbox'); const g=shopForce(), all=[...mb.querySelectorAll('button:not([disabled]),summary')].filter(b=>!/New|Reset|Start over|Delete/i.test(b.textContent||'')&&!['hLog','hLogShare','hTog'].includes(b.id));
  if(g){ const b=mb.querySelector(`[data-buy="${g}"]`); if(b&&!b.disabled&&R()<CFG.follow){ note('modal shop buy '+g); b.click(); yield Fr(rnd(0.5,1.5)); return; } }
  { const b=mb.querySelector('.guide [data-buy]:not([disabled])'); if(b&&R()<CFG.follow){ note('modal shop follow hand '+b.dataset.buy); b.click(); yield Fr(rnd(0.5,1.5)); return; } } /* the pointing hand */
  const other=all.filter(b=>!b.classList.contains('x'));
  if(other.length&&R()<CFG.explore){ const b=pick(other); note('modal explore '+(b.id||b.dataset.buy||(b.textContent||'').trim().slice(0,20))); b.click(); yield Fr(rnd(0.8,3)); return; }
  const x=mb.querySelector('.x'); yield Fr(rnd(1,3)*(CFG.distract>0.4?1.5:1)); if(!$('#modal').hidden){ if(x){ note('modal close'); x.click(); } else if(other.length){ note('modal first '+(other[0].id||(other[0].textContent||'').trim().slice(0,20))); other[0].click(); } } yield Fr(0.3); }
/* a bowl running low while a cat is hungry, or a dirty litter box: attentive players see to it */
function careItem(){ return items.find(i=>i.kind==='bowl'&&i.portions<i.cap*0.5&&W.cats.some(c=>c.s.full<50))||items.find(i=>i.kind==='litter'&&i.dirt>=2)||null; }
function* freeAct(){ if(CFG.passive){ /* clueless: never acts on its own; 'petter' at most strokes a cat with the pet tool */
    const vs=visCats(); if(CFG.passive==='petter'&&W.tool==='hand'&&vs.length&&R()<0.35){ yield* stroke(pick(vs),rnd(2,6),'free'); return; } yield Fr(rnd(1,3)); return; }
  const tool=W.tool, cs=visCats(), wts=[['pet',tool==='hand'&&cs.length?5:0],['scrub',tool==='brush'&&cs.length?3:0],['wave',tool==='wand'?2:0],['tapcat',cs.length?1:0],['pan',CFG.cam*1.5],['pinch',CFG.cam*0.6],['ui',CFG.explore*6],['tool',CFG.explore*3],['ground',0.6],['idle',CFG.distract*6],['care',careItem()?(CFG.care??2):0]];
  let s=wts.reduce((a,w)=>a+w[1],0)*R(); let k='idle'; for(const w of wts){ s-=w[1]; if(s<=0){ k=w[0]; break; } }
  if(k==='pet'){ yield* stroke(pick(cs),rnd(2,7)*(CFG.distract>0.4?0.6:1),'free'); return; }
  if(k==='scrub'){ yield* stroke(pick(cs),rnd(2,5),'free',true); return; }
  if(k==='wave'){ yield* wave('free'); return; }
  if(k==='tapcat'){ yield* tapCat(pick(cs),'free'); return; }
  if(k==='pan'){ yield* pan(); return; }
  if(k==='pinch'){ yield* pinch(); return; }
  if(k==='ui'){ const sel=pick(['#bCats','#bShop','#bBadges','#bSnap','#bHints']); yield* clickSel(sel,'free ui'); return; }
  if(k==='tool'){ yield* clickSel(`[data-tool=${pick(['hand','hand','brush','laser'])}]`,'free tool'); return; }
  if(k==='care'){ const it=careItem(); const p=it&&scr(it.pos.clone().setY(0.25)); if(!p){ if(it)yield* panTo(it.pos,'care'); return; } yield* tapXY(p.x,p.y,'care '+it.kind); return; }
  if(k==='ground'){ yield* tapXY(rnd(30,innerWidth-30),rnd(TOP+40,innerHeight-BOT-20),'free ground'); return; }
  note('idle'); yield Fr(R()<CFG.distract*0.3?rnd(15,40):rnd(1.5,6)); }

// ---- decision loop ----
let sig='', sigT=0;
function curSig(){ return [recLesson(),curHint&&!hintEl.hidden?curHint.id:'',$('#modal').hidden?'':'modal',vis($('#mOk'))?'meet':'',W.paused?'paused':''].join('|'); }
function* decide(){
  const s=curSig(); if(s!==sig){ sig=s; sigT=__simMs()/1000+rnd(0.5,1.5)*CFG.react; }
  if(__simMs()/1000<sigT){ yield 1; return; } // noticing what changed takes a moment
  if(vis($('#mOk'))){ yield Fr(rnd(1,4)*(CFG.distract>0.4?1.6:1)); note('meet hello'); $('#mOk').click(); yield Fr(0.4); return; }
  if(!$('#modal').hidden){ yield* modalAct(); return; }
  if(CFG.afk&&R()<CFG.afk*0.02){ note('afk'); yield Fr(rnd(60,240)); return; } /* steps away from the game, leaving it running */
  if(W.paused){ const b=[...document.querySelectorAll('button')].find(b=>vis(b)&&b.closest('[id]')&&!b.closest('#hud,#dock,.tools,#top')&&/big|ok/i.test(b.className+b.id)); note('paused '+(b?'click '+(b.id||b.textContent.trim().slice(0,15)):'stuck')); if(b)b.click(); yield Fr(1); return; }
  const sk=[$('#introSkip'),$('#lessonSkip')].find(vis); if(sk&&R()<CFG.skip){ note('skip'); sk.click(); yield Fr(0.5); return; }
  if(R()<CFG.follow){ const a=lessonAct(); if(a){ yield* a; yield Fr(rnd(0.1,0.6)*CFG.react); return; } }
  if(R()<(CFG.passive?1:CFG.follow*0.8)){ const a=hintAct(); if(a){ yield* a; yield Fr(rnd(0.2,0.8)*CFG.react); return; } }
  yield* freeAct(); yield Fr(rnd(0.2,1.2)*(0.5+CFG.distract*2)); }

// ---- overlap monitor: everything that asks for the player's attention; logs anything that starts while another is up ----
const MON={prev:new Set(),since:{}};
function modalKind(){ const mb=$('#mbox'); if(!mb)return '?'; const h=mb.querySelector('h3,.nm,.center'); const t=(h&&h.textContent||mb.textContent||'').trim().replace(/\s+/g,' ').slice(0,18); return mb.querySelector('[data-buy]')?'shop':mb.querySelector('.cards')?'wall':mb.querySelector('#collect')?'prize':t||'?'; }
function attn(){ const A=new Set(), add=x=>A.add(x);
  if(intro.c)add('L:intro'); if(bt.c)add('L:blink'); if(pl.a)add('L:pair'); if(br.c)add('L:brush');
  if(tips.cur)add('T:'+tips.cur.kind); if(curHint&&!hintEl.hidden)add('H:'+curHint.id);
  if(firstAdopt())add('A:firstAdopt'); if(W.stat.aday)add('E:aday');
  if(W.dropoff&&!W.dropoff.gift)add('E:dropoff'); if(W.family)add('E:family'); if(W.runaway)add('E:runaway'); if(cam.meet)add('E:meetCam'); if(FAM)add('E:FAM');
  if(!$('#modal').hidden)add('M:'+modalKind()); if(!$('#meet').hidden)add('M:meet');
  if(SF.on)add('S:snapFly'); { const b=$('#boopDemo'); if(b&&!b.hidden)add('D:boopCard'); }
  if(W.cats.some(c=>c.away>0&&!c.outside&&!c.g.visible))add('E:atFair');
  return A; }
const GACC={n:0,boop:0,tut:0,ui:0,stray:0,calm:0,quiet:0};
function gateTick(){ GACC.n++; try{ if(boopAsk())GACC.boop++; if(tutAny())GACC.tut++; if(uiUp())GACC.ui++; if(strayHold())GACC.stray++; if(calmHold())GACC.calm++; if(tutQuiet())GACC.quiet++; if(calmHold()){ if(cardUp())GACC.c_card=(GACC.c_card||0)+1; if(playerBusy())GACC.c_busy=(GACC.c_busy||0)+1; if(petRecent())GACC.c_pet=(GACC.c_pet||0)+1; if(W.time-(W.lastEv??-999)<evGap())GACC.c_ev=(GACC.c_ev||0)+1; if(fairForce())GACC.c_fair=(GACC.c_fair||0)+1; } }catch(e){} if(GACC.n%3600===0)rec('gates',JSON.stringify(GACC)); }
// economy trace: when could the meadow first be bought, when was it full, when did the lesson show, money every 30 s
const ECON={afford:null,full:null,both:null,hint:null,lastT:-99,startMoney:null};
const ESEEN={};
function econTick(){ if(!W.started)return; for(const k of ['shows','buys','brush'])if((W.stat[k]||0)!==(ESEEN[k]||0)){ if(k!=='brush'||!(W.stat.brush%5))rec('act',`${k} ${W.stat[k]} $${W.money} lvl ${W.level}`); ESEEN[k]=W.stat[k]; }
  if(ECON.startMoney==null)ECON.startMoney=W.money; const t=+W.time.toFixed(1); const ex=SHOP.find(x=>x.id==='expand');
  if(W.level===1){ const can=shopCan(ex), full=W.cats.length>=LV().cap; if(can&&ECON.afford==null){ ECON.afford=t; rec('econ','afford'); } if(full&&ECON.full==null){ ECON.full=t; rec('econ','full'); } if(can&&full&&ECON.both==null){ ECON.both=t; rec('econ','both'); } if(curHint&&(curHint.id==='space'||curHint.id==='grow')&&ECON.hint==null){ ECON.hint=t; rec('econ','hint '+curHint.id); } }
  if(W.level===1&&ECON.both!=null&&ECON.hint==null&&W.cats.length>=LV().cap){ /* meadow full, coins there, no lesson yet: what holds it? (frames) */ const Y=ECON.why=ECON.why||{}; const b=k=>{ Y[k]=(Y[k]||0)+1; }; b('n');
    if(tutQuiet())b('tutQuiet'); if(lessonOn())b('lessonOn'); if(firstAdopt())b('firstAdopt'); if(tips.cur)b('tip'); if(curHint)b('otherHint:'+curHint.id); if(!uiGapOk())b('uiUp'); if(meetQ.length)b('meetQ'); if(cardQ.length)b('cardQ'); if(petRecent())b('petting'); if(!teachOk())b('teachGap'); if(evBusy())b('event'); if(W.stat.aday)b('aday'); if(W.runaway)b('runaway'); if(boopAsk())b('boop'); if(active().some(c=>c.gaze>0||c.blinkBackT>0))b('gaze'); if(hintRetry.space&&W.time<hintRetry.space)b('retry'); if(hintDone.has('space'))b('spaceDone'); }
  if(t-ECON.lastT>=30){ ECON.lastT=t; const cs=active(), n=cs.length||1, av=k=>Math.round(cs.reduce((a,c)=>a+c.s[k],0)/n); rec('econ',`$${W.money} earned ${Math.round(W.earned)} lvl ${W.level} cats ${W.cats.length} love ${av('aff')} full ${av('full')} groom ${av('groom')} health ${av('health')} stars ${W.stars}`); } }
function monTick(){ gateTick(); try{ econTick(); }catch(e){} if(!W.started)return; const A=attn(), P0=MON.prev, nw=[...A].filter(x=>!P0.has(x)), gone=[...P0].filter(x=>!A.has(x));
  const t=+W.time.toFixed(1);
  for(const x of nw){ MON.since[x]=t; const others=[...A].filter(y=>y!==x&&P0.has(y)); if(others.length)rec('ovl',`${x} STARTED-DURING ${others.join(',')}`); }
  if(nw.length&&gone.length)for(const g of gone)rec('ovl',`${g} ENDED-AS ${nw.join(',')} STARTED (after ${(t-(MON.since[g]??t)).toFixed(1)}s)`);
  MON.prev=A; }
function simFrame(dt){ __simAdv(dt*1000); recTick(); const t=performance.now()/1000; if(W.started)uiGapOk();
  if(W.started&&!W.paused)update(dt); updateTag(dt); for(const c of W.cats)animateCat(c,W.paused?dt*0.6:dt,t);
  updateWand(dt,t); updateLaser(t); updateFamilyMeshes(dt,t); updateFx(dt); if(!W.paused)updateBirds(dt,t); updateCamera(dt); scene.updateMatrixWorld(); camera.updateMatrixWorld(); try{ monTick(); }catch(e){ rec('monerr',String(e).slice(0,80)); }  try{ clipTick(); }catch(e){ rec('cliperr',String(e).slice(0,80)); } }
// clip monitor: 3D spheres per cat (3 along the body, 1 head); overlaps deeper than 0.1 that last 8+ frames are logged once per pair+states
const CLIPS=[], CLIPRUN={}, CLIPSEEN=new Set(); let clipFrames=0, clipAll=0; const cv3=new THREE.Vector3();
function clipSph(c){ const s=c.g.scale.x, o=[]; for(const z of [-0.28,0,0.28]){ cv3.set(0,0,z); c.core.localToWorld(cv3); o.push([cv3.x,cv3.y,cv3.z,0.3*s,'body']); } cv3.set(0,0,0.02); c.head.localToWorld(cv3); o.push([cv3.x,cv3.y,cv3.z,0.25*s*c.head.scale.x,'head']); return o; }
function clipInf(c){ return {n:c.name,st:c.state,y:+c.g.position.y.toFixed(2),sc:+c.g.scale.x.toFixed(2),pin:!!c.pinP,use:c.useItem?c.useItem.kind:'',hop:+(c.hopT||0).toFixed(2),leap:!!c.leap,vault:!!c.vault,sp:+(c.speed||0).toFixed(2),carried:!!c.carried,held:!!c.held,path:c.path?(c.pathEnd||'?'):'',after:c.after||'',x:+c.g.position.x.toFixed(2),z:+c.g.position.z.toFixed(2)}; }
function clipTick(){ if(!W.started)return; const cs=W.cats.filter(c=>c.away<=0&&!c.carried&&c.g.visible&&!c.leaving&&!c.outside); const S=cs.map(clipSph), now=new Set(); let any=false; clipAll++;
  for(let i=0;i<cs.length;i++)for(let j=i+1;j<cs.length;j++){ let best=0, kind=''; for(const a of S[i])for(const b of S[j]){ const pen=a[3]+b[3]-Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2]); if(pen>best){ best=pen; kind=a[4]+'-'+b[4]; } }
    if(best>0.1){ any=true; const key=cs[i].id+'|'+cs[j].id; now.add(key); CLIPRUN[key]=(CLIPRUN[key]||0)+1; const sk=key+cs[i].state+cs[j].state;
      if(CLIPRUN[key]===8&&!CLIPSEEN.has(sk)&&CLIPS.length<300){ CLIPSEEN.add(sk); CLIPS.push({t:+W.time.toFixed(1),pen:+best.toFixed(2),kind,d:+Math.hypot(cs[i].g.position.x-cs[j].g.position.x,cs[i].g.position.z-cs[j].g.position.z).toFixed(2),P:P.mode,a:clipInf(cs[i]),b:clipInf(cs[j])}); }
      else if(CLIPRUN[key]>8){ const e=CLIPS.find(e=>e.a.n===cs[i].name&&e.b.n===cs[j].name&&e.a.st===cs[i].state&&e.b.st===cs[j].state); if(e){ e.frames=(e.frames||8)+1; e.pen=Math.max(e.pen,+best.toFixed(2)); } } } }
  for(const k in CLIPRUN)if(!now.has(k))delete CLIPRUN[k]; if(any)clipFrames++; }
function run(){ rec('cfg',JSON.stringify(CFG)); rec('storage',localStorage.length+' keys, hints='+W.hints); $('#bPlay').click(); if(CFG.crowd){ /* crowded yard: extra items and cats (clip testing) */ if(CFG.level&&W.level<CFG.level){ W.stars=Math.max(W.stars||0,99); while(W.level<CFG.level)expand(); } for(const k of ['bed','bed','perch','tree','litter','bowl'])try{ addItem(k); }catch(e){}
  const B=['orange','grey','white','black','cream']; for(let i=W.cats.length;i<CFG.crowd;i++)makeCat({coat:{base:B[i%5],pattern:pick(['solid','tabby','tuxedo','calico']),eye:0x8fd14f},age:i%4===0?0.5:1,x:rand(-2.5,2.5),z:rand(-2.5,2.5),s:{aff:rand(40,85),health:80,full:rand(40,80),fun:rand(40,80),groom:rand(30,70)}}); } let it=decide(), w=0; const lim=CFG.mins*60, t0=Date.now(); let real0=window.__rST?null:null;
  const r0=performance.timeOrigin; let lastWT=-1, lastWTms=0, wasPaused=false;
  function chunk(){ try{ chunkBody(); }catch(e){ rec('boterr','loop '+String(e).slice(0,120)); held.clear(); it=decide(); w=0; mc.port2.postMessage(0); } }
  function chunkBody(){ const stop=__simMs()+1; for(let i=0;i<900;i++){ if(CFG.stopAt&&W.time>=CFG.stopAt){ window.__stopped=true; return; } if(W.time>=lim)return finish(); if(W.time!==lastWT){ lastWT=W.time; lastWTms=__simMs(); } else if(__simMs()-lastWTms>120000){ { const b=$('#mOk'), m=$('#meet'); rec('stuck',`game time frozen 120s paused=${W.paused} meetHidden=${m.hidden} meetDisp=${getComputedStyle(m).display} okVis=${vis(b)} okOP=${!!b.offsetParent} modal=${!$('#modal').hidden} started=${W.started}`); } return finish(); } if(W.paused&&!wasPaused){ wasPaused=true; releaseAll(); it=decide(); w=0; } else if(!W.paused)wasPaused=false; if(w>0)w--; else { let n; try{ n=it.next(); }catch(e){ rec('boterr',String(e).slice(0,120)); n={done:true}; } if(n.done){ if(held.size){ rec('bot','released '+held.size+' stuck finger(s)'); releaseAll(); } it=decide(); } else w=(n.value||1)-1; } simFrame(DT); } mc.port2.postMessage(0); }
  const mc=new MessageChannel(); mc.port1.onmessage=chunk;
  chunk(); }
function finish(){ const out={id:RID,cfg:CFG,simT:W.time,clips:CLIPS,clipFrames,clipAll,log:REC.L,stat:Object.assign({},W.stat),econ:ECON,money:W.money,cats:W.cats.length,homes:W.homes.length,stars:W.stars};
  window.__out=JSON.stringify(out);
  fetch('http://localhost:8767/'+RID,{method:'POST',mode:'no-cors',body:JSON.stringify(out)}).then(()=>{ window.__uxDone=true; parent.postMessage({uxDone:RID},'*'); }).catch(e=>{ window.__uxDone='post-failed'; parent.postMessage({uxDone:RID,err:String(e)},'*'); }); }
window.__ux={run,CFG}; window.__G={get W(){return W;},get P(){return P;},items,collide,catCircles,solid,simFrame,clipSph};
window.addEventListener('load',()=>window.__rST(run,300));
})();
