"""v347: petting lesson framing. The camera now places Mochi in the space the two demo cards (and the heart)
leave free: below them when they sit on top, between them when they sit at the sides, zooming out a little
when needed. Works for any window shape (a near-square window still had the cards over Mochi)."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("function updateIntro(dt){",
"""// where the petting lesson should aim the camera so the cat sits in the space the demo cards leave free
function introAim(c,dt){ if(intro.fo==null){ intro.fo=0; intro.fz=1; }
  const vis=!$('#demo').hidden&&intro.t>0.4;
  if(vis){ let [x0,y0,x1,y1]=catScrBox(c); const sh=(x1-x0)*0.08, sv=(y1-y0)*0.08; x0+=sh; x1-=sh; y0+=sv; y1-=sv; /* the box is generous: trim it */
    let ft=64, fb=innerHeight-104, fl=8, fr=innerWidth-8; const cx=(x0+x1)/2;
    for(const e of document.querySelectorAll('#demo .dp')){ if(!e||e.hidden)continue; const r=e.getBoundingClientRect(); if(r.width<2)continue;
      if(r.right>x0&&r.left<x1&&r.top<(y0+y1)/2&&!(r.bottom>y0+(y1-y0)*0.8&&r.top>y0))ft=Math.max(ft,r.bottom+10); /* above the cat */
      else if(r.bottom>y0&&r.top<y1){ if((r.left+r.right)/2<cx)fl=Math.max(fl,r.right+10); else fr=Math.min(fr,r.left-10); } } /* beside it */
    const zg=clamp(intro.fz*Math.max((y1-y0)/Math.max(60,fb-ft),(x1-x0)/Math.max(60,fr-fl),0.001)/0.95,1,1.9);
    const vh=camera.fov*Math.PI/360, g=2*cam.dist*Math.tan(vh)/innerHeight/Math.max(0.3,Math.cos(cam.phi)), og=clamp(intro.fo+((ft+fb)/2-(y0+y1)/2)*g,-1,3);
    const k=Math.min(1,dt*1.5); intro.fz=lerp(intro.fz,zg,k); intro.fo=lerp(intro.fo,og,k); }
  const p=c.g.position, fx=p.x-camera.position.x, fz=p.z-camera.position.z, fl2=Math.hypot(fx,fz)||1;
  return {t:new V3(p.x+fx/fl2*intro.fo,0.4,p.z+fz/fl2*intro.fo),z:intro.fz}; }
function updateIntro(dt){""")
rep("if(!camUser()){ cam.want=lerp(intro.w0,3.5,ee); cam.target.lerp(new V3(p.x,0.4,p.z),Math.min(1,dt*(0.6+2.4*ee))); }",
    "if(!camUser()){ const A=introAim(c,dt); cam.want=lerp(intro.w0,3.5*A.z,ee); cam.target.lerp(A.t,Math.min(1,dt*(0.6+2.4*ee))); }")
# the camera's glide back after the player moves it aims at the same spot
rep("LR.g+=dt/0.75; const k0=Math.min(1,LR.g), k=k0*k0*(3-2*k0), F=LR.from, H=LR.home, ft=fitFor(cs).t;",
    "LR.g+=dt/0.75; const k0=Math.min(1,LR.g), k=k0*k0*(3-2*k0), F=LR.from, H=LR.home, ft=intro.c&&intro.fo!=null?introAim(intro.c,0).t:fitFor(cs).t;")
p.write_text(s,encoding='utf-8'); print('patched v347')
s=p.read_text(encoding='utf-8')
rep("function startIntro(){ if(bt.c||pl.a)return;","function startIntro(){ if(bt.c||pl.a)return; intro.fo=null;")
p.write_text(s,encoding='utf-8'); print('patched v347 reset')
# butt taps count as petting for the camera: it slowly closes in on the cat the same way
s=p.read_text(encoding='utf-8')
rep("Snd.pat(); tagFor(c,3); if(!(W.time<buttEnd(c)))c.buttStart=W.time;","Snd.pat(); tagFor(c,3); if(PZ.c!==c){ PZ.c=c; PZ.t=0; } PZ.touch=W.time; /* the camera closes in, as with petting */ if(!(W.time<buttEnd(c)))c.buttStart=W.time;")
p.write_text(s,encoding='utf-8'); print('patched v347 butt zoom')
