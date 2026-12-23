# v433: cat tree: the top level first, the lower ones once it's taken; a found runaway always gets the hand (brushing never
#       calmed it, and the calm lesson waited forever)
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("const k=it.spots.length-1; return it.occ[k]?-1:k; } /* always the top level of a cat tree */", "const k=it.spots.length-1; if(!it.occ[k])return k; } /* the top level of a cat tree first */")
rep("function perchPick(it,p){ if(it.kind==='tree')return perchFree(it); ", "function perchPick(it,p){ if(it.kind==='tree'){ const k=it.spots.length-1; if(!it.occ[k])return k; } ")
rep("function reunionStart(c){ ", "function reunionStart(c){ if(W.tool!=='hand')setTool('hand'); /* calming takes a hand, not a brush */ ")
rep("  if(W.tool==='hand'){ if(!S.moving)return; S.last=now;", "  if(W.tool==='hand'||(W.tool==='brush'&&S.cat.state==='reunion')){ if(!S.moving)return; S.last=now;")
rep("setCatState:setState,climbStart,", "setCatState:setState,reunionStart,climbStart,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
