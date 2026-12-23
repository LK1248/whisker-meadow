# v441: catnip: cats visit the patch every couple of minutes, sniff it, then go crazy (back rubs, tail chasing, zoomies);
#       a lot of Love and Health, a little less Groom
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)


# going there
rep("  if(s.fun<85&&c.age>0.3&&Math.random()<0.07){ const n=nearest(items.filter(i=>i.kind==='nip'),c); if(n&&dist2(n.pos,p)<25){ const [x,z]=approach(c,n,0.75*NIP_K); goTo(c,x,z,'nip',n); return; } } /* catnip: roll in bliss */\n", "")
rep("  if(lickSocial(c))return;\n", """  if(c.age>0.3&&!lessonCat(c)){ const n=nearest(items.filter(i=>i.kind==='nip'),c); /* catnip, every couple of minutes */ if(n&&W.time>(c.nipCD??(c.nipCD=W.time+rand(4,50)))&&dist2(n.pos,p)<16&&Math.random()<0.5&&W.cats.filter(o=>o.nip&&o.nip.it===n&&o.state==='nip'||o.state==='walk'&&o.afterData===n).length<2){ const [x,z]=approach(c,n,0.75*NIP_K); goTo(c,x,z,'nip',n); c.stT=24; c.run=dist2(n.pos,p)>3.5; return; } }
  if(lickSocial(c))return;
""")
a = s.index("  if(a==='nip'&&it){"); b = s.index("\n", a)
s = s[:a] + "  if(a==='nip'&&it){ nipStart(c,it); return; }" + s[b:]
rep("function selfLick(c,short){", """const NIP_LOVE=12, NIP_HEALTH=15, NIP_GROOM=6;
function nipStart(c,it){ setState(c,'nip',60); c.speed=0; c.nipCD=W.time+rand(90,150); const L=['roll','tail','zoom'].sort(()=>Math.random()-0.5); if(L[2]!=='roll')L.push('roll'); /* always ends on its back */ c.nip={it,ph:'sniff',t:rand(2.8,4),d:0,L,dir:1}; }
function nipWild(c){ return c.state==='nip'&&!!c.nip&&c.nip.ph!=='sniff'; }
function nipNext(c){ const N=c.nip, s=c.s; if(N.ph==='sniff'){ s.aff=Math.min(100,s.aff+NIP_LOVE); s.health=Math.min(100,s.health+NIP_HEALTH); c.nipT=180; s.fun=Math.min(100,s.fun+25); s.groom=Math.max(0,s.groom-NIP_GROOM); c.purr=1; spawnFx('h',c.g.position.clone().setY(.9),5,.4); Snd.chirp(); hop(c,0.4,0.45); rec('nip',c.name); }
  N.ph=N.L.shift(); if(!N.ph){ c.nip=null; c.slowBlink=1.9; spawnFx('h',c.g.position.clone().setY(.8),2,.25); setState(c,'idle',rand(4,6)); c.sit=true; return; }
  N.d=0; N.dir=Math.random()<0.5?-1:1; N.to=null; N.t=N.ph==='zoom'?rand(2.4,3.2):N.ph==='tail'?rand(2.2,2.8):rand(2.2,3); c.run=false; }
function nipTick(c,dt){ const N=c.nip, p=c.g.position; if(!N){ setState(c,'idle',1); return; } N.t-=dt; N.d+=dt; c.stT=60;
  if(N.ph==='sniff'){ c.speed=0; c.heading=angLerp(c.heading,Math.atan2(N.it.pos.x-p.x,N.it.pos.z-p.z),dt*5); if(N.t<1.2)c.purr=Math.max(c.purr,0.6); }
  else if(N.ph==='zoom'){ if(!N.to||dist2(N.to,p)<0.7){ let q=null; for(let i=0;i<12&&!q;i++){ const a=Math.atan2(p.x-N.it.pos.x,p.z-N.it.pos.z)+N.dir*rand(0.8,1.5), r=rand(1.7,2.7), x=clampX(N.it.pos.x+Math.sin(a)*r,0.5), z=clampZ(N.it.pos.z+Math.cos(a)*r,0.5); if(!inPond(x,z,0.4)&&dist2({x,z},p)>0.9)q=new V3(x,0,z); } if(!q){ N.t=0; return; } N.to=q; if(Math.random()<0.35)N.dir*=-1; }
    c.target.copy(N.to); moveToward(c,dt,3.6,0.5); }
  else if(N.ph==='tail'){ const D=N.d+N.t, u=N.d/D, half=u<0.55?u/0.55:(u-0.55)/0.45, sg=u<0.55?N.dir:-N.dir, w=Math.min(1,Math.sin(Math.PI*clamp(half,0,1))*2.2); /* one way round, then the other */ N.w=sg*w; c.heading+=N.w*7*dt; c.speed=lerp(c.speed,0.9*w,Math.min(1,dt*10)); p.x+=Math.sin(c.heading)*0.45*w*dt; p.z+=Math.cos(c.heading)*0.45*w*dt; }
  else { c.speed=0; c.heading+=Math.sin(N.d*4.5)*0.9*dt; if((N.dust=(N.dust||0)-dt)<=0){ N.dust=0.7; dustPuff(c,2); } }
  if(N.t<=0)nipNext(c); }
function selfLick(c,short){""")
rep("    case 'groom': s.groom=Math.min(100,s.groom+dt*LICK_GAIN);", "    case 'nip': nipTick(c,dt); break;\n    case 'groom': s.groom=Math.min(100,s.groom+dt*LICK_GAIN);")
rep("if(c.fitT>0)c.fitT-=dt;", "if(c.fitT>0)c.fitT-=dt; if(c.nipT>0)c.nipT-=dt;")
rep("+(c.fitT>0?6:0); /* laser exercise */", "+(c.fitT>0?6:0)+(c.nipT>0?12:0); /* laser exercise, catnip */")
# too wild to be petted, brushed or tapped
rep("function petReact(c){ ", "function petReact(c){ if(c&&nipWild(c))return false; ")
rep("function petMove(c,len,zone){ ", "function petMove(c,len,zone){ if(nipWild(c))return; ")
rep("function buttTap(c){ ", "function buttTap(c){ if(nipWild(c))return; ")
rep("function brushScrub(c,len,zone){\n", "function brushScrub(c,len,zone){ if(nipWild(c))return;\n")
# poses
rep("  else if(st==='groom'){ const lick=", """  else if(st==='nip'&&c.nip){ const N=c.nip;
    if(N.ph==='sniff'){ const e=clamp(1-N.t/1.2,0,1); /* quick little sniffs, then it takes hold */ rx=0.1; coreY=0.44; legA=[0,0,0,0]; hx=0.3+Math.sin(t*15)*0.07*(1-e)-0.1*e; hy=Math.sin(t*1.6)*0.35*(1-e)+Math.sin(t*6)*0.45*e; hz=Math.sin(t*6+1)*0.4*e; tailUp=1; swish=0.12+0.3*e; swSpd=3+6*e; eye=0.8-0.4*e; }
    else if(N.ph==='tail'){ const w=N.w||0; hy=1.15*w; hx=0.12; rz=0.12*w; earOut=0.4; tailUp=0.3; swish=0.05; eye=1; bend=w; }
    else if(N.ph==='roll'){ const g=N.d; rz=N.dir*(2.85+Math.sin(g*5)*0.6); coreY=0.35; legA=[Math.sin(g*9)*0.7-0.4,Math.sin(g*9+1.7)*0.7-0.4,0.4+Math.sin(g*8+1)*0.6,0.4+Math.sin(g*8+2.6)*0.6]; hx=0.7; hy=-0.4*N.dir; hz=N.dir*(-0.6+Math.sin(g*5)*0.45); tailUp=0; swish=0.5; swSpd=7; eye=0.4; earOut=0.4; } }
  else if(st==='groom'){ const lick=""")
rep("swSpd=2.2, eye=1, baseY=0, earOut=0, earBack=0;", "swSpd=2.2, eye=1, baseY=0, earOut=0, earBack=0, bend=0;")
rep("x+=Math.sin(side)*sp*0.6; y+=Math.sin(th)*sp; z-=Math.cos(th)*sp;", "const bd=(c.tailB||0)*f*2.4; x+=Math.sin(side)*sp*0.6+Math.sin(bd)*sp; y+=Math.sin(th)*sp; z-=Math.cos(th)*Math.cos(bd)*sp;")
rep("  const sp=0.075*(c.tailLen||1); let x=0", "  c.tailB=lerp(c.tailB||0,bend,k); const sp=0.075*(c.tailLen||1); let x=0")
rep("'eat','laser','pounce','chase'].includes(st)){", "'eat','laser','pounce','chase','nip'].includes(st)){")
rep("desc:'Rolling, purring bliss'", "desc:'Cats go wild · healthier, cuddlier cats'")
rep("setCatState:setState,icT,", "setCatState:setState,nipStart,nipWild,icT,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
