# v339: petting demo - fingers never bend up out of the fur (the neck dip between the head and body shapes made the index finger point outward)
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("clamp(Math.atan2(by-(y1+rf),L1),-0.5,1.5)","clamp(Math.atan2(by-(y1+rf),L1),-0.08,1.5)")
rep("nj=lerp(curl*0.9,clamp(a2-a1,-0.3,1.3),w);","nj=lerp(curl*0.9,clamp(a2-a1,-0.1,1.3),w);")
io.open(p,'w',encoding='utf8').write(s); print('ok')
# fingers ease toward the fur shape (a short dip at the neck barely registers) instead of only capping each frame's step
s=io.open(p,encoding='utf8').read()
rep("nr=fg.cr+clamp(nr-fg.cr,-0.12,0.12); nj=fg.cj+clamp(nj-fg.cj,-0.12,0.12);","nr=fg.cr+clamp((nr-fg.cr)*0.14,-0.12,0.12); nj=fg.cj+clamp((nj-fg.cj)*0.14,-0.12,0.12);")
io.open(p,'w',encoding='utf8').write(s); print('ok2')
# ...and the same easing while the hand is in the air, so lift-off and touch-down don't snap the fingers
s=io.open(p,encoding='utf8').read()
rep("if(w>0)demoConform(D,w,curl);","if(w>0)demoConform(D,w,curl); else demoAirEase(D);")
rep("function demoConform(D,w,curl){","function demoAirEase(D){ D.fr=(D.fr||0)+1; const go=D.cf===D.fr-1; for(const fg of D.h.fingers){ let ny=fg.position.y, nr=fg.rotation.x, nj=fg.j.rotation.x;\n    if(go&&fg.cr!=null){ ny=fg.cy+clamp(ny-fg.cy,-0.012,0.012); nr=fg.cr+clamp((nr-fg.cr)*0.2,-0.12,0.12); nj=fg.cj+clamp((nj-fg.cj)*0.2,-0.12,0.12); }\n    fg.position.y=fg.cy=ny; fg.rotation.x=fg.cr=nr; fg.j.rotation.x=fg.cj=nj; } D.cf=D.fr; }\nfunction demoConform(D,w,curl){")
io.open(p,'w',encoding='utf8').write(s); print('ok3')
