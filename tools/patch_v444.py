# v444: a cat gone crazy on catnip can be picked up, but squirms hard, breaks free within 1-2 s and carries on; families can't choose it meanwhile
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)


# carrying
rep("P.mode='carry'; P.cat=c; setState(c,'carried');", "const wild=nipWild(c); P.mode='carry'; P.cat=c; setState(c,'carried');")
rep("  c.tol=c.s.aff>=75?9999:4+c.s.aff*0.12; /* love sets how long a cat puts up with being held */", "  c.wildHold=wild; c.tol=wild?1+clamp(c.s.aff/100,0,1):c.s.aff>=75?9999:4+c.s.aff*0.12; /* love sets how long a cat puts up with being held; on catnip 1 to 2 s at most */")
rep("if(c.holdT>=c.tol){ if(c.s.aff<35){", "if(c.holdT>=c.tol){ if(c.s.aff<35&&!c.wildHold){")
rep("function dropCat(c){ if(!c.carried)return; ", "function dropCat(c){ if(!c.carried)return; if(nipFlee(c))return; ")
rep("function hopFree(c){ ", "function hopFree(c){ if(nipFlee(c))return; ")
rep("function nipNext(c){", """function nipFlee(c){ /* let go while crazy: it dashes off and carries on */ const w=c.wildHold, N=c.nip, p=c.g.position; c.wildHold=false; if(!w||!N||c.carryOut||!inB(p.x,p.z,0.3)){ if(w)c.nip=null; return false; }
  c.carried=false; if(P.cat===c)P.mode='none'; W.stat.drops++; setState(c,'nip',60); let best=null,bd=-1; const a0=Math.atan2(p.x-camera.position.x,p.z-camera.position.z); for(let i=0;i<10;i++){ const a=a0+(i-5)*0.55+rand(-0.2,0.2), x=clampX(p.x+Math.sin(a)*5,0.5), z=clampZ(p.z+Math.cos(a)*5,0.5), d=dist2({x,z},p)-Math.abs(i-5)*0.15; if(d>bd&&!inPond(x,z,0.4)){ bd=d; best=new V3(x,0,z); } }
  N.ph='zoom'; N.t=1.7; N.d=0; N.to=best; c.purr=0; hop(c,0.3,0.4); Snd.chirp(); handVis(); return true; }
function nipNext(c){""")
# the squirm
rep("  if(c.carried){ const k=c.holdT/c.tol, kit=c.age<0.7;", "  if(c.carried){ const k=c.wildHold?1:c.holdT/c.tol, kit=c.age<0.7; if(c.wildHold&&c.swP){ c.swP.vz+=(Math.sin(t*17)+Math.sin(t*11.3))*dt*26; } /* catnip: thrashing about */")
# adoption
rep("function readyHome(c){", "function homeNow(c){ return readyHome(c)&&!nipWild(c); } /* not while it is crazy on catnip */\nfunction readyHome(c){")
rep("function pickAim(){ const r=W.cats.filter(readyHome);", "function pickAim(){ const r=W.cats.filter(homeNow);")
rep("  if(W.pickHome&&readyHome(c)&&(c.iconKind", "  if(W.pickHome&&homeNow(c)&&(c.iconKind")
rep("const c=W.cats.find(k=>readyHome(k)&&famWish(k)", "const c=W.cats.find(k=>homeNow(k)&&famWish(k)")
rep("f.mate=fr&&bv>=65&&readyHome(fr)", "f.mate=fr&&bv>=65&&homeNow(fr)")
rep("function pickForHome(c){ const f=W.family; if(!f){ W.pickHome=false; return; }\n", "function pickForHome(c){ const f=W.family; if(!f){ W.pickHome=false; return; }\n  if(nipWild(c)||c.wildHold){ showIcon(c,'huff',1.4); return; } /* too crazy to meet a family */\n")
rep("setCatState:setState,perchHead,", "setCatState:setState,startCarry,dropCat,pickForHome,homeNow,readyHome,pickAim,perchHead,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
