"""v352: the camera follows a welcomed stray all the way to its spot in the meadow"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("k.t+=dt; /* walk in with the new stray */\n    if(!cs.length||camUser()||cam.meet||lessonOn()||k.t>k.dur)cam.sf=null;",
    "k.t+=dt; /* walk in with the new stray */\n    if(cs.some(c=>c.path&&c.pathEnd==='home'))k.dur=Math.max(k.dur,k.t+1.8); /* keep following until it reaches its spot, then ease out */\n    if(!cs.length||camUser()||cam.meet||lessonOn()||k.t>k.dur||k.t>30)cam.sf=null;")
rep("cam.target.x=lerp(cam.target.x,x,Math.min(1,dt*3.2*w)); cam.target.z=lerp(cam.target.z,z,Math.min(1,dt*3.2*w)); clampTarget(); } }",
    "cam.target.x=lerp(cam.target.x,x,Math.min(1,dt*3.2*w)); cam.target.z=lerp(cam.target.z,z,Math.min(1,dt*3.2*w)); clampTarget();\n      if(k.w==null)k.w=cam.want; cam.want=Math.min(k.w,6); } } /* close enough to see it walk in */")
open(p,'w',encoding='utf-8').write(s); print('patched v352')
