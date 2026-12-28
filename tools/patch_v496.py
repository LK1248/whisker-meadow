"""v496: joining a friend on the treehouse's two-seater: a small hop in beside it, turning in the air, instead of a slide sideways"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("[...base,w(-0.98,2.89,0.12),[-0.98,2.89,0.12,'t'],[...S[k],'x']]; } /* beside a friend: turns first, then shuffles in */","[...base,w(-0.95,2.89,0.14),[...S[k],'h']]; } /* beside a friend: gathers itself, then a small hop into place, coming round to face the front on the way */")
rep("  else { const h=Math.atan2(dx,dz), J=b.m==='j',","""  else if(b.m==='h'){ const prep=0.42, dur=0.46, h=Math.atan2(dx,dz); L.y=a.y; p.x=a.x; p.z=a.z; if(L.t<prep){ c.heading=angLerp(c.heading,h,Math.min(1,dt*8)); L.h0=c.heading; L.crouch=Math.sin(Math.PI/2*clamp(L.t/0.3,0,1)); return false; }
    L.crouch=0; const q=Math.min(1,(L.t-prep)/dur), e=q*q*(3-2*q); L.q=q; L.small=true; p.x=a.x+dx*e; p.z=a.z+dz*e; L.y=a.y+up*q+0.17*4*q*(1-q); c.heading=angLerp(L.h0??h,H,e); if(q>=1){ c.heading=H; L.small=false; c.landSq=0.45; done=true; } }
  else { const h=Math.atan2(dx,dz), J=b.m==='j',""")
rep("    if(L.walk){ const a=Math.sin(L.ph)*0.62;","""    if(L.small&&q>=0){ const u=Math.sin(Math.PI*q); coreY=0.37+0.04*u; rx=lerp(-0.2,0.12,q); hx=0.05; const e=lerp(1,-0.6,q); legA=[-0.45*e,-0.45*e,0.5*e,0.5*e]; tailUp=0.45; swish=0.06; } /* a little hop */
    else if(L.crouch>0){ const u=L.crouch; coreY=lerp(0.4,0.32,u); rx=-0.08*u; hx=0.12; legA=[-0.3*u,-0.3*u,0.55*u,0.55*u]; tailUp=lerp(0.5,0.3,u); swish=0.22; swSpd=7; }
    else if(L.walk){ const a=Math.sin(L.ph)*0.62;""")
# --- in the little house: small steps to the side instead of a slide
i=s.index("function oakShuffle("); j=s.index("\nfunction oakMay(",i); f=s[i:j]
a="d=clamp(w-x,-0.7*dt,0.7*dt); if(Math.abs(d)>1e-4){ p.x+=d*C; p.z-=d*N; } }"; assert f.count(a)==1
s=s[:i]+"""const STEP_L=0.085, STEP_T=0.36; /* a small step sideways: how far, how long */
const stepE=u=>{ const q=clamp((u-0.25)/0.55,0,1); return q*q*(3-2*q); };
"""+f.replace(a,"""r=w-x;
  if(!c.stepS){ if(Math.abs(r)<0.012||!(n&&n.climb)&&(c.nuz>0||n&&n.nuz>0))return; c.stepOn=W.time; if((c.stepA||0)<0.8)return; /* gets up on its feet first */ c.stepS=Math.abs(r)<STEP_L*1.4?r:Math.sign(r)*STEP_L; c.stepU=0; }
  c.stepOn=W.time; const e0=stepE(c.stepU); c.stepU=Math.min(1,c.stepU+dt/STEP_T); const d=c.stepS*(stepE(c.stepU)-e0); p.x+=d*C; p.z-=d*N; if(c.stepU>=1){ c.stepS=0; c.stepU=0; } }""")+s[j:]
rep("const q=Math.min(1,L.t*0.9/Math.max(D,0.05)); c.heading=H; p.x=a.x+dx*q; p.z=a.z+dz*q; L.y=a.y+up*q; L.walk=1; L.ph=(L.ph||0)+dt*9; done=q>=1; }","const n=Math.max(1,Math.round(D/STEP_L)), t=clamp(L.t/STEP_T,0,n), m=Math.min(n-1,Math.floor(t)), q=(m+stepE(t-m))/n; c.heading=H; p.x=a.x+dx*q; p.z=a.z+dz*q; L.y=a.y+up*q; c.stepOn=W.time; c.stepA=Math.max(c.stepA||0,0.6); c.stepS=STEP_L*(Math.sign(dx*Math.cos(H)-dz*Math.sin(H))||1); c.stepU=t-m; done=t>=n; if(done){ c.stepS=0; c.stepU=0; } }")
rep("  if(st==='perch'&&c.climb){ const L=c.climb, q=L.q??-1; tailUp=0.25;","  if(st!=='perch'&&c.stepS)c.stepS=0; c.stepA=clamp((c.stepA||0)+(st==='perch'&&W.time-(c.stepOn??-9)<0.1?dt*5:-dt*4),0,1);\n  if(st==='perch'&&c.climb){ const L=c.climb, q=L.q??-1; tailUp=0.25;")
rep("  c.core.position.y=lerp(c.core.position.y,coreY+(c.legLift","""  if(c.stepA>0){ const A=c.stepA, sd=Math.sign(c.stepS||0), u=c.stepU||0; coreY=lerp(coreY,0.385,A)-0.012*Math.sin(Math.PI*2*u)*A; rx*=1-A; hx=lerp(hx,0.05,A); tailUp=lerp(tailUp,0.3,A); c.legs.forEach((L,i)=>{ legA[i]*=1-A; const lead=Math.sign(L.position.x)===sd, up=sd?Math.sin(Math.PI*clamp(lead?u/0.6:(u-0.4)/0.6,0,1)):0; legA[i]+=(i<2?-0.4:0.4)*up*A; L.rotation.z=lerp(L.rotation.z,sd*0.3*(lead?up:-up)*A,Math.min(1,dt*20)); }); rz=-sd*0.05*Math.sin(Math.PI*2*u)*A; c.stepZ=true; } else if(c.stepZ){ c.stepZ=false; c.legs.forEach(L=>{ L.rotation.z=0; }); } /* one side's paws, then the other's */
  c.core.position.y=lerp(c.core.position.y,coreY+(c.legLift""")
rep("if(!two){ it.nuzAt=null; return; }","if(!two){ it.nuzAt=null; for(const c of [a,b])if(c&&c.nuz>0)c.nuz=0; return; } /* a rub cut short is over */")
rep("window.__wm={","window.__wm={oakTick,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
