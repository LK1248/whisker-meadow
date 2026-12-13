"""v371: the more-space hint waits until the bigger meadow can be bought; automatic snapshots wait while you are petting, brushing, carrying, moving the camera, playing with the wand or laser, or in a close-up (belly rub, butt taps, meeting a cat), so their camera flight no longer fights yours"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("&&!(W.dropoff&&!W.dropoff.gift)&&!W.runaway; }","&&!(W.dropoff&&!W.dropoff.gift)&&!W.runaway&&!petRecent()&&!cam.close&&!cam.meet&&!['stroke','catPending','carry','pan','pinch','dzoom','wand','laser','itemMove'].includes(P.mode); } /* never fly the camera off while the player is busy with a cat */")
open(p,'w',encoding='utf-8').write(s); print('patched v371')
s=open(p,encoding='utf-8').read()
rep("{id:'space',when:()=>W.cats.length>=LV().cap&&W.level<4,","{id:'space',when:()=>W.cats.length>=LV().cap&&W.level<4&&shopCan(SHOP.find(x=>x.id==='expand')),/* only when the bigger meadow can actually be bought */")
open(p,'w',encoding='utf-8').write(s); print('space hint waits until affordable')
