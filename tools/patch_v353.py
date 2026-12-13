"""v353: first adoption: the adopted cat walks to the car 10% faster and the camera is locked onto it"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("new V3(-3.6,0,-h-8.2)],'out',0.85); }","new V3(-3.6,0,-h-8.2)],'out',f.first?0.935:0.85); }")
rep("new V3(-3.6+o,0,-h-8.2)],'out',0.85); }); }","new V3(-3.6+o,0,-h-8.2)],'out',f.first?0.935:0.85); }); }")
rep("if(k0>=1)cam.tapG=null; } }",
    "if(k0>=1)cam.tapG=null; } }\n"
    "  { const f=W.family, cs=f&&f.first&&f.state==='bye'?f.cats.filter(k=>W.cats.includes(k)):[]; /* first adoption: the camera stays locked on the cat walking to the car */\n"
    "    if(cs.length){ const A=cam.ad||(cam.ad={t:0}); A.t+=dt; cam.tapG=null; let x=0,z=0; for(const k of cs){ x+=k.g.position.x; z+=k.g.position.z; } x/=cs.length; z/=cs.length;\n"
    "      const e=Math.min(1,A.t/1.5), r=Math.min(1,dt*(0.4+3.2*e*e)); /* slow start, then holds on */ cam.target.x=lerp(cam.target.x,x,r); cam.target.z=lerp(cam.target.z,z,r); }\n"
    "    else cam.ad=null; }")
rep("else if(P.mode==='pan'){ const p=groundAt(e,tmp); if(p&&P.moved){","else if(P.mode==='pan'){ const p=groundAt(e,tmp); if(p&&P.moved&&!cam.ad){")
open(p,'w',encoding='utf-8').write(s); print('patched v353')
