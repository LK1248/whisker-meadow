"""v489: two cats in the treehouse's house: once per rain the left one rubs its head on its neighbour"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("let OAKWET=false;","let OAKWET=false; const NUZ=2.8; /* how long a head rub takes */\nconst nuzK=c=>{ const t=NUZ-c.nuz, k=clamp(Math.min(t/0.7,c.nuz/0.7),0,1); return k*k*(3-2*k); }, handsOff=c=>!(c.petT>0)&&!(c.buttK>0)&&!(c.leaveT>0);\nfunction nuzTick(it,dt){ /* bonded or not */ const a=it.occ[9], b=it.occ[4], two=a&&b&&!a.climb&&!b.climb; if(!two){ it.nuzAt=null; return; }\n  if(a.nuz>0){ b.stillT=W.time+0.1; b.shake=a.shake=0; const w=a.nuz; a.nuz=handsOff(a)?Math.max(0,a.nuz-dt):0; if(w>NUZ*0.55&&a.nuz<=NUZ*0.55&&a.nuz>0){ const p=a.g.position.clone().lerp(b.g.position,0.5), h=OAK_R; spawnFx('h',new V3(p.x+Math.sin(h)*0.95,p.y+0.62,p.z+Math.cos(h)*0.95),1,0,0.2); } return; }\n  if(!weather.raining||it.nuzDone)return; if(it.nuzAt==null)it.nuzAt=W.time+rand(1.5,4); if(W.time>=it.nuzAt&&handsOff(a)&&handsOff(b)&&!(a.shake>0)&&!(b.shake>0)){ it.nuzDone=true; a.nuz=NUZ; } }")
rep("it.houseT=0; it.cozy=false;","it.houseT=0; it.cozy=false; it.nuzDone=false; it.nuzAt=null;")
rep("    if(!on){ const c=O[9]; if(c&&!c.climb&&W.time>it.splitAt","    nuzTick(it,dt); if(!on){ const c=O[9]; if(c&&!c.climb&&!(c.nuz>0)&&W.time>it.splitAt")
# pose: leans over, eyes closed, one slow stroke down and up along the other's cheek
rep("    else if(c.swat>0&&c.swToy&&!c.climb){","    else if(c.nuz>0&&!c.climb){ const u=nuzK(c), q=Math.sin((NUZ-c.nuz)/NUZ*Math.PI*3); hx=lerp(hx,0.02-0.2*q,u); hy=0.3*u; hz=(-0.34-0.1*q)*u; eye=lerp(eye,0.08,u); earOut=0.12; }\n    else if(c.swat>0&&c.swToy&&!c.climb){")
rep("/* butt taps: neck stretches forward and a bit up */ c.head.position","/* butt taps: neck stretches forward and a bit up */ if(c.nuz>0&&c.state==='perch'){ const u=nuzK(c); FL_V.x+=0.06*u; FL_V.y+=0.025*u*Math.sin((NUZ-c.nuz)/NUZ*Math.PI*3); } c.head.position")
rep("setState(c,'perch',it.kind==='oak'?rand(35,70):rand(12,20));","setState(c,'perch',it.kind==='oak'?rand(35,70):rand(12,20)); c.nuz=0;")
# the neighbour's head stays just as it is
rep("  { const kh=c.shake>0&&","  if(!(c.stillT>W.time)){ const kh=c.shake>0&&")
rep("c.head.rotation.z=lerp(c.head.rotation.z,hz,kh); } c.head.rotation.y=lerp(c.head.rotation.y,hy,Math.min(1,dt*(c.snap>0?20:5)));","c.head.rotation.z=lerp(c.head.rotation.z,hz,kh); c.head.rotation.y=lerp(c.head.rotation.y,hy,Math.min(1,dt*(c.snap>0?20:5))); }")
# --- the stray's picture waits 8 seconds, not 5
rep("PEEK_FROM=10, PEEK_T=5,","PEEK_FROM=10, PEEK_T=8,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
