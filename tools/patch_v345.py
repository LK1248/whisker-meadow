"""v345: lessons are required. The skip buttons are gone, and if the player moves the camera
away during a lesson (pan, pinch, rotate, wheel), it glides back to the lesson's cat(s) as soon as they let go,
easing in and out over 0.75 s."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# no skipping lessons
rep("#introSkip,#lessonSkip{position:fixed;","#introSkip,#lessonSkip{display:none!important;position:fixed;")
# camera returns to the lesson cats once the player lets go
rep("function updateCamera(dt){ snapFlyTick(dt); lessonFrame(dt);",
"""const LR={on:false,busy:false,home:null,g:-1,from:null};
function lessonCamCats(){ if(cam.meet||!W.started)return null; if(intro.c)return [intro.c]; if(bt.c)return [bt.c]; if(br.c)return [br.c]; if(pl.a)return [pl.a,pl.b].filter(Boolean);
  if(tips.cur&&tips.cur.c&&tutLock())return [tips.cur.c]; return null; }
function lessonCamTick(dt){ const cs=lessonCamCats(); LR.on=!!cs; if(!cs){ LR.busy=false; LR.home=null; LR.g=-1; return; }
  const moving=['pan','pinch','rotate','dzoom'].includes(P.mode)||W.time-(cam.userT??-99)<0.25;
  if(moving){ if(!LR.home)LR.home={want:cam.want,theta:cam.theta,phi:cam.phi}; LR.g=-1; LR.busy=true; return; } /* where the lesson had the camera before the player moved it */
  if(!LR.home){ LR.busy=false; return; }
  if(LR.g<0){ const f=fitFor(cs), H=LR.home;
    if(Math.hypot(f.t.x-cam.target.x,f.t.z-cam.target.z)<0.3&&Math.abs(cam.want-H.want)<0.15&&Math.abs(angDiff(cam.theta,H.theta))<0.02&&Math.abs(cam.phi-H.phi)<0.02){ LR.home=null; LR.busy=false; cam.userT=-99; return; }
    LR.g=0; LR.from={x:cam.target.x,z:cam.target.z,want:cam.want,theta:cam.theta,phi:cam.phi}; }
  LR.g+=dt/0.75; const k0=Math.min(1,LR.g), k=k0*k0*(3-2*k0), F=LR.from, H=LR.home, ft=fitFor(cs).t; /* ease in and out */
  cam.target.x=lerp(F.x,ft.x,k); cam.target.z=lerp(F.z,ft.z,k); cam.want=lerp(F.want,H.want,k); cam.theta=F.theta+angDiff(F.theta,H.theta)*k; cam.phi=lerp(F.phi,H.phi,k); LR.busy=true;
  if(k0>=1){ LR.home=null; LR.g=-1; LR.busy=false; cam.userT=-99; } }
function updateCamera(dt){ snapFlyTick(dt); lessonCamTick(dt); lessonFrame(dt);""")
rep("function camUser(){ return W.time-(cam.userT??-99)<3; }","function camUser(){ if(LR.on)return LR.busy; return W.time-(cam.userT??-99)<3; }")
rep("if(!LF.back&&W.time-(cam.userT??-99)<4){ LF.glide=0; return; }","if(!LF.back&&(LR.on?LR.busy:W.time-(cam.userT??-99)<4)){ LF.glide=0; return; }")
p.write_text(s,encoding='utf-8'); print('patched v345')
