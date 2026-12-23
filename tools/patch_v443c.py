# v443 (heads): the head also stays out from under a platform close above
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("tr=trunks(it).filter(q=>q[2]>S.y+0.1);", "tr=trunks(it).filter(q=>q[2]>S.y+0.1), ov=it.spots.map((q,i)=>spotW(it,i)).filter(q=>q.y>S.y+0.2&&q.y<S.y+1); /* platforms close above */")
rep("const sx=Math.sin(a), sz=Math.cos(a); return tr.every(", "const sx=Math.sin(a), sz=Math.cos(a); if(ov.some(q=>Math.hypot(S.x+sx*0.5*sc-q.x,S.z+sz*0.5*sc-q.z)<0.42+0.24*sc))return false; return tr.every(")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
