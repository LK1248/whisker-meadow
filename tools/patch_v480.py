# v480: the treehouse faces the player, its left side slightly nearer, so neither side hides the other
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("OAK_R=0.35;","OAK_R=0.65; /* the usual view is from 0.55 */")
rep("function lowCeil(p){","function underOak(it,p){ const C=Math.cos(OAK_R), N=Math.sin(OAK_R), x=p.x-it.pos.x, z=p.z-it.pos.z; return Math.abs(x*C-z*N)<3.3&&Math.abs(x*N+z*C)<2.6; }\nfunction lowCeil(p){")
rep("it.kind==='oak'?dx<3.3&&dz<2.6:","it.kind==='oak'?underOak(it,p):")
rep("if(x<B.x0+3.3||x>B.x1-3.3||","if(x<B.x0+3.5||x>B.x1-3.5||")
# phones cannot turn the camera: no fence tree right in front of the treehouse, and any tree over one of its seats turns see-through
rep("function fadeTrees(dt){","""function treeOverOak(c,R,cp){ const it=items.find(i=>i.kind==='oak'); if(!it||Math.hypot(c.x-it.pos.x,c.z-it.pos.z)>12)return false; const far=c.distanceTo(cp);
  return OAK_S.some(q=>{ const P=oakP(it,q[0],q[1]+0.4,q[2]), L=P.distanceTo(cp); if(far>L-0.5)return false; P.sub(cp).multiplyScalar(1/L); const a=(c.x-cp.x)*P.x+(c.y-cp.y)*P.y+(c.z-cp.z)*P.z; return Math.hypot(cp.x+P.x*a-c.x,cp.y+P.y*a-c.y,cp.z+P.z*a-c.z)<R+0.35; }); }
function fadeTrees(dt){""")
rep("    if(Math.abs(u.fade-want)<0.01&&!(u.fading))continue;","    if(want===1&&treeOverOak(c,u.R,cp))want=0.22;\n    if(Math.abs(u.fade-want)<0.01&&!(u.fading))continue;")
rep("for(const [x,z] of along){ if(Math.random()<0.35||","const oakF=(W.savedItems||items).find(i=>i.kind==='oak'), hides=(x,z)=>{ if(!oakF)return false; const dx=x-oakF.pos.x, dz=z-oakF.pos.z, f=dx*0.523+dz*0.853; return f>0&&f<8&&Math.abs(dx*0.853-dz*0.523)<4.6; }; /* in front of the treehouse, seen from the usual side */\n  for(const [x,z] of along){ if(Math.random()<0.35||hides(x,z)||")
if crlf: s=s.replace('\n','\r\n')
open(p,'w',encoding='utf-8',newline='').write(s); print('ok 480')
