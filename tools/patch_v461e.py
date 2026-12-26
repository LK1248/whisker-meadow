# v461e: a door pressed against a cat tries the other way; no re-planning to a stale goal; pairs line up and go straight through
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("G.hold<2.5){ G.hold+=dt; /*","G.hold<2.5){ G.hold+=dt; if(want&&open<0.15&&(G.flip=(G.flip||0)+dt)>0.35){ G.flip=0; G.d=-G.d; } /* hardly open and somebody leaning on it: try the other way */ /*")
rep("c.path=pondDetour(c.g.position,pts); c.pathEnd=end;","c.goal=null; c.path=pondDetour(c.g.position,pts); c.pathEnd=end;")
rep("&&!(k.goAt>f.byeT)){","&&!(k.goAt>f.byeT&&f.cats.some(o=>o!==k&&W.cats.includes(o)&&o.g.position.z>-h-1))){")
rep("planTo(k,G,-h+0.6):[]),new V3(G+0.05,0,-h+0.3),new V3(G+0.05,0,-h-0.9)","planTo(k,G+0.05,-h+1.1):[]),new V3(G+0.05,0,-h-0.9)")
rep("planTo(k,gx,-h+0.75):[]),new V3(gx,0,-h+0.3),new V3(gx,0,-h-0.9-o*0.4)","planTo(k,gx,-h+1.1):[]),new V3(gx,0,-h-0.9)")
rep("k.goAt=f.byeT+1.5; return; }","k.goAt=f.byeT+9; return; }")
open(p,'w',encoding='utf-8',newline='').write(s)
