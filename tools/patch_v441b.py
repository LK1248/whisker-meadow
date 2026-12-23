# v441 (poses): head down in the catnip; the tail swings round to the face while chasing it
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("rx=0.1; coreY=0.44; legA=[0,0,0,0]; hx=0.3+Math.sin(t*15)*0.07*(1-e)-0.1*e;", "rx=0.2; coreY=0.43; legA=[-0.2,-0.2,-0.2,-0.2]; hx=0.42+Math.sin(t*15)*0.09*(1-e);")
rep("hy=1.15*w; hx=0.12; rz=0.12*w; earOut=0.4; tailUp=0.3; swish=0.05; eye=1; bend=w; }", "hy=1.45*w; hx=0.2; rz=0.16*w; earOut=0.4; tailUp=0.22; swish=0.03; eye=1; bend=w; }")
rep("if(c.s.aff>60&&!['sleep','flop','shelter'].includes(st)", "if(c.s.aff>60&&!['sleep','flop','shelter','nip'].includes(st)")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
