"""v488: the treehouse's little house is 5% wider and holds two cats, side by side, while it rains"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --- a tenth place: the second cat in the house, on the door side
rep("[-0.3,2.72,0.2],[1.7,4.46,-0.35]]; /* log, two low slices, middle slice, little house, the two-seater, bridge, top */","[-0.3,2.72,0.2],[1.7,4.46,-0.35],[0.99,2.5,0.2]]; /* log, two low slices, middle slice, little house, the two-seater, bridge, top; and a second place in the house, only in the rain */")
rep("OAK_H=[1.57,-0.6,0.3,0.1,0,0.1,0.1,1.57,0.15], OAK_DRY=[1,1,1,0,1,0,0,0,0], OAK_W=[0.8,0.8,0.8,0.35,1.3,1.1,1.1,0.5,1.5];","OAK_H=[1.57,-0.6,0.3,0.1,0,0.1,0.1,1.57,0.15,0], OAK_DRY=[1,1,1,0,1,0,0,0,0,1], OAK_W=[0.8,0.8,0.8,0.35,1.3,1.1,1.1,0.5,1.5,1.3];")
rep("  if(k===8)return [...base,w(0.05,2.7,0.2),L(sp(8)),[...S[8],'t']];","  if(k===9)return [...base,w(0.3,2.7,0.2),w(0.74,2.5,0.2),[0.74,2.5,0.2,'t'],[...S[9],'x']]; /* turns inside the door, then snuggles up */\n  if(k===8)return [...base,w(0.05,2.7,0.2),L(sp(8)),[...S[8],'t']];")
rep("const OAK_DN=[null,[-2.05,1.8],[3.15,1.0],[-0.2,2.5],[0.75,2.05],[-2.35,2.05],[-1.75,2.1],[0.45,2.05],[2.98,-0.35]];","const OAK_DN=[null,[-2.05,1.8],[3.15,1.0],[-0.2,2.5],[0.75,2.05],[-2.35,2.05],[-1.75,2.1],[0.45,2.05],[2.98,-0.35],[0.75,2.05]];")
rep("if(k===4&&it.occ[7])return null;","if((k===4||k===9)&&it.occ[7]||k===4&&it.occ[9])return null;")
rep("if(k===4)return [[...OAK_S[4],'s'],","if(k===4||k===9)return [[...OAK_S[k],'s'],")
rep("const n=it.occ[7]; if(n&&!n.climb&&!(n.petT>0))oakClimb(n,it,7,true); return false; }","const j=it.occ[7]?7:k===4&&it.occ[9]?9:-1, n=it.occ[j]; if(n&&!n.climb&&!(n.petT>0))oakClimb(n,it,j,true); return false; }")
rep("if(!down&&from==null){ pts[0].x=c.g.position.x; pts[0].z=c.g.position.z; }","if(!down&&from==null||down&&(k===4||k===9)){ pts[0].x=c.g.position.x; pts[0].z=c.g.position.z; }")
rep("function oakMay(it,c,k){ if(it.occ[k])return false; if(k!==5","""/* rain: the little house takes two. A bonded pair on the two-seater moves in together if it's empty; whoever is inside has its friend come over; otherwise any two */
let OAKWET=false;
function oakIn(r){ return !!r&&(!r.climb||!r.climb.down&&r.climb.i>=r.climb.pts.length-3); } /* sitting in the house, or already through the door */
function oakFriend(it){ const r=it.occ[4], o=r&&!(r.climb&&r.climb.down)&&oakPal(r); if(!o||(o.houseN||0)>=8||it.out&&it.out.includes(o)||dist2(o.g.position,it.pos)>14||o.age<=0.2||o.away>0||o.carried||o.outside||o.unmet||o.hideAt||o.s.full<28||lessonCat(o)||nipWild(o))return null;
  return ['idle','walk','watch','groom','flop','pondwatch','sleep','shelter','perch','pet','sit','play'].includes(o.state)?o:null; } /* the other half of the pair, close enough to come */
function oakRainTick(dt){ const on=weather.raining, edge=on!==OAKWET; OAKWET=on; for(const it of items){ if(it.kind!=='oak'||!it.occ)continue; const O=it.occ;
    if(edge){ it.duo=null; it.out=null; it.houseT=0; it.cozy=false; it.splitAt=W.time+rand(1.5,4); if(on){ for(const c of W.cats)c.houseN=0; const a=O[5], b=O[6]; if(a&&b&&!a.climb&&!b.climb&&oakPal(a)===b){ if(!O[4]&&!O[9]){ it.duo=[b,a]; it.duoT=W.time+rand(0.6,1.1); it.duoEnd=W.time+12; } else it.out=[a,b]; } } }
    if(!O[4]&&O[9]&&!O[9].climb){ O[4]=O[9]; O[9]=null; it.cozy=false; } /* alone again: it has the whole house */
    if(!on){ const c=O[9]; if(c&&!c.climb&&W.time>it.splitAt&&!(c.petT>0)&&!(W.time-Math.max(c.petU??-99,c.brushU??-99,c.buttLike?c.buttAnimT??-99:-99)<4))climbStart(c,it,9,true); continue; }
    if(it.duo){ const [b,a]=it.duo, ok=(c,k)=>c.state==='perch'&&O[k]===c; if(W.time>it.duoEnd||!(ok(b,6)||ok(b,4))||!(ok(a,5)||ok(a,9)))it.duo=null; else if(ok(a,9)&&!a.climb&&!b.climb)it.duo=null;
      else if(W.time>it.duoT&&!O[7]){ if(ok(b,6)&&!b.climb&&!oakBusy(it,b)&&oakClimb(b,it,4,false,6)){ O[6]=null; O[4]=b; b.perchY=it.spots[4][1]; b.palOn=false; } else if(ok(b,4)&&oakIn(b)&&ok(a,5)&&!a.climb&&oakClimb(a,it,9,false,5)){ O[5]=null; O[9]=a; a.perchY=it.spots[9][1]; a.palOn=false; } } }
    if(O[4]&&!O[4].climb&&!O[9]&&!it.duo&&(it.houseT-=dt)<=0){ it.houseT=2.5; const o=oakFriend(it), k=o?O.indexOf(o):-1; /* come on in! */
      if(o&&!(o.state==='walk'&&o.after==='perch'&&o.perchGo&&o.perchGo.it===it&&o.perchGo.k===9)){ if(k>=0){ if(k<3&&!o.climb&&!(o.petT>0))climbStart(o,it,k,true); } else if(!(o.petT>0)&&!(o.state==='perch')){ o.oakWant={it,k:9,till:W.time+30}; const [x,z]=oakStand(o,it); if(o.perchGo){ const G=o.perchGo; o.houseN=(o.houseN||0)+1; if(o.state==='shelter'||o.state==='sleep'||o.state==='play'){ setState(o,'idle',1); o.shS=null; o.shelterAt=null; } o.perchGo=G; o.offer=false; goTo(o,x,z,'perch',it); o.run=true; } } } }
    if(!it.cozy&&O[4]&&O[9]&&!O[4].climb&&!O[9].climb){ it.cozy=true; if(oakPal(O[4])===O[9]){ showIcon(O[4],'h',1.8); showIcon(O[9],'h',1.8); } } } }
function oakShuffle(c,it,k,dt){ /* one cat lies in the middle; for two, the first moves over and they end up side by side */ const n=it.occ[13-k], C=Math.cos(OAK_R), N=Math.sin(OAK_R), p=c.g.position, x=(p.x-it.pos.x)*C-(p.z-it.pos.z)*N, w=k===9?0.99:n&&!(n.climb&&n.climb.down)?(n.climb?1.7:1.61):1.3, d=clamp(w-x,-0.7*dt,0.7*dt); if(Math.abs(d)>1e-4){ p.x+=d*C; p.z-=d*N; } }
function oakMay(it,c,k){ if(it.occ[k])return false; if(k===4||k===9){ if(it.duo&&!it.duo.includes(c))return false; if(k===4)return !it.occ[9]; if(!weather.raining||!oakIn(it.occ[4])||it.out&&it.out.includes(c))return false; const f=oakFriend(it); return !f||f===c; } if(k!==5""")
rep("for(let k=0;k<9;k++){ if(weather.raining&&!OAK_DRY[k]||!oakMay","for(let k=0;k<10;k++){ if(weather.raining&&!OAK_DRY[k]||!oakMay")
rep("function oakLive(c,it,k,dt){ /* what a cat does while it sits up here */\n","function oakLive(c,it,k,dt){ /* what a cat does while it sits up here */\n  if(k===4||k===9)oakShuffle(c,it,k,dt);\n")
# --- wet cats up there: the pair waits its turn, others take a free place in the house or jump down
rep("if(c.wetUp<=0&&!c.climb){ const it=c.useItem, k=it&&it.occ?it.occ.indexOf(c):-1; if(k>=3&&it.kind==='oak'&&!it.occ[4]&&(k===7||!it.occ[7])&&(k!==5||!it.occ[6])&&!oakBusy(it,c)&&oakClimb(c,it,4,false,k)){ it.occ[k]=null; it.occ[4]=c; c.perchY=it.spots[4][1]; }",
"if(c.wetUp<=0&&!c.climb&&!(c.useItem&&c.useItem.duo&&c.useItem.duo.includes(c))){ const it=c.useItem, k=it&&it.occ?it.occ.indexOf(c):-1, h=it&&it.kind==='oak'?[4,9].find(j=>oakMay(it,c,j)):null; if(k>=3&&h&&(k===7||!it.occ[7])&&(k!==5||!it.occ[6])&&!oakBusy(it,c)&&oakClimb(c,it,h,false,k)){ it.occ[k]=null; it.occ[h]=c; c.perchY=it.spots[h][1]; }")
rep("  weather.k=lerp(weather.k,weather.raining?1:0,","  oakRainTick(dt);\n  weather.k=lerp(weather.k,weather.raining?1:0,")
# --- the house, 5% wider
rep("H.position.set(1.3,2.46*K,0.2); g.add(H);","H.position.set(1.3,2.46*K,0.2); H.scale.x=1.05; g.add(H);")
rep("q.absarc(0,h*0.5,r,Math.PI,0,true);","q.absellipse(0,h*0.5,r,Math.min(r,0.42),Math.PI,0,true,0);")
rep("mesh(wall(w,0.42),Wd","mesh(wall(w,0.6),Wd") # room for two heads side by side
rep("window.__wm={","window.__wm={oakRainTick,oakFriend,oakMay,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
