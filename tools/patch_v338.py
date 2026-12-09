# v338: collisions, round 2
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# a cat heading for a litter box or bed that another cat just took waits nearby instead of walking into it (it ignores that item's outline while heading there)
rep("case 'walk': if(c.after==='play'&&c.afterData)c.target.copy(c.afterData.pos);",
"case 'walk': if(c.after==='play'&&c.afterData)c.target.copy(c.afterData.pos);\n      if((c.after==='litter'||c.after==='bed')&&c.afterData&&c.afterData.occupant&&c.afterData.occupant!==c&&dist2(c.g.position,c.afterData.pos)<2.6){ c.after=null; c.afterData=null; setState(c,'idle',rand(1.5,3)); if(c.litterNeed>60)c.litterNeed=60; break; } /* taken: wait a little way off */")
io.open(p,'w',encoding='utf8').write(s); print('ok')
# petting demo: a finger whose fur ray grazes past the cat for a frame kept snapping to a sharp curl (one-frame flicker mid-stroke); a miss now keeps that finger's last good reading
s=io.open(p,encoding='utf8').read()
rep("const x=fg.position.x, z0=fg.position.z, L1=fg.j.position.z, L2=L1*0.85, y0=demoSurfY(D,x,z0); if(y0===null)continue;\n    const by=0.012+clamp(y0+rf-0.012,-0.14,0.03), y1=demoSurfY(D,x,z0+L1), y2=demoSurfY(D,x,z0+L1+L2);",
"const x=fg.position.x, z0=fg.position.z, L1=fg.j.position.z, L2=L1*0.85; let y0=demoSurfY(D,x,z0); if(y0===null)y0=fg.sy0??null; if(y0===null)continue;\n    let y1=demoSurfY(D,x,z0+L1), y2=demoSurfY(D,x,z0+L1+L2); fg.m1=y1===null?(fg.m1||0)+1:0; fg.m2=y2===null?(fg.m2||0)+1:0; if(y1===null&&fg.m1<=3&&fg.sy1!=null)y1=fg.sy1; if(y2===null&&fg.m2<=3&&fg.sy2!=null)y2=fg.sy2; fg.sy0=y0; if(fg.m1<=3)fg.sy1=y1; if(fg.m2<=3)fg.sy2=y2; /* a brief grazing miss (up to 3 frames) reuses the last reading; a real overhang still curls */\n    const by=0.012+clamp(y0+rf-0.012,-0.14,0.03);")
io.open(p,'w',encoding='utf8').write(s); print('ok2')
s=io.open(p,encoding='utf8').read()
rep(",readyHome,homeLock,setPT,",",readyHome,homeLock,demoGood,setPT,")
io.open(p,'w',encoding='utf8').write(s); print('ok3')
# ...and where the finger base slides off the head onto the lower back, base and middle read different surfaces for a frame: cap how far a finger may bend or drop per frame
s=io.open(p,encoding='utf8').read()
rep("fg.position.y=lerp(0.012,by,w); fg.rotation.x=lerp(curl,a1,w); fg.j.rotation.x=lerp(curl*0.9,clamp(a2-a1,-0.3,1.3),w); }",
"""let ny=lerp(0.012,by,w), nr=lerp(curl,a1,w), nj=lerp(curl*0.9,clamp(a2-a1,-0.3,1.3),w);
    if(fg.cy!=null&&D.cf===D.fr-1){ ny=fg.cy+clamp(ny-fg.cy,-0.012,0.012); nr=fg.cr+clamp(nr-fg.cr,-0.12,0.12); nj=fg.cj+clamp(nj-fg.cj,-0.12,0.12); } /* smooth: no one-frame jumps */
    fg.position.y=fg.cy=ny; fg.rotation.x=fg.cr=nr; fg.j.rotation.x=fg.cj=nj; }
  D.cf=D.fr;""")
rep("function demoConform(D,w,curl){ const h=D.h;","function demoConform(D,w,curl){ const h=D.h; D.fr=(D.fr||0)+1;")
io.open(p,'w',encoding='utf8').write(s); print('ok4')
