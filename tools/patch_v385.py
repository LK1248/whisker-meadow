"""v385: a cat that knocks a jingle ball while wandering sets it rolling with a jingle, and up to two nearby cats run to where
it will stop and pounce. No chain reaction: knocks by cats already playing or heading to a ball don't call anyone; each ball
calls at most once per 20 s and the meadow at most once per 10 s; only cats that aren't busy and still want fun answer."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

# callers run to where a rolling ball will come to rest (speed decays at 1.4/s)
rep("""function ballCall(it){ const ok=['idle','walk','sit','watch','groom','flop','pondwatch'], near=W.cats.filter(c=>c.age>0.2&&!c.carried&&c.away<=0&&!c.outside&&!c.leaving&&ok.includes(c.state)&&c.s.fun<98&&dist2(c.g.position,it.pos)<7).sort((a,b)=>dist2(a.g.position,it.pos)-dist2(b.g.position,it.pos)).slice(0,3);
  near.forEach((c,i)=>{ c.offer=false; goTo(c,it.pos.x,it.pos.z,'play',it); c.run=true; showIcon(c,'paw',1); }); }""",
"""function ballCall(it,by,n=3){ const ok=['idle','walk','sit','watch','groom','flop','pondwatch'], rest=it.vel?it.pos.clone().addScaledVector(it.vel,1/1.4):it.pos.clone(); rest.x=clampX(rest.x,0.3); rest.z=clampZ(rest.z,0.3);
  const near=W.cats.filter(c=>c!==by&&c.age>0.2&&!c.carried&&c.away<=0&&!c.outside&&!c.leaving&&ok.includes(c.state)&&!(c.state==='walk'&&c.after)&&c.s.fun<(by?90:98)&&dist2(c.g.position,it.pos)<7).sort((a,b)=>dist2(a.g.position,rest)-dist2(b.g.position,rest)).slice(0,n);
  near.forEach((c,i)=>{ c.offer=false; goTo(c,rest.x,rest.z,'play',it); c.run=true; showIcon(c,'paw',1); }); return near.length; }
let ballCallT=-99; /* the last time a cat's knock called others: one call per 10 s in the whole meadow */
function ballBump(it,c){ if(it.vel.length()<1.4||c.ball===it||c.after==='play'||['stalk','pounce','chase','laser','romp','zoom'].includes(c.state)||W.time<(it.callT??-99)+20||W.time<ballCallT+10)return;
  if(ballCall(it,c,2)){ it.callT=ballCallT=W.time; } }""")
# a knock while wandering can set the others off
rep("""it.vel.x+=nx*(1.2+c.speed*1.3); it.vel.z+=nz*(1.2+c.speed*1.3); if(it.jT<=0){ Snd.jingle(); it.jT=0.4; } } } continue; }""",
"""it.vel.x+=nx*(1.2+c.speed*1.3); it.vel.z+=nz*(1.2+c.speed*1.3); if(it.jT<=0){ Snd.jingle(); it.jT=0.4; } ballBump(it,c); } } continue; }""")
open(p,'w',encoding='utf-8').write(s)
print('ok')
s=open(p,encoding='utf-8').read()
# a ball pushed by a running cat used to gain speed every frame of contact: cap it
rep("""it.jT-=dt; const p=it.pos; p.addScaledVector(it.vel,dt);""","""it.jT-=dt; { const v=it.vel.length(); if(v>4.5)it.vel.multiplyScalar(4.5/v); } const p=it.pos; p.addScaledVector(it.vel,dt);""")
open(p,'w',encoding='utf-8').write(s)
print('ok2')
