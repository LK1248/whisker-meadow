import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("const off=(58-22*k)*(1-m);","const off=(58-13*k)*(1-m);")
# v509: becoming a pair is a real moment: the hearts lean in, hesitate and join; the cats cuddle on; the big heart swells and bursts into little ones
rep("const BM={a:null,b:null,t:0,k:0,al:0,m:0,merge:false,pop:0,","const BM={a:null,b:null,t:0,k:0,al:0,m:0,merge:false,q:0,")
rep("const g=BM.cv.getContext('2d'); g.clearRect(0,0,256,128); const off","const g=BM.cv.getContext('2d'); g.setTransform(2,0,0,2,0,0); g.clearRect(0,0,256,128); const off")
rep("BM.cv.width=256; BM.cv.height=128;","BM.cv.width=512; BM.cv.height=256;")
rep("BM.merge=true; BM.t=3.6; rec('bonded',F[0].name+'+'+F[1].name); }","BM.merge=true; BM.q=0; BM.ph=0; BM.beat=0; BM.nx=0; BM.t=99; BM.al=Math.max(BM.al,0.7); rec('bonded',F[0].name+'+'+F[1].name); bmCuddle(F[0],F[1]); }")
a=s.index("  if(BM.merge&&BM.m<1&&BM.k>0.96){"); b=s.index("  const e01=BM.m*BM.m*(3-2*BM.m);",a)
s=s[:a]+"""  let big=1, lift=0; if(BM.merge){ const q=BM.q+=dt, sm=x=>{ x=clamp(x,0,1); return x*x*(3-2*x); }, u=q/BQ.join, with2=bmHug(a,b);
    BM.m=u<0.4?0.34*sm(u/0.4):u<0.66?0.34-0.3*sm((u-0.4)/0.26):u<1?0.04+0.96*sm((u-0.66)/0.34):1; /* they lean in, hesitate, and join */
    if(BM.ph<1&&u>=1){ BM.ph=1; BM.beat=0; Snd.chime(); if(BM.at)spawnFx('h',new V3(BM.at.x,BM.at.y,BM.at.z),4,0.45,0.2); if(with2){ a.boopKind=b.boopKind='lick'; a.licker=true; b.licker=false; } } /* one washes the other */
    if(BM.ph<2&&q>=BQ.swell-0.4){ BM.ph=2; if(with2){ a.boopKind=b.boopKind='bond'; a.licker=false; } } /* and cheek to cheek again */
    if(with2)a.purr=b.purr=1;
    BM.nx-=dt; if(BM.nx<=0&&q<BQ.swell){ BM.nx=u<1?1.05-0.35*u:0.95; BM.beat=0.0001; Snd.beat&&Snd.beat(u<1?0.05+0.04*u:0.07); if(u>=1&&with2){ const o=Math.random()<0.5?a:b, h=headOf(o); spawnFx('h',new V3(h.x,h.y+0.25,h.z),1,0.12,0.16); } }
    let th=0; if(BM.beat>0){ BM.beat+=dt; const w=BM.beat; th=(w<0.22?Math.sin(w/0.22*Math.PI):0)+(w>0.26&&w<0.52?0.65*Math.sin((w-0.26)/0.26*Math.PI):0); } /* a heartbeat: two soft thumps */
    const j=q-BQ.join, sw=sm((q-BQ.swell)/(BQ.burst-BQ.swell)); big=(1+0.35*sm(u))+(j>0?0.75*(1-Math.exp(-j*5)*Math.cos(j*9)):0)+0.75*sw+th*(u<1?0.1:0.16)+(sw>0?0.05*sw*Math.sin(q*34):0); lift=(big-1)*0.2;
    if(q>=BQ.burst){ bmBurst(big); BM.a=BM.b=null; BM.merge=false; BM.t=0; BM.al=0; BM.sp.visible=false; return; } }
"""+s[b:]
rep("const e01=BM.m*BM.m*(3-2*BM.m); bmDraw(BM.k,e01);","bmDraw(BM.k,BM.m);")
rep("  BM.pop=Math.max(0,BM.pop-dt/1.1); const c=camera.position,","  const c=camera.position,")
rep("*(0.7+0.3*BM.al)*(1+0.3*Math.sin(BM.pop*Math.PI));","*(0.7+0.3*BM.al)*big; BM.s=s;")
rep("BM.sp.position.set(BM.at.x,BM.at.y,BM.at.z); }\nfunction updateBoops","""BM.sp.position.set(BM.at.x,BM.at.y+lift,BM.at.z); }
const BQ={join:3.5,swell:6.4,burst:7.6,end:9.8}; /* seconds into the moment */
function bmHug(a,b){ return a.state==='boop'&&b.state==='boop'&&a.boopP===b&&b.boopP===a; }
function bmCuddle(a,b){ for(let i=W.boops.length-1;i>=0;i--){ const B=W.boops[i]; if(B.a===a||B.b===a||B.a===b||B.b===b){ scene.remove(B.sp); W.boops.splice(i,1); } }
  if(dist2(a.g.position,b.g.position)>2.6||[a,b].some(c=>c.carried||c.leaveT>0||c.useItem||c.nip||!['idle','walk','watch','pet','boop','groom'].includes(c.state)||c.boopP&&c.state==='boop'&&c.boopP!==a&&c.boopP!==b))return;
  for(const c of [a,b]){ c.path=null; c.offer=false; setState(c,'boop',BQ.end); c.boopP=c===a?b:a; c.boopCD=rand(40,70); c.boopKind='bond'; c.licker=false; c.lickPart=null; c.lickBody=false; } }
function bmBurst(big){ const o=BM.sp.position, rx=Math.cos(cam.theta), rz=-Math.sin(cam.theta), n=11, w=BM.s*0.3; for(let i=0;i<n;i++){ const A=i/n*Math.PI*2+rand(-0.2,0.2), v=rand(0.9,1.7)*(BM.s||1), C=Math.cos(A), N=Math.sin(A), sp=new THREE.Sprite(new THREE.SpriteMaterial({map:iconTexture('h'),transparent:true,depthWrite:false,depthTest:false})), z=(BM.s||1)*rand(0.17,0.36);
    sp.renderOrder=20; sp.position.set(o.x+rx*C*w,o.y+N*w,o.z+rz*C*w); sp.scale.set(z,z,z); scene.add(sp); const life=rand(1.6,2.5); parts.push({sp,life,max:life,vx:rx*C*v,vz:rz*C*v,vy:N*v+0.35,dr:1.5}); } Snd.bloom&&Snd.bloom(); }
function updateBoops""")
rep("p.sp.position.x+=p.vx*dt;","p.sp.position.x+=p.vx*dt; if(p.vz)p.sp.position.z+=p.vz*dt; if(p.dr){ const e=Math.exp(-p.dr*dt); p.vx*=e; p.vz*=e; p.vy=0.3+(p.vy-0.3)*e; }")
rep("  ding(){ if(!this.ac)return;","""  beat(v){ if(!this.ac)return; const t=this.ac.currentTime; this.note(174,t,v,0.2,'sine'); this.note(147,t+0.26,v*0.7,0.24,'sine'); },
  bloom(){ if(!this.ac)return; const t=this.ac.currentTime; [659,784,988,1175,1568].forEach((f,i)=>this.note(f,t+i*0.075,0.11,0.7,'sine')); },
  ding(){ if(!this.ac)return;""")
rep("eye=0.5; } else { eye=c.boopKind==='lick'?0.15","eye=0.5; } else if(c.boopKind==='bond'){ /* cheek to cheek, eyes closing */ eye=0.06; hx=0.04+0.1*Math.sin(t*2.6); hz=0.26*Math.sin(t*1.3); hy=0.2*Math.sin(t*1.3+0.5); } else { eye=c.boopKind==='lick'?0.15")
rep("window.__wm={BM,","window.__wm={BM,BQ,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
