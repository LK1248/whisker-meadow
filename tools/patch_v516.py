import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v516: a curled-up tail wraps round the cat's side instead of winding up inside its own rump
rep("const bd=(c.tailB||0)*f*2.4; x+=","const bd=Math.min(1,c.tailB||0)*f*2.4; x+=")
rep("+Math.sin(bd)*sp; y+=","+Math.sin(bd)*sp*(c.tailSd||1); y+=")
rep("tailUp=0.22; swish=0.03; eye=1; bend=w; }","tailUp=0.22; swish=0.03; eye=1; bend=w; c.tailSd=1; }")
rep("  c.tailB=lerp(c.tailB||0,bend,k);","  const out=c.climb&&c.climb.down&&c.climb.oak&&(c.climb.k===4||c.climb.k===9)&&c.climb.i>0; if(out)tailUp=lerp(-0.25,1.1,clamp((c.climb.q||0)*2.6-1.0,0,1)); /* out of the little house: the tail streams up behind */\n  c.tailB=lerp(c.tailB||0,bend,out?Math.min(1,dt*16):k);")
rep("z-=Math.cos(th)*Math.cos(bd)*sp; m.position.set(x,y,z); });","""z-=Math.cos(th)*Math.cos(bd)*sp;
    if(wr>0){ wa+=sp/Math.hypot(0.42*Math.cos(wa),0.64*Math.sin(wa)); const e=f*f*(3-2*f), wx=(c.tailSd||1)*0.42*Math.sin(wa)*(1+0.06*Math.sin(t*1.3)*f*f), wy=0.3*Math.min(0,tailUp)*e, wz=-c.tail[0].parent.position.z-0.64*(c.tail[0].parent.position.z/-0.52)*Math.cos(wa); m.position.set(lerp(x,wx,wr),lerp(y,wy,wr),lerp(z,wz,wr)); }
    else m.position.set(x,y,z); });""")
rep(" const sp=0.075*(c.tailLen||1); let x=0,y=0,z=0;"," const sp=0.075*(c.tailLen||1), wr=clamp((c.tailB-1)/1.1,0,1); let x=0,y=0,z=0,wa=0.1; /* wr: wrapped round the hip */")
rep("bend=2.3; c.tailB=Math.max(c.tailB||0,1.6); if(c.stepA>0)","bend=2.3; c.tailSd=-1; if(c.buttK<0.1||!c.buttK)tailUp=-0.6; if(c.stepA>0)")
rep("if(L.cu===L.i&&L.i||L.down&&L.oak&&!L.i&&(L.k===4||L.k===9))bend=2.3;","if(L.cu&&!L.down||L.down&&L.oak&&!L.i&&(L.k===4||L.k===9)){ bend=2.3; c.tailSd=-1; }")
rep("if(c.useItem&&(c.useItem.tier||1)>=3){ bend=2.3;","if(c.useItem&&(c.useItem.tier||1)>=3){ bend=2.3; c.tailSd=1;")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
