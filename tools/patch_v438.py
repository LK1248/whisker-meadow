# v438: tapping a cat tree (or gym) has a 5% chance per tap to tempt a nearby cat up; after petting on a perch the cat may stay
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("else Snd.pop(); it.boing=1; }\n}", "else Snd.pop(); it.boing=1; if(it.kind==='tree'||it.kind==='gym')treeTap(it); }\n}")
rep("function ballCall(it,by,n=3){", """const TREE_LURE=0.05; /* chance per tap */
function treeTap(it){ if(perchFree(it)<0||W.cats.some(c=>c.state==='walk'&&c.after==='perch'&&c.afterData===it))return null; /* full, or one is already on its way */ if(Math.random()>=TREE_LURE)return null;
  const ok=['idle','walk','sit','watch','groom','flop','pondwatch'], c=W.cats.filter(c=>c.age>0.2&&!c.carried&&c.away<=0&&!c.outside&&!c.leaving&&ok.includes(c.state)&&!(c.state==='walk'&&c.after)&&!lessonCat(c)&&!(c.petT>0&&handOn(c))&&dist2(c.g.position,it.pos)<7).sort((a,b)=>dist2(a.g.position,it.pos)-dist2(b.g.position,it.pos))[0]; if(!c)return null;
  const [x,z]=approach(c,it,it.kind==='gym'?1.75:itemR(it)+0.6); c.offer=false; goTo(c,x,z,'perch',it); c.run=true; showIcon(c,'paw',1.2); Snd.chirp(); rec('treeLure',c.name); return c; }
function ballCall(it,by,n=3){""")
# after petting: it may well stay
rep("c.stT=Math.max(c.stT,3); if(c.climb&&c.climb.down", "if(!c.upT)c.upT=rand(8,35); c.stT=Math.max(c.stT,c.upT); if(c.climb&&c.climb.down")
rep("&&c.climb.t<=0)c.climb=null; } if(c.climb){", "&&c.climb.t<=0)c.climb=null; } else c.upT=0; /* petting over: stays up another 8 to 35 s, as it likes */ if(c.climb){")
rep("rec('petmax',c.name); walkAway(c,false,3.4); c.leaveT=6;", "rec('petmax',c.name); if(c.state==='perch'&&Math.random()<0.5){ c.petT=0; c.purr=0; c.stT=rand(10,30); } /* had enough, but the view is nice */ else walkAway(c,false,3.4); c.leaveT=6;")
rep("setCatState:setState,reunionStart,", "setCatState:setState,treeTap,reunionStart,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
