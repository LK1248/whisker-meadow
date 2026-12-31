import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v513: at least a tenth of the cats at home are up in the treehouses, day and night (rain still sends everybody without a roof down)
rep("function oakMay(it,c,k){","""let oakKT=3; const oakNeed=()=>Math.ceil(0.1*W.cats.filter(c=>!(c.away>0)&&!c.outside&&!c.leaving).length);
function oakKeep(dt){ if((oakKT-=dt)>0)return; oakKT=0.5; if(!W.started||W.paused||weather.raining||tutQuiet())return; const K=items.filter(i=>i.kind==='oak'&&i.occ&&!i.moving); if(!K.length)return;
  const up=it=>it.occ.filter(o=>o&&o.state==='perch'&&!(o.climb&&o.climb.down)&&!(o.leaveT>0)), U=K.flatMap(up).filter(o=>W.cats.includes(o)), need=Math.min(oakNeed(),7*K.length), going=it=>W.cats.filter(c=>oakCalled(c,it)&&!c.carried).length;
  const long=(o,s)=>W.time-(o.oakUp??W.time)>s; for(const o of U)if(!(o.oakIn>0&&W.time-o.oakIn<3)){ o.oakUp=W.time; } for(const o of U)o.oakIn=W.time;
  if(U.length<=need&&!laser.active)for(const o of U)if(!o.climb&&o.stT<2&&o.s.full>=28&&!long(o,210))o.stT=2; /* waits for the next one to come up */
  if(U.filter(o=>o.stT>20&&!long(o,140)).length+K.reduce((a,i)=>a+going(i),0)>=need||(W.time<(W.oakSend||0)))return;
  const it=K.filter(i=>going(i)<2&&perchFree(i)>=0).sort((a,b)=>up(a).length+going(a)-up(b).length-going(b))[0]; if(!it)return;
  const ok=['idle','walk','sit','watch','groom','flop','pondwatch'], L=W.cats.filter(c=>c.age>0.2&&!c.carried&&!(c.away>0)&&!c.outside&&!c.leaving&&!c.hideAt&&!c.unmet&&ok.includes(c.state)&&!(c.state==='walk'&&c.after)&&!oakCalled(c,it)&&!((c.oakCall||0)>W.time)&&!lessonCat(c)&&!nipWild(c)&&!(c.petT>0)&&c.s.full>=40&&!(W.time-(c.oakIn||-999)<60)).sort((a,b)=>dist2(a.g.position,it.pos)-dist2(b.g.position,it.pos)).slice(0,6);
  W.oakSend=W.time+2; const c=L.length?pick(L):null; if(!c)return; const [x,z]=oakStand(c,it,true); if(!c.perchGo)return; c.oakAt=it; c.oakCall=W.time+dist2(c.g.position,it.pos)/0.8+30; c.offer=false; goTo(c,x,z,'perch',it); rec('oakKeep',c.name); }
function oakMay(it,c,k){""")
rep("  oakRainTick(dt);\n  weather.k","  oakRainTick(dt); oakKeep(dt);\n  weather.k")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
