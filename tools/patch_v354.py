"""v354: first adoption: 1 s after the cat reaches the car, the camera slowly zooms and pans out to the whole meadow (not locked)"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("    else cam.ad=null; }",
    "    else if(cam.ad){ cam.ad=null; cam.ao={t:-1}; } } /* reached the car: after a second, ease out to the whole meadow */\n"
    "  if(cam.ao){ const O=cam.ao; O.t+=dt; if(camUser()||lessonOn()||cam.meet||cam.tapG||cam.close)cam.ao=null; /* the player takes over any time */\n"
    "    else if(O.t>=0){ if(O.x==null){ const B=bnd(); Object.assign(O,{x:cam.target.x,z:cam.target.z,w:cam.want,d:cam.dist,tx:(B.x0+B.x1)/2,tz:(B.z0+B.z1)/2,tw:Math.max(cam.want,LV().zoom)}); }\n"
    "      const k0=Math.min(1,O.t/4.5), k=k0*k0*(3-2*k0); cam.target.x=lerp(O.x,O.tx,k); cam.target.z=lerp(O.z,O.tz,k); cam.want=lerp(O.w,O.tw,k); cam.dist=lerp(O.d,O.tw,k); if(k0>=1)cam.ao=null; } }")
rep("  if(!cam.tapG)cam.dist=lerp(cam.dist,cam.want,","  if(!cam.tapG&&!(cam.ao&&cam.ao.x!=null))cam.dist=lerp(cam.dist,cam.want,")
open(p,'w',encoding='utf-8').write(s); print('patched v354')
