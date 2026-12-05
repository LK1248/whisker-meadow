"""v270: the Snapshot button takes the picture the player is looking at - same camera, same framing, whole screen -
instead of flying the camera to an automatic overview. The buttons, bars and cat bubbles are left out (only the meadow
itself is in the photo). The card keeps the screen's shape, so nothing is cropped off the sides."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("  const saved={t:cam.target.clone(),d:cam.dist,w:cam.want,ph:cam.phi}; const wv=wand.g.visible, lv=laser.g.visible; wand.g.visible=false; laser.g.visible=false; tag.c=null;\n"
    "  { const B=bnd(); cam.target.set((B.x0+B.x1)/2,0.3,(B.z0+B.z1)/2-1); } cam.dist=cam.want=LV().zoom*1.15; cam.phi=0.92; updateCamera(0); W.cats.forEach(c=>c.icon.visible=false); renderer.render(scene,camera);\n"
    "  const cv=document.createElement('canvas'); cv.width=1200; cv.height=800; const x=cv.getContext('2d');\n"
    "  x.fillStyle='#fffaf2'; x.fillRect(0,0,1200,800);\n"
    "  const sw=canvas.width, sh=canvas.height, ar=1120/500; let cw=sw,ch=sw/ar; if(ch>sh){ch=sh;cw=sh*ar;}\n"
    "  x.save(); x.beginPath(); x.roundRect?x.roundRect(40,40,1120,500,28):x.rect(40,40,1120,500); x.clip(); x.drawImage(canvas,(sw-cw)/2,(sh-ch)/2,cw,ch,40,40,1120,500); x.restore();\n"
    "  Object.assign(cam,{dist:saved.d,want:saved.w,phi:saved.ph}); cam.target.copy(saved.t); wand.g.visible=wv; laser.g.visible=lv;\n",
    "  /* the player's own view, as it is now: only the in-world bubbles and tool props are left out */\n"
    "  const wv=wand.g.visible, lv=laser.g.visible; wand.g.visible=false; laser.g.visible=false; tag.c=null; const iv=W.cats.map(c=>c.icon.visible); W.cats.forEach(c=>c.icon.visible=false);\n"
    "  renderer.render(scene,camera);\n"
    "  const sw=canvas.width, sh=canvas.height, PW=1120, PH=Math.round(clamp(PW*sh/sw,380,840)), dy=PH-500; let cw=sw,ch=sw*PH/PW; if(ch>sh){ch=sh;cw=sh*PW/PH;}\n"
    "  const cv=document.createElement('canvas'); cv.width=1200; cv.height=800+dy; const x=cv.getContext('2d');\n"
    "  x.fillStyle='#fffaf2'; x.fillRect(0,0,1200,800+dy);\n"
    "  x.save(); x.beginPath(); x.roundRect?x.roundRect(40,40,PW,PH,28):x.rect(40,40,PW,PH); x.clip(); x.drawImage(canvas,(sw-cw)/2,(sh-ch)/2,cw,ch,40,40,PW,PH); x.restore();\n"
    "  W.cats.forEach((c,i)=>c.icon.visible=iv[i]); wand.g.visible=wv; laser.g.visible=lv; x.translate(0,dy);\n")
open(P, 'w', encoding='utf-8').write(s)
print('v270 applied')
