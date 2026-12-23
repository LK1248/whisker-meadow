# v448: prefers the closest leap; more room around the gym's scratching pad
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("v=R*3+Math.hypot(x-p.x,z-p.z)*0.5", "v=R*8+Math.hypot(x-p.x,z-p.z)*0.4")
rep("if(!partsClear(it,x,z,a+Math.PI,sc,0.04))continue;", "if(!partsClear(it,x,z,a+Math.PI,sc,0.01))continue;")
rep("[0.7*G_K,0,0.24,1],[-1.13*G_K", "[0.7*G_K,0,0.29,1],[-1.13*G_K")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
