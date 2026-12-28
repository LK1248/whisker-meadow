"""v485: treehouse taps call cats from the whole meadow and much more often, called cats wait their turn; choosing a cat for a family shows its card first"""
import re,json,os
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --- treehouse: any free cat in the meadow, 15% a tap and never more than 8 taps without one
rep("const TREE_LURE=0.05; /* chance per tap */","const TREE_LURE=0.05, OAK_LURE=0.15, OAK_SURE=8; /* chance per tap; the treehouse calls better, and by the 8th tap at the latest */\nconst oakCalled=(c,it)=>c.state!=='perch'&&(c.oakCall||0)>W.time||c.state==='walk'&&c.after==='perch'&&c.afterData===it;")
i=s.index("function treeTap(it){"); j=s.index("function ballCall(",i)
s=s[:i]+"""/* every free place is behind a cat sitting on the way up: it moves on, higher up, and the way is open */
function oakRoom(it){ if(weather.raining||oakBusy(it,null)||oakGoals(it,null).length)return false; for(const k of [7,3]){ const c=it.occ[k]; if(!c||c.climb||c.petT>0||c.leaveT>0||lessonCat(c)||k===3&&it.occ[7])continue; const t=[8,4,5,7].find(j=>j!==k&&oakMay(it,c,j)&&oakUp(it,j,k)); if(t==null)continue; if(oakClimb(c,it,t,false,k)){ it.occ[k]=null; it.occ[t]=c; c.perchY=it.spots[t][1]; c.stT=Math.max(c.stT,rand(18,26)); return true; } } return false; }
function treeTap(it){ const oak=it.kind==='oak'; if(oak)oakRoom(it); const going=W.cats.filter(c=>oak?oakCalled(c,it):c.state==='walk'&&c.after==='perch'&&c.afterData===it).length; if(weather.raining&&!oak||perchFree(it)<0||going>=(oak?Math.min(3,it.occ.slice(0,9).filter(o=>!o).length):1))return null; /* full, or enough are on their way */
  if(oak){ it.taps=(it.taps||0)+1; if(it.taps<OAK_SURE&&Math.random()>=OAK_LURE)return null; } else if(Math.random()>=TREE_LURE)return null;
  let go=null; const ok=['idle','walk','sit','watch','groom','flop','pondwatch'], c=W.cats.filter(c=>c.age>0.2&&!c.carried&&c.away<=0&&!c.outside&&!c.leaving&&(ok.includes(c.state)||oak&&c.state==='sleep'&&(W.night||0)<0.5)&&!(c.state==='walk'&&c.after&&!(oak&&['explore','pond','scratch','bed'].includes(c.after)))&&!(oak&&oakCalled(c,it))&&!lessonCat(c)&&!(c.petT>0&&handOn(c))&&(oak?c.s.full>=28:dist2(c.g.position,it.pos)<7)).sort((a,b)=>dist2(a.g.position,it.pos)-dist2(b.g.position,it.pos)).slice(0,5).find(c=>{ go=oak?oakStand(c,it,true):perchStand(c,it); return !!c.perchGo; }); if(!c)return null; /* the nearest one with a free way up; the treehouse calls from anywhere in the meadow */
  const [x,z]=go; if(oak){ it.taps=0; c.oakCall=W.time+dist2(c.g.position,it.pos)/1.2+30; } c.offer=false; goTo(c,x,z,'perch',it); c.run=true; perchStay(it); showIcon(c,'paw',1.2); Snd.chirp(); rec('treeLure',c.name); return c; }
"""+s[j:]
rep("function oakStand(c,it){","function oakStand(c,it,wait){")
rep("  if(!oakBusy(it,c))for(const [k,r] of oakGoals(it,c)){","  if(wait||!oakBusy(it,c))for(const [k,r] of oakGoals(it,c)){")
# a called cat that finds the way up taken waits beside it and tries again
rep("if(a==='perch'){ c.perchTry=0; if(!it||weather.raining&&it.kind!=='oak'||!it.spots||!perchReady(c,it)){ setState(c,'idle',rand(1,2)); return; } }","if(a==='perch'){ c.perchTry=0; if(!it||weather.raining&&it.kind!=='oak'||!it.spots||!perchReady(c,it)){ setState(c,'idle',it&&it.kind==='oak'&&(c.oakCall||0)>W.time?rand(0.5,1):rand(1,2)); return; } }")
rep("c.wetUp=null; c.oakWant=null; c.palT=0.6;","c.wetUp=null; c.oakWant=null; c.oakCall=0; c.palT=0.6;")
rep("  if(!tutQuiet()&&(W.night||0)<0.6&&W.time>(c.oakCD??","  if((c.oakCall||0)>W.time){ const K=items.find(i=>i.kind==='oak'); if(K){ oakRoom(K); const [x,z]=oakStand(c,K); if(c.perchGo){ goTo(c,x,z,'perch',K); c.run=true; } else setState(c,'watch',rand(0.5,1)); return; } }\n  if(!tutQuiet()&&(W.night||0)<0.6&&W.time>(c.oakCD??")
# --- picking a cat for a family: its card first, with Adopt on it (the very first adoption stays one tap)
rep("function openCat(c){ if(","function openCat(c,ask){ if(")
rep("choice=c.age>=1&&(W.homes.length>0","choice=!ask&&c.age>=1&&(W.homes.length>0")
rep("""<button class="cFind" id="cFind"${canFind(c)?'':' disabled'}>${FIND_SVG}<span>Find</span></button></div></div>""","""${ask?'':`<button class="cFind" id="cFind"${canFind(c)?'':' disabled'}>${FIND_SVG}<span>Find</span></button>`}</div></div>""")
rep("""<span>Stays here</span></button></div>`:''}</div>`);""","""<span>Stays here</span></button></div>`:''}${ask?`<div class="row2 cAsk"><button id="chKeep">${ask==='champ'?`${STAY_SVG}<span>Keep</span>`:'<span>Back</span>'}</button><button id="chGo">${HOME_SVG}<span>Adopt</span></button></div>`:''}</div>`);""")
rep("  $('#cFind').onclick=","  if(!ask)$('#cFind').onclick=")
rep("if(pal)$('#cPal').onclick=()=>{ Snd.pop(); openCat(pal); }; }","if(pal)$('#cPal').onclick=()=>{ Snd.pop(); if(!ask)openCat(pal); else if(homeNow(pal))champAsk(pal); }; }")
i=s.index("function champAsk(c){"); j=s.index("  $('#chGo').onclick=",i)
s=s[:i]+"function champAsk(c){ const champ=(c.fairs||0)>=2; tagFor(c,6); openCat(c,champ?'champ':'pick');\n"+s[j:]
rep("$('#chKeep').onclick=()=>{ closeModal(); c.forever=true;","$('#chKeep').onclick=()=>{ closeModal(); if(!champ)return; c.forever=true;")
rep("if((c.fairs||0)>=2&&!champOk){","if(W.homes.length&&!champOk||(c.fairs||0)>=2&&!champOk){")
rep("rec('family','self-pick '+c.name); pickForHome(c);","rec('family','self-pick '+c.name); champOk=true; try{ pickForHome(c); } finally{ champOk=false; }")
rep(".cHome{display:grid;",".cAsk{margin-top:14px}.cAsk button{flex:1;min-height:54px}\n.cHome{display:grid;")
rep("window.__wm={","window.__wm={champAsk,oakGoals,")
open(P,'w',encoding='utf-8',newline='').write(s.replace('\n','\r\n') if crlf else s)
