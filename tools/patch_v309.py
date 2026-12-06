"""v309: belly-rub chimes climb A minor pentatonic from A3 (A C D E G) over two octaves, then start over from A3."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep(" // pentatonic steps up from G5",
    " // pentatonic steps up from G5\n"
    "  bstep(i){ if(!this.ac)return; const AM=[0,3,5,7,10], k=Math.max(0,i|0)%10, f=220*Math.pow(2,(AM[k%5]+12*Math.floor(k/5))/12), t=this.ac.currentTime; /* belly rubs: A minor pentatonic from A3, two octaves, then round again */ this.note(f,t,0.1,0.45,'sine'); this.note(f*2,t,0.02,0.3,'sine'); },")
rep("Snd.step(c.bellyN||0); c.bellyN=(c.bellyN||0)+1;", "Snd.bstep(c.bellyN||0); c.bellyN=(c.bellyN||0)+1;")
open(P, 'w', encoding='utf-8').write(s)
print('v309 applied')
