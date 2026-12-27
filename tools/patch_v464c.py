# v464c: fed cats make room at a busy bowl; a cat that walks on the spot steps aside and tries again
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("    case 'walk': if(c.after==='eat'","    case 'walk': if(walkStuck(c,dt))break; if(c.after==='eat'")
rep("function hungerWake(c,dt){","""function walkStuck(c,dt){ const p=c.g.position; if((c.wkT=(c.wkT||0)+dt)<1.6)return false; const q=c.wkP, near=q&&Math.hypot(q[0]-p.x,q[1]-p.z)<0.22&&q[2]===c.after; c.wkT=0; c.wkP=[p.x,p.z,c.after]; if(!near||c.hopT>0||c.held||c.petT>0||!['eat','explore','bed','litter',null,undefined].includes(c.after)||lessonCat(c))return false;
  const a=c.after, it=c.afterData; for(let k=0;k<14;k++){ const h=c.heading+(k%2?1:-1)*(0.9+k*0.16), r=rand(0.9,1.7), x=p.x+Math.sin(h)*r, z=p.z+Math.cos(h)*r; if(!clearAt(c,x,z,h)||deepAt(c,p.x+Math.sin(h)*r*0.5,p.z+Math.cos(h)*r*0.5)>0.08)continue; goTo(c,x,z,null); c.wkP=null; if(a==='eat')c.run=true; return true; } /* a step to the side, then it decides again */
  setState(c,'idle',rand(0.6,1.4)); c.wkP=null; return true; }
/* done eating: makes room if others are waiting for this bowl */
function leaveBowl(c,b){ if(!b||c.s.full<58)return; const L=W.cats.filter(o=>o!==c&&o.s.full<58&&!(o.away>0)&&!o.outside&&!o.carried&&dist2(o.g.position,b.pos)<5&&(o.after==='eat'||o.state==='idle')); if(!L.length)return; const p=c.g.position, a0=Math.atan2(p.x-b.pos.x,p.z-b.pos.z); let best=null, bv=1e9;
  for(let k=0;k<16;k++){ const a=a0+rand(-1.3,1.3), r=rand(2.6,4.4), x=b.pos.x+Math.sin(a)*r, z=b.pos.z+Math.cos(a)*r; if(!openGrass(x,z,0.4)||!clearAt(c,x,z,a))continue; const v=crowdAt(x,z,c)+Math.abs(a-a0)*0.4; if(v<bv){ bv=v; best=[x,z]; } } if(best)goTo(c,best[0],best[1],null); }
function hungerWake(c,dt){""")
open(p,'w',encoding='utf-8',newline='').write(s)
