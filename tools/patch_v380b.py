"""v380b: Adoption Day runs from morning until dusk (bought too late in the day, it waits for the next morning); after the goal, families come at the usual pace;
the meadow never drops below a third full (a bonded pair counts as two); a stray that's owed gets the gate between families"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep("const ADAY_LEN=720,","const ADAY_LEN=420,")
rep("function startAday(){ W.stat.aday={t:ADAY_LEN,",
"""function dayLeft(){ if(!W.dayOn)return 1e9; for(let s=0;s<DAYLEN;s+=3){ if(Math.sin(((dayT+s)%DAYLEN)/DAYLEN*Math.PI*2)+0.5<0.15)return s; } return DAYLEN; } /* seconds of daylight left */
function adayFloor(){ return Math.max(3,Math.ceil(LV().cap/3)); } /* Adoption Day never empties the meadow */
function adayOpen(){ const A=W.stat.aday; return !!A&&!A.won&&W.cats.length>adayFloor(); } /* families one after another */
function startAday(){ const len=Math.max(120,Math.min(ADAY_LEN,dayLeft())); W.stat.aday={t:len,len,""")
rep("buy(){ (W.night||0)>0?adayLater():startAday(); }","buy(){ (W.night||0)>0||dayLeft()<200?adayLater():startAday(); }")
rep("function adayLater(){ W.stat.adayWait=1;","function adayLater(){ W.stat.adayWait=(W.night||0)>0?1:2; /* 2: wait for dusk, then the morning */")
rep("function skipNight(){ if(!W.stat.adayWait)return;","function skipNight(){ if(!W.stat.adayWait)return; W.stat.adayWait=1;")
rep("function adayTick(dt){ if(W.stat.adayWait&&!((W.night||0)>0)",
    "function adayTick(dt){ if(W.stat.adayWait===2&&(W.night||0)>0)W.stat.adayWait=1; if(W.stat.adayWait===1&&!((W.night||0)>0)")
rep("A.t-=dt; if(A.t<=0){","A.t-=dt; if(A.t<=0||(W.night||0)>0.25){ A.t=0;")
rep("clamp(A.t/ADAY_LEN,0,1)","clamp(A.t/(A.len||ADAY_LEN),0,1)")
rep("if(carQ.length<2&&W.cats.filter(readyHome).length>=carQ.length+2)queueCar();",
    "if(carQ.length<2&&adayOpen()&&!strayDue&&W.cats.filter(readyHome).length>=carQ.length+2&&W.cats.length-carQ.length-1>adayFloor())queueCar();")
rep("if(W.stat.aday&&rdy)visitT=Math.min(visitT,5); /* Adoption Day: one family after another */",
    "if(adayOpen()&&rdy&&!strayDue)visitT=Math.min(visitT,5); /* Adoption Day: one family after another, until the goal */ if(W.stat.aday&&W.cats.length<=adayFloor()&&!carQ.length)visitT=Math.max(visitT,1);")
rep("function famHold(){ return !!FAM||","function famHold(){ return !!(W.stat.aday&&!carQ.length&&(strayDue||W.cats.length<=adayFloor()))||!!FAM||")
rep("const fr=f.mate&&readyHome(f.mate)?f.mate:null;","const fr=f.mate&&readyHome(f.mate)&&!(W.stat.aday&&W.cats.length-2<adayFloor())?f.mate:null;")
rep("if(W.dropoff||carQ.length||(!gift&&","if(W.dropoff||carQ.length||(W.stat.aday&&W.family)||(!gift&&")
open(p,'w',encoding='utf-8').write(s); print('patched v380b')
