# v340: landscape phones - lesson demo panels move to the top corners and shrink, so the lesson cat in the middle stays visible
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("#demo .good{left:calc(50% + 5px)}",
"#demo .good{left:calc(50% + 5px)}\n@media (orientation:landscape) and (max-height:560px){ #demo .dp{width:min(230px,27vw);top:calc(56px + env(safe-area-inset-top,0px))} #demo .bad{right:auto;left:calc(8px + env(safe-area-inset-left,0px));transform-origin:0 30%} #demo .good{left:auto;right:calc(8px + env(safe-area-inset-right,0px))} }")
io.open(p,'w',encoding='utf8').write(s); print('ok')
s=io.open(p,encoding='utf8').read()
# the lesson's heart pips sit between the two corner panels in landscape
rep("#demo .good{left:auto;right:calc(8px + env(safe-area-inset-right,0px))} }","#demo .good{left:auto;right:calc(8px + env(safe-area-inset-right,0px))} body.demoOn #pips{top:calc(58px + env(safe-area-inset-top,0px))} }")
# petting demo: fingers never straighten past their resting curl (no sticking up at the neck; a frame of digging into the fur is fine)
rep("clamp(Math.atan2(by-(y1+rf),L1),-0.08,1.5)","clamp(Math.atan2(by-(y1+rf),L1),0.55,1.5)")
io.open(p,'w',encoding='utf8').write(s); print('ok2')
s=io.open(p,encoding='utf8').read()
rep("nj=lerp(curl*0.9,clamp(a2-a1,-0.1,1.3),w);","nj=lerp(curl*0.9,clamp(a2-a1,0.45,1.3),w);")
io.open(p,'w',encoding='utf8').write(s); print('ok3')
s=io.open(p,encoding='utf8').read()
# boop demo bubble: no room above the cat (short landscape screens) -> float beside it instead of sliding down over its head
rep("x=clamp(p.x-r.width/2,8,innerWidth-r.width-8), y=clamp(p.y-r.height-70,8,innerHeight-r.height-8);",
"side=p.y-r.height-70<8, x=side?(p.x+70+r.width<=innerWidth-8?p.x+70:clamp(p.x-70-r.width,8,innerWidth-r.width-8)):clamp(p.x-r.width/2,8,innerWidth-r.width-8), y=side?clamp(p.y-r.height*0.6,8,innerHeight-r.height-8):clamp(p.y-r.height-70,8,innerHeight-r.height-8);")
rep("body.demoOn #pips{top:calc(58px + env(safe-area-inset-top,0px))} }","body.demoOn #pips{top:calc(58px + env(safe-area-inset-top,0px))} #boopDemo{width:min(180px,30vw)} }")
io.open(p,'w',encoding='utf8').write(s); print('ok4')
