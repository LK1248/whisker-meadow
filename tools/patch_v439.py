# v439: butt taps on a perch: a cat that loves them stays up there and raises its rump; one that doesn't jumps down at the second tap
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("if(!['flop','sleep','boop'].includes(c.state))setState(c,'pet'); c.petT=2.5;", "if(!['flop','sleep','boop','perch'].includes(c.state))setState(c,'pet'); c.petT=2.5;")
rep("if(W.time-(c.petU??-99)<4&&!(c.leaveT>0)", "if(W.time-Math.max(c.petU??-99,c.buttLike?c.buttAnimT??-99:-99)<4&&!(c.leaveT>0)")
rep("['pet','idle'].includes(st)&&W.time-(c.buttAnimT??-99)<BUTT_HOLD;", "(['pet','idle'].includes(st)||st==='perch'&&!c.climb)&&W.time-(c.buttAnimT??-99)<BUTT_HOLD;")
rep("else if(st==='perch'){ coreY=0.3; hx=0.15; legA=[1.3,1.3,-1.3,-1.3]; baseY=c.perchY||1.15; tailUp=-1.2; swish=0.25; }",
    "else if(st==='perch'){ const b=c.climb?0:(c.buttK||0), k=b*b*(3-2*b); /* loafing, or rump up for butt taps */ coreY=lerp(0.3,coreY,k); hx=lerp(0.15,hx,k); legA=[1.3,1.3,-1.3,-1.3].map((v,i)=>lerp(v,legA[i],k)); baseY=c.perchY||1.15; tailUp=lerp(-1.2,tailUp,k); swish=lerp(0.25,swish,k); }")
rep("setCatState:setState,treeTap,", "setCatState:setState,treeTap,buttTap,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
