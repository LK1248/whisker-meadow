# a playful runaway full of love isn't upset when found: it rolls over for a belly rub that can't go wrong
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read().replace('\r\n','\n')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("  c.outside=true; if(tag.c===c)tag.c=null; walkPath(c,planTo(c,ji.x","  c.runFun=runKind(c)==='zoom'; /* off on an adventure, not upset */ c.outside=true; if(tag.c===c)tag.c=null; walkPath(c,planTo(c,ji.x")
rep("tut:!W.stat.reuTut}; setState(c,'reunion');","tut:!W.stat.reuTut&&!c.runFun,fun:!!c.runFun,teach:!!c.runFun&&(bellyTeach()||!W.stat.runFunN)}; if(c.runFun){ W.stat.runFunN=(W.stat.runFunN||0)+1; rec('reunion','belly rub '+c.name); } setState(c,'reunion');")
rep("setState(c,'reunion'); c.speed=0; { const p=c.g.position;","setState(c,'reunion'); c.speed=0; if(!c.runFun){ const p=c.g.position;")
rep("U.t+=dt; c.speed=lerp(c.speed,0,Math.min(1,dt*6)); const cp","U.t+=dt; c.speed=lerp(c.speed,0,Math.min(1,dt*6)); if(U.fun){ /* lying belly up, waiting for a rub */ U.icT=(U.icT??0.8)-dt; if(U.icT<=0&&!(P.mode==='stroke'&&S.cat===c)){ U.icT=rand(4,6); showIcon(c,'h',1.6); Snd.chirp(); } return; } const cp")
rep("function reunionPet(c){ const U=c.reunion; if(!U)return; U.n++; c.purr=Math.max(c.purr,0.3+0.12*U.n);","function reunionPet(c){ const U=c.reunion; if(!U)return; U.n++; if(U.fun)W.stat.belly++; if(U.fun&&W.stat.belly>=3)unlock('belly'); c.purr=U.fun?1:Math.max(c.purr,0.3+0.12*U.n);")
rep("if(Snd.ac)Snd.note(REU_NOTES","if(U.fun)Snd.bstep(U.n-1); else if(Snd.ac)Snd.note(REU_NOTES")
rep("c.reuHalf=false; if(U.tut){","c.reuHalf=false; c.runFun=false; if(U.tut){")
rep("if(U&&U.n<5){ if(!c.reuHalf)","if(U&&U.n<5&&!U.fun){ if(!c.reuHalf)")
rep("c.reunion.tut&&c.reunion.n<5","(c.reunion.tut||c.reunion.teach)&&c.reunion.n<5")
rep("label:()=>hIco(STRESS,26)+","label:()=>{ const q=reuTutCat(); return q&&q.reunion.fun?hIco(H_HEART,26)+hIco(H_HEART,26):hIco(STRESS,26)+")
rep("+hIco(H_HEART,26),done:()=>!reuTutCat()}","+hIco(H_HEART,26); },done:()=>!reuTutCat()}")
rep("const free=!c.carried&&!(c.trap>0), inv=free&&(c.s.aff>=75||c.offer), grd","const free=!c.carried&&!(c.trap>0), inv=free&&(c.s.aff>=75||c.offer||c.state==='reunion'), grd")
rep("c.glow.position.y=c.state==='flop'?","c.glow.position.y=st==='flop'?")
# any stroke anywhere at any speed counts as a good rub
rep("  if(zone==='tail'){ c.over+=len/260;","  const fun=c.state==='reunion'&&c.reunion&&c.reunion.fun; /* this belly rub can't go wrong */ if(zone==='tail'&&!fun){ c.over+=len/260;")
rep("  if(x>tf){ // too fast","  if(fun)gain=gap*PET_RATE; else if(x>tf){ // too fast")
rep("!br.c&&!['flop','sleep'].includes(c.state)){ c.petIdle=0;","!br.c&&!['flop','sleep','reunion'].includes(c.state)){ c.petIdle=0;")
i=s.index("function animateCat(c,dt,t){"); j=s.index("st=c.state",i); assert j-i<900,j-i
s=s[:j]+"st=c.state==='reunion'&&c.reunion&&c.reunion.fun?'flop':c.state"+s[j+len("st=c.state"):]
open(p,'w',encoding='utf-8',newline='').write(s)
