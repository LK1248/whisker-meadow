# rain: cats jump down from cat trees 1-2 s after it starts, and don't climb up while it lasts
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read().replace('\r\n','\n')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("else c.upT=0; /* petting over: stays up another 8 to 35 s, as it likes */ if(c.climb){","else c.upT=0; /* petting over: stays up another 8 to 35 s, as it likes */ if(weather.raining){ c.wetUp=(c.wetUp??rand(1,1.9))-dt; if(c.wetUp<=0&&!c.climb){ const it=c.useItem, k=it&&it.occ?it.occ.indexOf(c):-1; if(k>=0){ climbStart(c,it,k,true); c.leaveT=2.2; c.petT=0; c.purr=0; c.offer=false; } } } else c.wetUp=null; /* rain: down, petted or not */ if(c.climb){")
rep("  if(a==='perch'){ c.perchTry=0; if(!it||","  if(a==='perch'){ c.perchTry=0; if(weather.raining||!it||")
rep("function treeTap(it){ if(perchFree(it)<0||","function treeTap(it){ if(weather.raining||perchFree(it)<0||")
rep("setState(c,'perch',rand(12,20)); c.speed=0;","setState(c,'perch',rand(12,20)); c.wetUp=null; c.speed=0;")
open(p,'w',encoding='utf-8',newline='').write(s)
