"""v487: a second treehouse for the Grand sanctuary, $10,000"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --- shop: the first from level 7, one more in the Grand sanctuary
rep("OAK_COST=8000, OAK_R=0.65;","OAK_COST=8000, OAK_COST2=10000, OAK_R=0.65;")
rep("/* ---- the treehouse is a big moment:","const oakPrice=()=>countItems('oak')?OAK_COST2:OAK_COST;\n/* ---- the treehouse is a big moment:")
rep("cost:()=>OAK_COST,cats:()=>OAK_CATS,max:()=>1,","cost:oakPrice,cats:()=>OAK_CATS,max:()=>W.level>=8?2:1,")
rep("if(W.money<OAK_COST){ oakPlaceEnd(); return; } const x=g.pos.x, z=g.pos.z; oakPlaceEnd(); W.money-=OAK_COST;","const cost=oakPrice(); if(W.money<cost){ oakPlaceEnd(); return; } const x=g.pos.x, z=g.pos.z; oakPlaceEnd(); W.money-=cost;")
rep("for(let k=0;k<200&&!oakOk(q.x,q.z);k++)q=rIn(3.4);","for(let k=0;k<1500&&!oakOk(q.x,q.z);k++)q=rIn(3.4); /* a full meadow has few good spots */")
# --- cats: whichever is meant, or near
rep("const oakCalled=(c,it)=>c.state!=='perch'&&(c.oakCall||0)>W.time||","const oaksNear=(p,R)=>items.filter(i=>i.kind==='oak'&&dist2(i.pos,p)<R).sort((a,b)=>dist2(a.pos,p)-dist2(b.pos,p));\nconst oakCalled=(c,it)=>c.state!=='perch'&&c.oakAt===it&&(c.oakCall||0)>W.time||")
rep("&&!(oak&&oakCalled(c,it))&&!lessonCat(c)","&&!(oak&&(oakCalled(c,it)||(c.oakCall||0)>W.time&&c.state!=='perch'))&&!lessonCat(c)")
rep("if(oak){ it.taps=0; c.oakCall=","if(oak){ it.taps=0; c.oakAt=it; c.oakCall=")
rep("if((c.oakCall||0)>W.time){ const K=items.find(i=>i.kind==='oak'); if(K){","if((c.oakCall||0)>W.time){ const K=items.find(i=>i===c.oakAt); if(K){")
rep("c.oakRn=W.time+8; const K=items.find(i=>i.kind==='oak'); if(K&&dist2(K.pos,p)<14&&","c.oakRn=W.time+8; const K=oaksNear(p,14)[0]; if(K&&")
rep("{ const K=items.find(i=>i.kind==='oak'); if(K&&dist2(K.pos,p)<24){","{ const Ks=oaksNear(p,24), K=Ks.length>1&&Math.random()<0.4?Ks[1]:Ks[0]; if(K){")
# --- the view of each stays clear
rep("oakF=(W.savedItems||items).find(i=>i.kind==='oak'), hides=(x,z)=>{ if(!oakF)return false; const dx=x-oakF.pos.x, dz=z-oakF.pos.z, f=dx*0.523+dz*0.853; return f>0&&f<8&&Math.abs(dx*0.853-dz*0.523)<4.6; };","oakF=(W.savedItems||items).filter(i=>i.kind==='oak'), hides=(x,z)=>oakF.some(o=>{ const dx=x-o.pos.x, dz=z-o.pos.z, f=dx*0.523+dz*0.853; return f>0&&f<8&&Math.abs(dx*0.853-dz*0.523)<4.6; });")
rep("function treeOverOak(c,R,cp){ const it=items.find(i=>i.kind==='oak'); if(!it||Math.hypot(c.x-it.pos.x,c.z-it.pos.z)>12)return false; const far=c.distanceTo(cp);\n  return OAK_S.some(","function treeOverOak(c,R,cp){ const far=c.distanceTo(cp);\n  return items.some(it=>it.kind==='oak'&&Math.hypot(c.x-it.pos.x,c.z-it.pos.z)<=12&&OAK_S.some(")
rep("cp.z+P.z*a-c.z)<R+0.35; }); }","cp.z+P.z*a-c.z)<R+0.35; })); }")
# --- Rearrange: no room for one of them counts as a bad layout
rep("Math.min(3,far.length))]:it.pos; /* really somewhere else */","Math.min(3,far.length))]:it.pos; /* really somewhere else */ if(!far.length)bad+=9;")
rep("window.__wm={","window.__wm={oakPrice,oakPlaceEnd,oakCalled,")
open(P,'w',encoding='utf-8',newline='').write(s.replace('\n','\r\n') if crlf else s); print('ok 487')
