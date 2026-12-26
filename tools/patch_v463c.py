# v463c: the road runs on into the mist both ways
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("p:[0,0.012,rz],s:[90,0.02,2.3]","p:[0,0.012,rz],s:[RL,0.02,2.3]")
rep("const rz=-h-9.5;\n","const rz=-h-9.5, RL=480; /* long enough that both ends are lost in the mist */\n")
rep("p:[0,0.02,rz+e],s:[90,0.03,0.12]","p:[0,0.02,rz+e],s:[RL,0.03,0.12]")
rep("  for(let x=-44;x<44;x+=2.4)grp.add(mesh(G.box,0xf6d34a,{p:[x,0.026,rz],s:[1.2,0.01,0.1],cast:false}));","  { const D=instancer(); for(let x=-68*2.4;x<=68*2.4;x+=2.4)D.put(G.box,0xf6d34a,null,[x,0.026,rz],[1.2,0.01,0.1]); D.build(grp); }")
open(p,'w',encoding='utf-8',newline='').write(s)
