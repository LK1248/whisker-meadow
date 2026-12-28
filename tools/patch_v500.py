"""v500: Grand Adoption Day: the family at the other gate starts while a cat is walking to the car; chosen cats can be picked up on their way"""
import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("const W={started:false,","const W={byes:[],started:false,")
# the goodbye runs on its own
i=s.index("    else if(f.state==='bye'){ f.byeT+=dt; const h=LV().half;"); j=s.index("    else if(f.state==='leaving'){ f.msgT-=dt;",i); blk=s[i:j]
body=blk.replace("    else if(f.state==='bye'){ f.byeT+=dt;","  f.byeT+=dt;",1).rstrip()
assert body.endswith("removeFamily(); }"); body=body[:-len("removeFamily(); }")]+"{ if(f===W.family)removeFamily(); else { for(const m of f.members)scene.remove(m.g); carLeave(f.car); W.byes.splice(W.byes.indexOf(f),1); } } }"
s=s[:i]+"    else if(f.state==='bye'){ byeTick(f,dt); if(W.family===f&&f.catsGo&&W.fam2&&grandDay()){ /* the cats are off to the car: the family at the other gate needn't wait for that */ W.byes.push(f); W.family=null; W.pickHome=false; $('#family').hidden=true; nextFamily(); } }\n"+s[j:]
rep("function removeFamily(){","const grandDay=()=>grandOn()&&!!W.stat.aday, famOf=c=>[W.family,...W.byes].find(f=>f&&f.cats&&f.cats.includes(c))||W.family;\nfunction nextFamily(){ if(W.fam2){ W.family=W.fam2; W.fam2=null; W.family.t=0; rec('family','next in line, gate '+(W.family.gx?2:1)); } } /* the family waiting at the other gate is next */\nfunction byeTick(f,dt){\n"+body+"\nfunction removeFamily(){")
rep("  if(W.fam2){ W.family=W.fam2; W.fam2=null; W.family.t=0; rec('family','next in line, gate '+(W.family.gx?2:1)); } } /* the family waiting at the other gate is next */\n//","  nextFamily(); }\n//")
rep("  const f=W.family; famGlow(f);\n","  for(const b of W.byes.slice())byeTick(b,dt);\n  const f=W.family; famGlow(f);\n")
rep("function finishAdoption(c){ const f=W.family;","function finishAdoption(c){ const f=famOf(c);")
rep("homeOf(c,W.family)","homeOf(c,famOf(c))")
rep("!W.fam2&&A&&A.t>0","!W.fam2&&!W.byes.length&&A&&A.t>0")
rep("if(visitT<=0&&!famHold()&&","if(visitT<=0&&!W.byes.length&&!famHold()&&")
rep("queueLeave(); if(!W.family){ endAday()","queueLeave(); if(!W.family&&!W.byes.length){ endAday()")
rep("if(W.family)for(const m of W.family.members)if(m.g.visible)L.push(m);","for(const f of [W.family,...W.byes])if(f)for(const m of f.members)if(m.g.visible)L.push(m);")
rep("for(const f of [W.family,W.fam2]){ if(f){","for(const f of [W.family,W.fam2,...W.byes]){ if(f){")
rep("return (famGx(W.family)===G&&W.family?1:0)+","return (famGx(W.family)===G&&W.family?1:0)+W.byes.filter(f=>famGx(f)===G).length+")
rep("    const f=W.family; if(f&&f.catsGo&&f.cats&&famGx(f)===X&&f.cats.some(k=>W.cats.includes(k)&&!(k.away>0)&&!k.carried&&k.g.position.z>-h))return 1; }","    for(const f of [W.family,...W.byes])if(f&&f.catsGo&&f.cats&&famGx(f)===X&&f.cats.some(k=>W.cats.includes(k)&&!(k.away>0)&&!k.carried&&k.g.position.z>-h))return 1; }")
rep("  const ps=[...(f?f.members:[]),","  for(const b of W.byes)b.members.forEach((m,i)=>stepPerson(m,dt*pk,t,i===1));\n  const ps=[...W.byes.flatMap(b=>b.members),...(f?f.members:[]),")
rep("||!!W.family||!!W.runaway","||!!W.family||W.byes.length>0||!!W.runaway",2)
rep("!(W.stat.aday&&W.cats.length-2<adayFloor())","!(W.stat.aday&&W.cats.filter(k=>!k.leaving).length-2<adayFloor())")
# picking up a chosen cat
rep("if(c.away>0||c.outside||c.leaving||['greet','path','bye','hiding','boop'].includes(c.state))return; const wild","if(famLift(c)){ const f=W.family; if(f.cat===c)f.lift={d:gateDist(f,c)}; else f.sendT=0.3; c.path=null; c.pathEnd=null; c.goal=null; setState(c,'idle',1); rec('family','picked up '+c.name); } if(c.away>0||c.outside||c.leaving||['greet','path','bye','hiding','boop'].includes(c.state))return; const wild")
rep("function startCarry(c){","""/* Grand Adoption Day: a cat on its way to meet a family can be picked up. Set down nearer the gate it walks on from there; carried away from the gate, it stays home and the family chooses again */
const gateDist=(f,c)=>Math.hypot(c.g.position.x-famGx(f),c.g.position.z+LV().half);
/* the whole meadow in about 7 seconds, wherever a cat starts from */
const famPace=(f,c,v)=>grandDay()?clamp(gateDist(f,c)/7,1.6,2.8):v;
function famLift(c){ const f=W.family; return !!(f&&grandDay()&&(f.state==='walking'&&f.cat===c||['walking','greet'].includes(f.state)&&f.mate===c)&&c.state==='path'&&c.pathEnd==='greet'&&!c.outside&&!c.leaving); }
function famCarry(f,dt){ const c=f.cat, L=f.lift; if(!L||f.state!=='walking'||!c)return false; if(!W.cats.includes(c)||c.away>0||c.outside){ f.lift=null; return false; }
  if(c.carried){ L.t=0; return true; } L.t=(L.t||0)+dt; if((c.landTo||c.hopT>0||c.state==='boop')&&L.t<4)return true; /* let it land first */
  f.lift=null; if(gateDist(f,c)<L.d+0.4){ walkTo(c,famGx(f)+(f.mate?-0.6:0),-LV().half+0.85,'greet',famPace(f,c,1.1)); return true; }
  c.famNo=W.time+90; rec('family','kept back '+c.name); mateBack(f); f.state='wait'; f.cat=null; f.selfT=0; renderFamily(); return true; }
function startCarry(c){""")
rep("    if(f.state==='walking'&&f.cat&&f.cat.state!=='path'){","    if(famCarry(f,dt)){ f.t-=dt; } else if(f.state==='walking'&&f.cat&&f.cat.state!=='path'){")
rep("(k.fairs||0)<2&&!k.carried&&k.state!=='path'); if(c){ rec('family','self-pick","(k.fairs||0)<2&&!k.carried&&k.state!=='path'&&!(k.famNo>W.time)); if(c){ rec('family','self-pick")
# a brisk trot on the big day
rep("'greet',0.9); if(f.mate){","'greet',famPace(f,c,0.9)); if(f.mate){")
rep("clamp(0.9*gd(f.mate)/Math.max(1,gd(c)),0.9,1.5));","grandDay()?famPace(f,f.mate,1):clamp(0.9*gd(f.mate)/Math.max(1,gd(c)),0.9,1.5));")
rep("-LV().half+0.95,'greet',1.3); } } return true; }","-LV().half+0.95,'greet',famPace(f,m,1.3)); } } return true; }")
rep("(f.lateT||0)>75)return false;","(f.lateT||0)>(grandDay()&&!m.carried?12:75))return false; /* on the big day the family starts without it; it still goes home with its friend */")
rep("-LV().half+0.95,'bye',1.2); }","-LV().half+0.95,'bye',famPace(f,fr,1.2)); }")
rep("'out',f.first?0.935:0.85)","'out',f.first?0.935:grandDay()?1.6:0.85)",2)
rep("k.goAt=f.byeT+9; return;","k.goAt=f.byeT+(grandDay()?4:9); return;")
rep("window.__wm={","window.__wm={startCarry,dropCat,pickForHome,famLift,startAday,spawnFamily,fam2Ok,readyHome,setChamp:v=>(champOk=v),")
# a pair stands clear of the gate's door, and nobody walks on the spot against the fence
assert s.count("f.mate?-0.6:")==2 and s.count("+0.95,-LV().half+0.95")==3
s=s.replace("f.mate?-0.6:","f.mate?0.05:")
import re as _re
for who,a in (("m","'greet',famPace(f,m,1.3)"),("fr","'bye',famPace(f,fr,1.2)"),("f.mate","'greet',grandDay()")):
    rep("+0.95,-LV().half+0.95,"+a,"+1.35,greetZ("+who+")+0.1,"+a)
rep("-LV().half+0.85,'greet'","greetZ(c),'greet'",2)
rep("function pickForHome(c){","const greetZ=c=>-LV().half+Math.max(0.85,0.72*c.g.scale.x+0.3); /* a big cat needs more room: its nose must fit in front of the fence */\nfunction pickForHome(c){")
# strays let a cat that's meeting its family go first
rep("c.inDelay=delay; return; } c.inDelay=null;","c.inDelay=delay; return; } if(gateBusy(c.gateGx||0)&&(c.busyN=(c.busyN||0)+1)<60){ c.inDelay=0.5; return; } c.busyN=0; c.inDelay=null;")
rep("function strayIn(c,delay){","""/* somebody is saying hello or goodbye in the gate, or is nearly there: newcomers wait outside for a moment, so nobody meets nose to nose in the opening */
function gateBusy(X){ const h=LV().half; return [W.family,...W.byes].some(f=>f&&famGx(f)===X&&(f.state==='greet'||f.state==='walking'&&[f.cat,f.mate].some(c=>c&&!c.carried&&c.pathEnd==='greet'&&gateDist(f,c)<2.5+4*(c.pathSpeed||1))||f.state==='bye'&&f.cats.some(k=>W.cats.includes(k)&&k.g.position.z>-h-2))); }
function strayIn(c,delay){""")

rep("if(c.stuckP&&dist2(c.stuckP,c.g.position)<0.02){ c.path=planTo(","if(c.stuckP&&dist2(c.stuckP,c.g.position)<0.02){ c.stuckN=(c.stuckN||0)+1; if(['greet','bye'].includes(c.pathEnd)&&c.stuckN>1&&dist2(c.goal,c.g.position)<1.6){ pathDone(c); break; } /* close enough */ if(c.path.length>1&&c.stuckN%2&&dist2(wp,c.g.position)<0.6){ c.path.shift(); c.stuckP=null; c.stuckT=0; break; } /* that corner is too tight against the fence: on to the next */ c.path=planTo(")
rep("c.plan=false; c.stuckT=0;","c.plan=false; c.stuckN=0; c.stuckT=0;")
# the licked fur matches the head it grows on
rep("PK.sph(0.05,b.coat?COATS[b.coat.base].body:0xffffff,","PK.sph(0.05,b.coat?b.coat.pattern==='calico'?0xfaf6ef:COATS[b.coat.base].body:0xffffff,")
# still wedged in the opening: the newcomer leaps in over whoever stands there
rep("      if(!wp){ pathDone(c); break; }\n","      if(c.gLeap){ if(c.landTo){ c.speed=0; break; } c.gLeap=false; c.path=null; pathDone(c); break; }\n      if(!wp){ pathDone(c); break; }\n      if(c.pathEnd==='home'&&c.outside&&gateLeap(c,dt))break;\n")
rep("function strayIn(c,delay){","""function gateLeap(c,dt){ const p=c.g.position, h=LV().half, X=c.gateGx!=null&&Math.abs(p.x-c.gateGx)<3?c.gateGx:gate2Hinge&&Math.abs(p.x-GATE2_X)<Math.abs(p.x)?GATE2_X:0; if(Math.abs(p.x-X)>2.4||Math.abs(p.z+h)>2.8||c.hopT>0||c.carried){ c.glT=0; c.glP=null; return false; }
  if(!c.glP||dist2(c.glP,p)>0.35){ c.glP=p.clone(); c.glT=0; return false; } if((c.glT=(c.glT||0)+dt)<2.5)return false; c.glT=0; c.glP=null;
  const x0=X+(p.x<X?-1:1)*rand(1.1,1.8); const q=clearSpot(c,x0,-h+rand(1.9,2.6),0,false), d=Math.hypot(q.x-p.x,q.z-p.z); if(d>6.5||!inB(q.x,q.z,0.3))return false;
  c.heading=Math.atan2(q.x-p.x,q.z-p.z); c.landFrom=p.clone(); c.landLo=false; c.landHi=true; c.landTo=new V3(q.x,0,q.z); c.landK=0; c.landD=clamp(d*0.2,0.55,0.95); c.gLeap=true; c.speed=0; hop(c,1.35,c.landD+0.08); Snd.chirp(); rec('gate','leaps in '+c.name); return true; }
function strayIn(c,delay){""")
# a fresh photo can be tapped while it floats there: it opens large, as from the board
rep("function openSnap(k){","document.addEventListener('click',e=>{ const d=e.target.closest&&e.target.closest('.toast.snap,.snapFly'), r=d&&SNAPS.find(s=>s.img===d.querySelector('img').getAttribute('src')); if(!r||!$('#modal').hidden)return; if(d.classList.contains('snapFly')){ if(SF.cam)cam.want=SF.w0; SF.on=false; } d.remove(); Snd.ding(); openSnap(r.k,()=>{ closeModal(); boardPop(); }); });\nfunction openSnap(k,back){")
rep("$('#pcBack').onclick=openWall; }","$('#pcBack').onclick=back||openWall; if(back)$('#pcBack').setAttribute('aria-label','Close'); }")
rep(".toast.snap{",".toast.snap,.snapFly{pointer-events:auto!important;cursor:pointer}\n.toast.snap{")
# nobody of the kind they hope for: on the big day they come round to one that is here
rep("champOk=true; try{ pickForHome(c); } finally{ champOk=false; } } } } else f.selfT=0;","champOk=true; try{ pickForHome(c); } finally{ champOk=false; } } else { const L=W.cats.filter(k=>homeNow(k)&&(k.fairs||0)<2&&!(k.famNo>W.time)); if(L.length&&!L.some(famWish)){ f.want=pick(L).trait; f.selfT=2; renderFamily(); } } } } else f.selfT=0;")
# every Grand Adoption Day is bought on its own, each a little dearer; ordinary ones stay on sale
rep("GRAND_COST=6000;","GRAND_COST=6000, GRAND_STEP=500, GRAND_MAX=10000;")
rep("function grandOn(){ return !!W.stat.grand; }","function grandOn(){ const A=W.stat.aday; return A?!!A.grand:!!W.stat.grandNext; } /* the day that's on, or the one booked for the morning */")
rep("W.stat.aday={t:len,len,n:0,goal:adayGoal(),won:false,c0:W.cats.length};","W.stat.aday={t:len,len,n:0,goal:adayGoal(),won:false,c0:W.cats.length,grand:grandOn()}; W.stat.grandNext=0; if(grandOn()){ W.stat.grandHeld=(W.stat.grandHeld||0)+1; updateAch(); }")
rep("toast(`${hIco(IC.aday,24)} Adoption Day!`,'badge',3600);","toast(grandOn()?`${hIco(IC.grand,24)} ${T('Grand Adoption Day')}!`:`${hIco(IC.aday,24)} Adoption Day!`,'badge',3600);")
i=s.index("  {id:'grand',lv:5,up:true,"); j=s.index("\n",i)
s=s[:i]+"  {id:'grand',lv:5,name:()=>'Grand Adoption Day',desc:'8 homes: +$1500 · all day · families choose',cost:()=>Math.min(GRAND_MAX,GRAND_COST+GRAND_STEP*(W.stat.grandN||0)),avail:()=>!W.stat.aday&&!W.stat.adayWait&&!!W.stat.gate2&&(W.stat.adayWins||0)>=1,need:()=>5,buy(){ W.stat.grandN=(W.stat.grandN||0)+1; W.stat.grandNext=1; spawnFx('spark',new V3(0,3,-LV().half-2),30,2.2); (W.night||0)>0||dayLeft()<200?adayLater():startAday(); }},"+s[j:]
rep("name:()=>grandOn()?'Grand Adoption Day':'Adoption Day',get desc(){ return grandOn()?'Families all day · 8 homes: +$1500':'Families all day · 4 homes: +$500'; }","name:()=>'Adoption Day',desc:'Families all day · 4 homes: +$500'")
rep("(it.id==='grand'&&!W.stat.grand?'Win 1 Adoption Day':","(it.id==='grand'&&!(W.stat.adayWins>0)?'Win 1 Adoption Day':['grand','aday'].includes(it.id)&&(W.stat.aday||W.stat.adayWait)?'Booked':")
rep("cards=vis.filter(it=>!it.up)","cards=vis.filter(it=>!it.up&&!(it.id==='grand'&&!W.stat.gate2))")
rep("vis.filter(it=>it.up&&!(it.id==='grand'&&(W.stat.grand||!W.stat.gate2)))","vis.filter(it=>it.up)")
rep("W.stat=Object.assign({},STAT0,d.W.stat||{});","W.stat=Object.assign({},STAT0,d.W.stat||{}); if(W.stat.grand){ /* older games bought it once for good: that counts as the first one */ W.stat.grandN=W.stat.grandN||1; if(W.stat.aday)W.stat.aday.grand=true; else if(W.stat.adayWait)W.stat.grandNext=1; if(!W.stat.adayWait||W.stat.aday)W.stat.grandHeld=W.stat.grandHeld||1; W.stat.grand=0; }")
rep("()=>W.stat.adayWins||0,[1,3,10]],","()=>W.stat.adayWins||0,[1,3,10]],['grand','Grand Host','Grand Adoption Days held',()=>W.stat.grandHeld||0,[1,3,5]],")
rep('const I18N={','const I18N={"Grand Host": ["מארחים ברוב הדר", "Grand hôte", "Радушный хозяин", "Gran padrone di casa", "최고의 주최자", "名ホスト"], "Grand Adoption Days held": ["ימי אימוץ חגיגיים שנערכו", "Grandes journées d\'adoption organisées", "Проведено Больших дней усыновления", "Grandi giornate delle adozioni organizzate", "그랜드 입양의 날 개최 횟수", "グランド譲渡会の開催回数"], "Booked": ["נקבע", "Réservé", "Назначен", "Prenotata", "예약됨", "予約済み"], ')
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
