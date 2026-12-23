# v424: after 90 s of petting any cat has had its fill and strolls off, however much it loves you (lessons and a found runaway excepted).
#       A break of 15 s starts the count again.
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("  c.petT=3; tagFor(c,3); if(!['flop','sleep','pet','eat','litter','perch','shelter','reunion'].includes(c.state))setState(c,'pet');",
    "  c.petU=W.time; c.petT=3; tagFor(c,3); if(!['flop','sleep','pet','eat','litter','perch','shelter','reunion'].includes(c.state))setState(c,'pet');")
rep("  if(c.over>=3)overReact(c);\n", """  if(c.over>=3)overReact(c);
  { const q=W.time-(c.petU??-99); if(q<3)c.petAcc=(c.petAcc||0)+dt; else if(q>15)c.petAcc=0; /* petted long enough: a happy stroll away */
    if((c.petAcc||0)>=PET_MAX&&!lessonCat(c)&&!(tips.cur&&tips.cur.c===c)&&!c.carried&&!c.outside&&!['reunion','boop','path','greet','bye'].includes(c.state)){ c.petAcc=0; c.offer=false; c.slowBlink=1.9; rec('petmax',c.name); walkAway(c,false,3.4); c.leaveT=6; if(S.cat===c){ S.cat=null; if(P.mode==='stroke'||P.mode==='catPending')P.mode='none'; } } }
""")
rep("function petMove(c,len,zone){", "const PET_MAX=90;\nfunction petMove(c,len,zone){")
io.open(P, 'w', encoding='utf-8').write(s)

p = 'tools/sim/ux_bot.js'
b = io.open(p, encoding='utf-8').read()
a = "const ok=c=>c&&!c.carried&&!c.outside&&"
assert b.count(a) == 1
b = b.replace(a, "const ok=c=>c&&!c.carried&&(!c.outside||c.state==='reunion')&&")
io.open(p, 'w', encoding='utf-8').write(b)
print('ok')
