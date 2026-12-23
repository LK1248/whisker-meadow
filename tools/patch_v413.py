# v413: the cat's stats box holds still while the camera zooms or pans (it only moves if the cat would cover it or it
# would leave the screen), and glides to its new place instead of jumping
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:70])
    s = s.replace(old, new)


rep("  const c=tag.c; if(!c||intro.c||c.away>0||c.leaving||!W.started||W.paused||!$('#modal').hidden){ tag.el.hidden=true; return; }\n"
    "  const top=c.g.position.clone(); top.y+=1.25*c.g.scale.x+0.35; const s=toScreen(top); if(!s.ok){ tag.el.hidden=true; return; }",
    "  const c=tag.c; if(!c||intro.c||c.away>0||c.leaving||!W.started||W.paused||!$('#modal').hidden){ tag.el.hidden=true; tag.px=null; return; }\n"
    "  const top=c.g.position.clone(); top.y+=1.25*c.g.scale.x+0.35; const s=toScreen(top); if(!s.ok){ tag.el.hidden=true; tag.px=null; return; }")
rep("  [x,y]=besideCat(c,tag,x,y,w,hh,s.y); /* no room above the cat: float beside it */\n  tag.el.style.transform=`translate(${x}px,${y}px)`;",
    "  [x,y]=besideCat(c,tag,x,y,w,hh,s.y); /* no room above the cat: float beside it */\n"
    "  { const ct=cam.target, mv=dt>0&&tag.ct?(Math.abs(cam.dist-tag.cd)+Math.hypot(ct.x-tag.ct.x,ct.z-tag.ct.z))/dt:0; tag.cd=cam.dist; tag.ct=(tag.ct||new THREE.Vector3()).copy(ct);\n"
    "    if(tag.mvT==null)tag.mvT=0; tag.mvT=mv>0.35?0.25:Math.max(0,tag.mvT-dt); /* the camera is zooming or panning (and a moment after) */\n"
    "    if(tag.px==null||tag.pc!==c){ tag.px=x; tag.py=y; tag.pc=c; }\n"
    "    else { const b=catScrBox(c), over=tag.py<b[3]-6&&tag.py+hh>b[1]+6&&tag.px<b[2]-6&&tag.px+w>b[0]+6, off=tag.px<4||tag.py<56||tag.px+w>innerWidth-4||tag.py+hh>innerHeight-86;\n"
    "      if(!(tag.mvT>0)||over||off){ const k=Math.min(1,dt*(tag.mvT>0?12:8)); tag.px+=(x-tag.px)*k; tag.py+=(y-tag.py)*k; } } } /* holds still while the camera moves; glides, never jumps */\n"
    "  tag.el.style.transform=`translate(${tag.px.toFixed(1)}px,${tag.py.toFixed(1)}px)`;")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
