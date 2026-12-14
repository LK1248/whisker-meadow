"""v376: the first runaway teaches the reunion. When the lost cat is found it hops up at you; a petting
hint (stressed puff -> heart) sits on it and a grey puff shows over its head until it is calm. After the
burst of hearts it sits, slow-blinks and the boop lesson runs (even if boops were taught before). After
the boop, or 30 s, it walks home."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

# reunion remembers whether it is the lesson one
rep("c.reunion={n:0,t:0,hopT:0.35,meowT:0.15}; setState(c,'reunion');",
    "c.reunion={n:0,t:0,hopT:0.35,meowT:0.15,tut:!W.stat.reuTut}; setState(c,'reunion');")
# stressed puff over its head while it still needs calming
rep("  U.meowT-=dt; if(U.meowT<=0){ U.meowT=lerp(1.2,3.4,k)",
    "  if(U.tut&&U.n<5){ U.icT=(U.icT||0)-dt; if(U.icT<=0){ U.icT=2.6; showIcon(c,'huff',1.4); } } /* first reunion: it is stressed */\n  U.meowT-=dt; if(U.meowT<=0){ U.meowT=lerp(1.2,3.4,k)")
# calm: hearts, then the boop lesson instead of going straight home
rep("c.purr=1; c.slowBlink=1.9; c.reuHalf=false; W.runaway?comeHome(c):outsideHome(c); } }",
    "c.purr=1; c.slowBlink=1.9; c.reuHalf=false; if(U.tut){ W.stat.reuTut=1; c.reuHome=true; c.pathEnd=null; hideHint(); setState(c,'idle',4); rec('reunion','boop lesson'); setTimeout(()=>{ if(c.reuHome)startBlinkTut(c,true); },1400); } else W.runaway?comeHome(c):outsideHome(c); } }")

# forced boop lesson
rep("function startBlinkTut(c){ if(bt.c||intro.c",
    "function reuGoHome(c){ c.reuHome=false; W.runaway?comeHome(c):outsideHome(c); }\nfunction startBlinkTut(c,force){ if(force&&(bt.c||intro.c||pl.a||br.c||c.carried)){ reuGoHome(c); return; } if(!force&&(bt.c||intro.c")
rep("tips.cur||!uiGapOk()||petRecent()||!teachOk())return; /* never barge into another lesson, or into petting */ Object.assign(bt,{c,t:0,n0:W.stat.blinkBack,lastB:-9,want:cam.want});",
    "tips.cur||!uiGapOk()||petRecent()||!teachOk()))return; /* never barge into another lesson, or into petting */ Object.assign(bt,{c,t:0,n0:W.stat.blinkBack,lastB:-9,want:cam.want,force:!!force});")
rep("function endBlinkTut(ok){ const c=bt.c; if(!c)return; bt.c=null;",
    "function endBlinkTut(ok){ const c=bt.c; if(!c)return; bt.c=null; const home=c.reuHome; if(home)setTimeout(()=>reuGoHome(c),ok?1200:200); /* the found cat: back to the meadow */")
rep("function updateBlinkTut(dt){ const c=bt.c; if(!c)return; if(c.away>0||c.outside||c.leaving||c.carried){ endBlinkTut(false); return; }",
    "function updateBlinkTut(dt){ const c=bt.c; if(!c)return; if(c.away>0||(c.outside&&!bt.force)||c.leaving||c.carried){ endBlinkTut(false); return; } if(bt.force&&bt.t>30){ endBlinkTut(false); return; } /* no boop: home after 30 s */")
rep("function boopDemoCat(){ if(W.stat.blinkBack>=2",
    "function boopDemoCat(){ if(bt.c&&bt.force)return bt.t>0.6?bt.c:null; /* the found cat's boop is always shown */ if(W.stat.blinkBack>=2")

# petting hint on the stressed cat (jumps the queue like the bigger-meadow one)
rep("  {id:'space',when:",
    "  {id:'calm',when:()=>!!reuTutCat(),at:()=>bodyOf(reuTutCat()),g:'stroke',label:()=>hIco(STRESS,26)+'<svg viewBox=\"0 0 24 24\" width=\"20\" height=\"22\" style=\"vertical-align:middle;margin:0 2px\"><path d=\"M3 12h15m-6-6l6 6-6 6\" fill=\"none\" stroke=\"#b9a89a\" stroke-width=\"3\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>'+hIco(H_HEART,26),done:()=>!reuTutCat()},\n  {id:'space',when:")
rep("function priHint(){ /* the bigger meadow: shown at the next calm second, ahead of the usual lesson queue */",
    """const STRESS='<circle cx="12" cy="13" r="7.5" fill="#b3a497"/><path d="M5 5l2.5 2.5M19 5l-2.5 2.5M12 2.5v3" stroke="#8c7666" stroke-width="2.2" stroke-linecap="round"/><path d="M8.5 12.5q1.2-1.2 2.4 0M13.1 12.5q1.2-1.2 2.4 0M9.5 16.5q2.5-1.6 5 0" fill="none" stroke="#4a3426" stroke-width="1.6" stroke-linecap="round"/>'; /* a worried face */
function reuTutCat(){ return W.cats.find(c=>c.state==='reunion'&&c.reunion&&c.reunion.tut&&c.reunion.n<5)||null; }
function priHint(){ /* the bigger meadow: shown at the next calm second, ahead of the usual lesson queue */
  { const h=HINTS.find(x=>x.id==='calm'); if(reuTutCat()&&W.hints&&W.started&&!W.paused&&(!curHint||curHint.id==='find')){ if(curHint)hideHint(); return h; } } /* the found cat needs calming: first, always */""")
# keep it up through the runaway event and past the usual 22 s
rep("if(eventOn()&&!['find','pick','laserShop'].includes(h.id)",
    "if(eventOn()&&!['find','pick','laserShop','calm'].includes(h.id)")
rep("if(hintT>22&&!shopForce()&&!fairForce()&&!wandForce()){",
    "if(hintT>22&&h.id!=='calm'&&!shopForce()&&!fairForce()&&!wandForce()){")
rep("&&!(curHint&&['space','grow'].includes(curHint.id)&&!lessonOn()&&!firstAdopt())){ hintEl.hidden=true; return; }",
    "&&!(curHint&&['space','grow','calm'].includes(curHint.id)&&!lessonOn()&&!firstAdopt())){ hintEl.hidden=true; return; }")
open(p,'w',encoding='utf-8').write(s)
print('patched v376')
