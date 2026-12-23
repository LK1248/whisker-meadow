# v442: brushing a cat on a perch keeps it up there, as petting does
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("if(W.time-Math.max(c.petU??-99,c.buttLike", "if(W.time-Math.max(c.petU??-99,c.brushU??-99,c.buttLike")
rep("  c.petT=3; tagFor(c,3); if(!['sleep','pet','eat','litter','perch','shelter'].includes(c.state))setState(c,'pet');\n  if(zone==='tail')", "  c.brushU=W.time; c.petT=3; tagFor(c,3); if(!['sleep','pet','eat','litter','perch','shelter'].includes(c.state))setState(c,'pet');\n  if(zone==='tail')")
rep("setCatState:setState,nipStart,", "setCatState:setState,brushScrub,nipStart,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
