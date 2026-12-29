"""v501: the ball track and tunnel become balls that really roll: a bouncy one that hops far, and a wobbly one that zigzags; cats race after them and leap, up to three at once"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# every ball rolls now: none of them is furniture
rep("(W.savedItems||items).filter(i=>i.kind!=='ball'||(i.tier||W.tier.ball||1)>1)","(W.savedItems||items).filter(i=>i.kind!=='ball')")
rep("(o.kind==='ball'&&(o.tier||1)===1)","o.kind==='ball'")
rep(",ball:T>=2?0.5:0})[it.kind]",",ball:0})[it.kind]")
rep("(i.kind==='ball'&&i.tier===1)","i.kind==='ball'")
rep("(it.kind==='ball'&&it.tier===1)","(it.kind==='ball')",4)
rep("||it.kind==='ball'&&it.tier===1||","||it.kind==='ball'||")
rep("c.afterData.tier>1?0.95:0.55","c.afterData.tier>1?0.75:0.55")
rep("    if(it.kind==='ball'&&it.tier>1&&it.orb){ it.spin=Math.max(0,it.spin-dt*2); it.orb.rotation.y+=dt*(0.6+it.spin); } else if(","    if(")
# looks
i=s.index("    if(T===1){ const c=pick([0xff6f91,0xffb347,0x7cc6ff,0xb48cff]); it.ball="); j=s.index("  else if(kind==='tree'){",i)
s=s[:i]+"""    const c=pick([0xff6f91,0xffb347,0x7cc6ff,0xb48cff]), R=ballR(it); it.vel=it.vel||new V3(); it.jT=0; it.hy=it.vy=0; it.en=0;
    if(T===1){ it.ball=mesh(G.sph,c,{p:[0,R,0],s:[R,R,R]}); it.ball.add(mesh(G.sph,0xffffff,{s:[1.02,0.3,1.02],cast:false})); }
    else if(T===2){ /* a beach ball: bright wedges and white caps */ it.ball=mesh(G.sph,0xffffff,{p:[0,R,0],s:[R,R,R]}); [0xff6f91,0x7cc6ff,0xffd84d].forEach((q,k)=>{ const w=new THREE.Mesh(new THREE.SphereGeometry(1.015,10,14,k*2.094,1.047),M(q)); it.ball.add(w); }); for(const y of [1,-1])it.ball.add(mesh(G.sph,0xffffff,{p:[0,y*0.93,0],s:[0.3,0.12,0.3],cast:false})); }
    else { /* lopsided, with a heavy cap: no wonder it wobbles */ it.ball=mesh(G.sph,0x5cc8b4,{p:[0,R,0],s:[R,R*0.86,R]}); it.ball.add(mesh(G.sph,0xffd84d,{p:[0.42,0.3,0],s:[0.78,0.86,0.78],cast:false})); for(const [x,y,z] of [[-0.75,0.3,0.55],[-0.6,-0.5,-0.6],[-0.2,-0.3,0.93],[-0.9,-0.1,-0.35]])it.ball.add(mesh(G.sph,0xff6f91,{p:[x,y,z],s:[0.2,0.2,0.2],cast:false})); }
    g.add(it.ball); }
"""+s[j:]
rep("function itemR(it){","const ballR=it=>[0.14,0.21,0.21][(it.tier||1)-1];\nfunction itemR(it){")
# a tap sends it off
rep("if(it.tier>1)it.spin=7; else it.vel.set(rand(-3,3),0,rand(-3,3)); Snd.jingle(); ballCall(it); }","if(it.tier>1)ballKick(it,rand(0,6.283)); else it.vel.set(rand(-3,3),0,rand(-3,3)); Snd.jingle(); ballCall(it); }")
# the chase
rep("function bat(c,ball){","""/* the bigger balls: a knock sends them hopping (bouncy) or zigzagging (wobbly) */
function ballKick(b,a){ const w=b.tier>=3, v=w?rand(2.6,3.6):rand(3.4,4.8); b.vel.set(Math.sin(a)*v,0,Math.cos(a)*v); b.vy=w?rand(0.9,1.6):rand(3,4); b.en=w?rand(3,5):0; b.wobT=rand(0.35,0.7); }
const ballGang=b=>W.cats.filter(c=>c.ballGo===b||c.state==='walk'&&c.after==='play'&&c.afterData===b).length;
function ballHit(c,b){ const p=c.g.position; ballKick(b,Math.atan2(b.pos.x-p.x,b.pos.z-p.z)+rand(-0.8,0.8)); c.bat=0.35; c.s.fun=Math.min(100,c.s.fun+7); Snd.jingle(); b.jT=0.4;
  if(W.time>(b.callT??-99)+7){ const n=3-ballGang(b); if(n>0&&ballCall(b,c,n))b.callT=W.time; } } /* friends join in, three at most */
function ballGoStart(c,b){ setState(c,'chase',14); c.ballGo=b; c.bcT=rand(7,12); c.bcHit=false; c.pounceT=Math.max(c.pounceT||0,rand(0.1,0.5)); }
function ballChase(c,dt){ const b=c.ballGo, p=c.g.position; c.bcT-=dt; const d=dist2(p,b.pos);
  if(c.bcHit&&c.hopT<=0){ c.bcHit=false; if(d<0.95&&(b.hy||0)<0.8)ballHit(c,b); }
  if(!items.includes(b)||b.moving||!(b.tier>1)||weather.raining||c.s.full<28||d>9||c.bcT<=0&&c.hopT<=0){ setState(c,'idle',rand(1,2.2)); c.ballCD=W.time+rand(18,35); return; }
  if(c.hopT>0)return; const L=0.45, x=b.pos.x+b.vel.x*L*0.8, z=b.pos.z+b.vel.z*L*0.8, q=Math.hypot(x-p.x,z-p.z);
  if(q<1.75&&c.pounceT<=0){ c.heading=Math.atan2(x-p.x,z-p.z); hop(c,(0.32+q*0.16+Math.min(0.5,(b.hy||0)*0.5))*c.g.scale.x,L); c.lunge=L; c.lungeSp=Math.max(0,q-0.35)/L; c.reach=0.3; c.pounceT=rand(0.75,1.3); c.bcHit=true; W.stat.ballLeaps=(W.stat.ballLeaps||0)+1; return; } /* up and onto it */
  if(d<0.8&&b.vel.length()<0.5){ c.crouch=0.3; c.speed=lerp(c.speed,0,Math.min(1,dt*8)); c.heading=angLerp(c.heading,Math.atan2(b.pos.x-p.x,b.pos.z-p.z),dt*7); return; } /* it stopped: wiggle, then pounce */
  c.target.set(clampX(x,0.4),0,clampZ(z,0.4)); moveToward(c,dt,c.age>=1?3.3:3.5,0.35); }
function bat(c,ball){""")
rep("c.bat=0.45; if(d>1.5){ setState(c,'idle',1); return; } if(ball.tier>1){ ball.spin=7; c.s.fun=Math.min(100,c.s.fun+16); Snd.jingle(); c.nextPlay=null; setState(c,'idle',0.8); return; }","if(ball.tier>1){ c.nextPlay=null; if(d<1.3)ballHit(c,ball); ballGoStart(c,ball); return; } c.bat=0.45; if(d>1.5){ setState(c,'idle',1); return; }")
rep("  if(a==='play'){ c.ball=it;","  if(a==='play'&&it.tier>1&&ballGang(it)>=3){ setState(c,'idle',rand(1,2)); return; }\n  if(a==='play'&&it.tier>1&&it.vel.length()>0.6){ ballGoStart(c,it); return; } /* it's already on the move: straight after it */\n  if(a==='play'){ c.ball=it;")
rep("    case 'chase': { if(!wand.active","    case 'chase': { if(c.ballGo){ ballChase(c,dt); break; } if(!wand.active")
rep("function setState(c,st,dur=0){","function setState(c,st,dur=0){ c.ballGo=null;")
rep("if(r<0.24&&s.fun<95){ const b=nearest(","if(r<0.24&&s.fun<95&&!(c.ballCD>W.time)){ const b=nearest(")
rep("nearest(items.filter(i=>i.kind==='ball'),c)","nearest(items.filter(i=>i.kind==='ball'&&(i.tier<2||ballGang(i)<3)),c)")
rep("&&c.s.fun<(by?90:98)&&","&&c.s.fun<(by?90:98)&&!(by&&c.ballCD>W.time)&&")
# rolling, hopping, wobbling
rep("m=r+0.14; if(d>=m)return; const nx=dx/d, nz=dz/d, k=","m=r+ballR(b); if(d>=m)return; const nx=dx/d, nz=dz/d, k=")
rep("m=cc[2]+0.14; if(d<m){ const nx=dx/d,nz=dz/d; it.pos.x+=nx*(m-d); it.pos.z+=nz*(m-d); it.vel.x+=nx*(1.2+c.speed*1.3); it.vel.z+=nz*(1.2+c.speed*1.3);","m=cc[2]+ballR(it); if(d<m&&!((it.hy||0)>0.55)){ const nx=dx/d,nz=dz/d,kv=c.ballGo?0.5+c.speed*0.5:1.2+c.speed*1.3; it.pos.x+=nx*(m-d); it.pos.z+=nz*(m-d); it.vel.x+=nx*kv; it.vel.z+=nz*kv;")
rep("if(it.kind!=='ball'||it.tier>1)continue; it.jT-=dt; { const v=it.vel.length(); if(v>4.5)it.vel.multiplyScalar(4.5/v); }","if(it.kind!=='ball')continue; it.jT-=dt; const BT=it.tier||1, BR=ballR(it); { const v=it.vel.length(), m=BT===2?5.4:4.5; if(v>m)it.vel.multiplyScalar(m/v); }\n    if(BT>1){ const v=it.vel.length(); it.vy=(it.vy||0)-8.5*dt; it.hy=(it.hy||0)+it.vy*dt; if(it.hy<=0){ it.hy=0; if(it.vy<-0.9){ it.vy*=BT===2?-0.74:-0.5; if(it.jT<=0&&v>1){ Snd.jingle(); it.jT=0.6; } } else it.vy=BT===2&&v>1.6&&Math.random()<dt*2?rand(1.4,2):0; }\n      if(BT>=3&&v>0.3){ if((it.en=(it.en||0)-dt)>0&&v<1.4)it.vel.multiplyScalar(1.4/v); if((it.wobT=(it.wobT||0)-dt)<=0){ it.wobT=rand(0.4,0.95); const a=(Math.random()<0.5?-1:1)*rand(0.5,1.4), C=Math.cos(a), N=Math.sin(a), vx=it.vel.x; it.vel.x=vx*C-it.vel.z*N; it.vel.z=vx*N+it.vel.z*C; if(it.hy<=0)it.vy=rand(0.5,1.1); } } } /* the heavy side throws it off course */\n    ")
rep("it.vel.multiplyScalar(Math.max(0,1-dt*1.4));\n","it.vel.multiplyScalar(Math.max(0,1-dt*(BT===2?0.75:BT>=3?0.95:1.4)));\n")
rep("{ const nx=clampX(p.x,0.2), nz=clampZ(p.z,0.2); if(nx!==p.x)","{ const nx=clampX(p.x,0.06+BR), nz=clampZ(p.z,0.06+BR); if(nx!==p.x)")
rep("if(d<r+0.15){ p.x=px+dx/d*(r+0.15); p.z=pz+dz/d*(r+0.15); it.vel.x*=-0.6; it.vel.z*=-0.6; }","const e=r+0.01+BR; if(d<e){ p.x=px+dx/d*e; p.z=pz+dz/d*e; it.vel.x*=-0.6; it.vel.z*=-0.6; }")
rep("    it.ball.rotation.x+=it.vel.z*dt/0.14; it.ball.rotation.z-=it.vel.x*dt/0.14; }","    if(BT===1){ it.ball.rotation.x+=it.vel.z*dt/0.14; it.ball.rotation.z-=it.vel.x*dt/0.14; } else { const v=it.vel.length(); if(v>0.02)it.ball.rotateOnWorldAxis(ballAx.set(it.vel.z/v,0,-it.vel.x/v),v*dt/BR); it.ball.position.y=BR+it.hy; } }")
rep("function ballWalls(b,dt){","const ballAx=new V3();\nfunction ballWalls(b,dt){")
# shop
rep("ball:['Jingle ball','Ball track','Tunnel maze']","ball:['Jingle ball','Bouncy ball','Wobbly ball']")
rep("ball:['','Cats bat it on their own','Tunnel to hide & pounce']","ball:['','Hops far: cats leap after it','Zigzags: friends join the chase']")
import re
def key(old,new,tr):
    global s
    s,n=re.subn('"'+re.escape(old)+r'": \[[^\]]*\]','"'+new+'": ['+', '.join('"'+t+'"' for t in tr)+']',s); assert n==1,(old,n)
key("Ball track","Bouncy ball",["כדור קופצני","Balle rebondissante","Прыгучий мяч","Palla rimbalzina","통통 공","ぴょんぴょんボール"])
key("Tunnel maze","Wobbly ball",["כדור מתנדנד","Balle zigzag","Мяч-непоседа","Palla traballante","뒤뚱 공","ふらふらボール"])
key("Cats bat it on their own","Hops far: cats leap after it",["קופץ רחוק: החתולים מזנקים אחריו","Rebondit loin : les chats sautent après","Скачет далеко: кошки прыгают следом","Rimbalza lontano: i gatti lo inseguono","멀리 튀어요: 고양이가 뛰어 쫓아요","遠くまではねて、猫がとびつく"])
key("Tunnel to hide & pounce","Zigzags: friends join the chase",["מזגזג: גם חברים מצטרפים למרדף","Zigzague : les amis le poursuivent aussi","Петляет: друзья бегут следом","Va a zigzag: gli amici si uniscono","지그재그로: 친구들도 함께 쫓아요","ジグザグに転がり、友だちも追いかける"])
i=s.index("  ball:['<ellipse cx=\"12\" cy=\"14\" rx=\"8.6\""); j=s.index("  bowl:['<rect",i)
s=s[:i]+"""  ball:['<circle cx="12" cy="10" r="7.6" fill="#fff" stroke="#e3d6c8" stroke-width=".6"/><path d="M12 2.4a7.6 7.6 0 0 0-6.6 3.8L12 10z" fill="#ff6f91"/><path d="M19.6 10a7.6 7.6 0 0 0-3.8-6.600L12 10z" fill="#7cc6ff"/><path d="M8.200 16.600a7.600 7.600 0 0 0 7.600 0L12 10z" fill="#ffd84d"/><circle cx="12" cy="10" r="1.500" fill="#fff"/><path d="M5 21q3.500-3 7 0t7 0" stroke="#b9d98a" stroke-width="1.800" fill="none" stroke-linecap="round"/>',
    '<path d="M2.500 20l4-3 4 3 4-3 4 3 3-2.300" stroke="#b9d98a" stroke-width="1.800" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="12" cy="9.500" rx="8" ry="7" fill="#5cc8b4" transform="rotate(-18 12 9.500)"/><circle cx="15.400" cy="7" r="4.700" fill="#ffd84d"/><circle cx="7" cy="8" r="1.500" fill="#ff6f91"/><circle cx="8.500" cy="13" r="1.500" fill="#ff6f91"/><circle cx="13" cy="14.300" r="1.200" fill="#ff6f91"/>'],
"""+s[j:]
rep("window.__wm={","window.__wm={ballKick,ballR,ballGang,ballCall,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
