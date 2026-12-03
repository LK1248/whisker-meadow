"""v220: the first petting lesson needs 5 good strokes to finish (was 3); the heart grows in 5 smaller steps to the same final size."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("const n=W.stat.good-intro.g0; if(n>=3){ endIntro(); return; }", "const n=W.stat.good-intro.g0; if(n>=INTRO_N){ endIntro(); return; }")
rep("sc=(1+0.3*n)*(1+pop)", "sc=(1+0.9*n/INTRO_N)*(1+pop)")
rep("pa.style.fillOpacity=n?(0.55+0.15*n).toFixed(2):'';", "pa.style.fillOpacity=n?(0.55+0.45*n/INTRO_N).toFixed(2):'';")
rep("if((W.stat.good||0)<3)setTimeout", "if((W.stat.good||0)<INTRO_N)setTimeout")
rep("const intro={c:null,t:0,g0:0};", "const intro={c:null,t:0,g0:0}, INTRO_N=5; // good strokes to finish the first petting lesson")
open(P, 'w', encoding='utf-8').write(s)
print('v220 applied')
