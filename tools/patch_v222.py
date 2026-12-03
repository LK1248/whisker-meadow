"""v222: the petting-lesson cards are mirrored so their cats face the same way as the lesson cat (head to the right).
The speed bars fill right-to-left with the hand, the scratch marks mirror with the scene, the purr note stays readable."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("#demo .dp canvas{position:absolute;inset:0;width:100%;height:100%;display:block}",
    "#demo .dp canvas{position:absolute;inset:0;width:100%;height:100%;display:block;transform:scaleX(-1)}#demo .scr svg{transform:scaleX(-1)}"
    "#demo .pb i{left:auto!important;right:0}#demo .pb i:after{right:auto;left:0;background:radial-gradient(circle at 30% 50%,#fff 0 25%,rgba(255,255,255,0) 70%)!important}")
rep("D.purr.scale.setScalar(0.38);", "D.purr.scale.set(-0.38,0.38,1); /* the card is mirrored; keep the note the right way round */")
open(P, 'w', encoding='utf-8').write(s)
print('v222 applied')
