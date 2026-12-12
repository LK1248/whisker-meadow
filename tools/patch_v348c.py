"""v348 (part 3): fair badge hint flows straight into sending a cat to the fair (modal), and the camera
glides in very gently during butt taps (slow start, low steady speed)."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# fair: picking the pet tool (show0) leads straight into the 'show' step, no breather in between
rep("if(h.done&&h.done()){ if(!h.redo)hintDone.add(h.id); hideHint(); return; }",
    "if(h.done&&h.done()){ if(!h.redo)hintDone.add(h.id); hideHint(); if(h.id==='show0'){ W.show0T=W.time; hintGap=0.4; } return; }")
rep("if(hintGap>0||!W.hints||!W.started||W.paused||tips.cur||!gapOk||meetQ.length||cardQ.length)return;",
    "const fairNext=W.time-(W.show0T??-99)<8&&W.cats.some(showReady); /* step 2 of the fair lesson follows at once */\n  if(hintGap>0||!W.hints||!W.started||W.paused||tips.cur||!(gapOk||fairNext)||meetQ.length||cardQ.length)return;")
rep("if(!teachOk()&&!['pet','find','roof','show0'].includes(h.id))continue; if(!lessonGap())continue;",
    "if(fairNext&&h.id!=='show')continue; if(!(fairNext&&h.id==='show')){ if(!teachOk()&&!['pet','find','roof','show0'].includes(h.id))continue; if(!lessonGap())continue; }")
# butt taps: the camera creeps in slowly and keeps a low, steady speed
rep("const goal=4.4; if(cam.want>goal){ cam.want=Math.max(goal,cam.want*(1-0.12*dt*Math.min(1,(PZ.t-1)/1.5))); cam.dist=Math.min(cam.dist,cam.want+0.05); } /* slowly in... */",
    "const bt0=W.time-(c.buttAnimT??-99)<1.5&&P.mode!=='stroke', ez0=clamp((PZ.t-1)/(bt0?3:1.5),0,1), ezb=ez0*ez0*(3-2*ez0); /* butt taps: a much gentler glide */\n  const goal=4.4; if(cam.want>goal){ cam.want=Math.max(goal,cam.want*(1-(bt0?0.05*ezb:0.12*Math.min(1,(PZ.t-1)/1.5))*dt)); cam.dist=Math.min(cam.dist,cam.want+0.05); } /* slowly in... */")
rep("const ez=Math.min(1,(PZ.t-1)/1.5), fp=c.g.position, kp=Math.min(1,dt*0.9*Math.max(0.04,ez*ez)); /* eases in too */ cam.target.x+=(fp.x-cam.target.x)*kp; cam.target.z+=(fp.z-cam.target.z)*kp; clampTarget(); }",
    "const ez=Math.min(1,(PZ.t-1)/1.5), fp=c.g.position, kp=Math.min(1,dt*0.9*Math.max(0.04,ez*ez)); /* eases in too */\n  if(bt0){ const dx=fp.x-cam.target.x, dz=fp.z-cam.target.z, d=Math.hypot(dx,dz), st=Math.min(d*Math.min(1,dt*1.2),dt*0.45*Math.max(0.03,ezb)); if(d>1e-4){ cam.target.x+=dx/d*st; cam.target.z+=dz/d*st; } } /* at most 0.45 units/s, easing in over 3 s */\n  else { cam.target.x+=(fp.x-cam.target.x)*kp; cam.target.z+=(fp.z-cam.target.z)*kp; } clampTarget(); }")
p.write_text(s,encoding='utf-8'); print('patched v348c')
