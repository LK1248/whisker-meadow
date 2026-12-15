"""v382b: no card, no payout. Cats done at the fair wait there (no return, no prize money) until the results card can open
at once; they come home, get paid and the card opens in the same moment. A home's rewards (sanctuary stars, the Find-a-home
goal, Patient Friend and Together Forever badges) are credited when its postcard is shown, not before."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

# ---- fair ----
rep("  if(c.away>0){ c.away-=dt; if(c.away<=0){ if(lessonOn()||tutLock())c.away=0.5; /* wait at the fair until the lesson is over */ else returnFromShow(c); } return; }",
    "  if(c.away>0){ if(!c.fairDone){ c.away-=dt; if(c.away<=0){ c.away=1e-3; c.fairDone=true; } } return; } /* done: waits at the fair until its card can show (awardTick) */")
rep("function returnFromShow(c){\n","function returnFromShow(c){ c.away=0; c.fairDone=false;\n")
rep("  if(W.ribbons===1)AW.at=0; /* the very first ribbon shows right away */ else if(AW.list.length===1)AW.at=Math.max(AW.at,W.time+20); /* give other cats a moment to come home too */\n","")
rep("const AW={list:[],at:0,queued:false}, AW_GAP=90;","const AW={list:[],at:0,wait:0,queued:false}, AW_GAP=45;")
rep("function awardTick(){ if(AW.list.length&&!AW.queued&&W.time>=AW.at&&!W.paused){ AW.queued=true; showCard(awardCard); } }",
"""function cardFree(){ return $('#modal').hidden&&!cam.meet&&!boopAsk()&&!cardQ.length&&!W.paused&&!userPaused&&uiGapOk()&&!petRecent()&&!tutAny()&&!lessonOn()&&!tutLock(); } /* a card opened now would show at once */
function awardTick(){ if(AW.list.length&&!AW.queued&&W.time>=AW.at&&!W.paused){ AW.queued=true; showCard(awardCard); return; } /* results owed from an older save */
  const done=W.cats.filter(c=>c.fairDone); if(!done.length||AW.queued)return;
  if(!AW.wait)AW.wait=W.time+(W.ribbons===0?0:20); /* the very first ribbon comes right away; otherwise give other cats a moment to finish too */
  const more=W.cats.some(c=>c.away>0&&!c.fairDone);
  if(W.time<AW.at||(more&&W.time<AW.wait)||!cardFree())return; /* no card possible now: the cats stay at the fair, unpaid */
  AW.wait=0; for(const c of done)returnFromShow(c); rec('fair',`back ${done.length}`); AW.queued=true; cardOpen=true; cardT=0; awardCard(); }""")

# ---- homes: credited with their postcard ----
rep("noCard:!!(pc&&pc.noCard)||!!c.cardDup}); if(c.love0<15)W.stat.patient++;",
    "noCard:!!(pc&&pc.noCard)||!!c.cardDup,shown:false,pat:c.love0<15?1:0,pair:c.pairPend?1:0});")
rep("if(!W.homes[W.homes.length-1].noCard)W.postQ.push({i:W.homes.length-1,t:W.time+35});",
    "{ const hm=W.homes[W.homes.length-1]; if(hm.noCard)homeCredit(hm); else W.postQ.push({i:W.homes.length-1,t:W.time+35}); }")
rep("function finishAdoption(c){",
"""function homeCredit(hm){ if(!hm||hm.shown!==false)return; hm.shown=true; if(hm.pat)W.stat.patient++; if(hm.pair)W.stat.pairs++; } /* a home's points come with its postcard */
function homesShown(){ let n=0; for(const h of W.homes)if(h.shown!==false)n++; return n; }
function finishAdoption(c){""")
rep("f.cats.push(fr); W.stat.pairs++;","f.cats.push(fr); fr.pairPend=1;")
rep("const pq=W.postQ.shift(), hm=W.homes[pq.i]; if(hm){ cardOpen=true; cardT=0;","const pq=W.postQ.shift(), hm=W.homes[pq.i]; if(hm){ cardOpen=true; cardT=0; homeCredit(hm);")
rep("return W.homes.length*12+W.stat.rescues*4","return homesShown()*12+W.stat.rescues*4")
rep("['Find a home',()=>W.homes.length,1]","['Find a home',()=>homesShown(),1]")
open(p,'w',encoding='utf-8').write(s); print('patched v382b')
