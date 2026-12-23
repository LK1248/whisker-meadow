# v444 (squirm): twisting, kicking and head tossing while held on catnip
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("/* held up, a cat turns to face you */ }", "/* held up, a cat turns to face you */\n    if(c.wildHold){ const h=c.holdT, e=Math.min(1,h*5); rz=Math.sin(h*12)*1.05*e; rx+=Math.sin(h*8.3)*0.4*e; hy=Math.sin(h*10+1)*0.8*e; hz=Math.sin(h*14)*0.4*e; legA=[Math.sin(h*23)*1.5-0.3,Math.cos(h*21)*1.5-0.3,Math.sin(h*25)*1.3,Math.cos(h*22)*1.3]; tailUp=0.2+Math.sin(h*9)*0.8; swish=0.9; swSpd=13; earOut=1; eye=1; c.heading+=Math.sin(h*9.5)*7*dt*e; } }")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
