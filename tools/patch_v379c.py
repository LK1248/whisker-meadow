"""v379c: walking cats now and then leap over a cushion (bed) or a ball in their way, instead of walking around it"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep("L.push(it.kind==='tree'||it.kind==='gym'?[it.pos.x,it.pos.z,r,'big',0]:[it.pos.x,it.pos.z,r,'low',({nip:0.3,bowl:0.32,litter:0.5,bed:0.42,ball:0.45})[it.kind]||0.4]); }",
    "L.push(it.kind==='tree'||it.kind==='gym'?[it.pos.x,it.pos.z,r,'big',0,it.kind]:[it.pos.x,it.pos.z,r,'low',({nip:0.3,bowl:0.32,litter:0.5,bed:0.42,ball:0.45})[it.kind]||0.4,it.kind]); }")
rep("    if(sprint&&jumpable){ if(c.hopT<=0&&c.leapCD<=0",
"""    if(!sprint&&(o[5]==='bed'||o[5]==='ball')&&c.hopT<=0&&c.leapCD<=0&&along-o[2]<0.7&&['walk','trot','chase','stalk'].includes(c.state)&&W.time>(c.playLeapT||0)){ c.playLeapT=W.time+5; /* a cushion or a ball in the way: now and then, over it instead of around */
      if(Math.random()<(c.age<1?0.6:0.4)){ vaultOver(c,c.target); if(c.vault&&c.hopT>0){ c.leapCD=1; rec('hop',c.name+' over '+o[5]); return Math.atan2(c.vaultD.x,c.vaultD.z); } } }
    if(sprint&&jumpable){ if(c.hopT<=0&&c.leapCD<=0""")
rep("function moveToward(c,dt,speed,stop=0.15){\n","function moveToward(c,dt,speed,stop=0.15){ if(c.vault&&c.hopT>0&&c.vaultV)return vaultMove(c,c.target,dt); /* mid-leap over a toy */\n")
open(p,"w",encoding="utf-8").write(s); print("patched v379c")
s=open(p,encoding='utf-8').read()
rep("const r=itemR(it); if(!r||(it.kind==='ball'&&it.tier===1))continue;","const r=itemR(it)||(it.kind==='ball'?0.2:0); if(!r)continue; /* the small ball too: something to hop over */")
open(p,'w',encoding='utf-8').write(s); print('patched v379c part 2')
