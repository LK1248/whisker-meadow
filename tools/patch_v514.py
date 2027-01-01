import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v514: the top litter box is a real hooded box: open at the front, room for a cat inside; cats hop in and face the right way; helpers start all over the meadow after loading
rep("const sx=T>=2?1.25:1; g.add(mesh(G.box,0x7ec8c8,{p:[0,0.12,0],s:[0.95*sx,0.24,0.7*sx]}));","const sx=T>=2?1.25:1, LX=T>=3?1.36:0.95*sx, LZ=T>=3?1.24:0.7*sx; g.add(mesh(G.box,0x7ec8c8,{p:[0,0.12,0],s:[LX,0.24,LZ]})); g.rotation.y=T>=3?LIT_YAW:0;")
rep("sand.scale.set(0.82*sx,0.02,0.58*sx); g.add(sand);","sand.scale.set(LX-0.14,0.02,LZ-0.14); g.add(sand);")
rep("if(T>=3){ g.add(mesh(G.sph,0x9fd8d8,{p:[0,0.24,0],s:[0.52*sx,0.36,0.38*sx]})); g.add(mesh(G.sph,0x3d6b6b,{p:[0,0.3,0.37*sx],s:[0.17,0.17,0.03],cast:false})); }","if(T>=3)litHood(g);")
rep("it.icon.position.y=0.9; it.icon.scale.set(.45,.45,.45); g.add(it.icon); updateLitter(it); }","it.icon.position.y=T>=3?1.85:0.9; it.icon.scale.set(.45,.45,.45); g.add(it.icon); updateLitter(it); }")
rep("function updateLitter(l){","""const LIT_YAW=0.4; /* the hooded box opens towards the usual view */
const HOOD=[[0.64,0],[0.645,0.35],[0.63,0.65],[0.57,0.92],[0.45,1.13],[0.28,1.26],[0.12,1.31],[0,1.32]];
function litHood(g){ /* a shell over the back half: the cat sits in front of its wall, under its edge */ if(!G.hood){ const P=k=>HOOD.map(([r,y])=>new THREE.Vector2(r*k,y*(k<1?0.975:1))); G.hood=new THREE.LatheGeometry(P(1),22,Math.PI/2,Math.PI); G.hoodIn=new THREE.LatheGeometry(P(0.95),22,Math.PI/2,Math.PI); const q=HOOD.slice(0,-1); G.hoodRim=new THREE.TubeGeometry(new THREE.CatmullRomCurve3([...q.map(([r,y])=>new V3(-r*0.975,y,0)),new V3(0,1.31,0),...q.slice().reverse().map(([r,y])=>new V3(r*0.975,y,0))]),40,0.045,8); }
  const f=new THREE.Group(); f.position.set(0,0.22,0.06); g.add(f); const shell=(geo,col)=>{ const m=new THREE.Mesh(geo,new THREE.MeshToonMaterial({color:col,gradientMap:gradTex,side:THREE.DoubleSide})); m.castShadow=m.receiveShadow=true; f.add(m); }; shell(G.hood,0x9fd8d8); shell(G.hoodIn,0x93d3d3); f.add(mesh(G.hoodRim,0xfff1dc,{})); }
function litFace(c,it){ if((it.tier||1)>=3)return LIT_YAW; return Math.PI/2; } /* out of the hood, or along the length of the open box */
function litStand(c,it){ /* where to hop in from: the hooded box only from its open side */ const a0=(it.tier||1)>=3?LIT_YAW:Math.atan2(c.g.position.x-it.pos.x,c.g.position.z-it.pos.z); for(const r of [1.2,1.4])for(const a of [0,0.4,-0.4,0.8,-0.8,1.15,-1.15]){ const x=it.pos.x+Math.sin(a0+a)*r, z=it.pos.z+Math.cos(a0+a)*r; if(inB(x,z,0.4)&&clearAt(c,x,z,a0+a+Math.PI))return [x,z]; } return [it.pos.x+Math.sin(a0),it.pos.z+Math.cos(a0)]; }
function updateLitter(l){""")
rep("if(L){ goTo(c,L.pos.x,L.pos.z,'litter',L); return; }","if(L){ goTo(c,...litStand(c,L),'litter',L); return; }")
rep("if(a==='litter'&&it.dirt<it.cap&&!it.occupant){ setState(c,'litter',3.5); c.g.position.set(it.pos.x,0,it.pos.z);","if(a==='litter'&&it.dirt<it.cap&&!it.occupant&&dist2(c.g.position,it.pos)<2.2){ setState(c,'litter',3.9); c.speed=0; c.litFrom=[c.g.position.x,c.g.position.z]; c.litK=0; c.litH=litFace(c,it); hop(c,0.3,0.42);")
rep("case 'litter': if(c.stT<=0)","case 'litter': { const l=c.useItem; if(l&&c.litFrom){ c.litK=Math.min(1,c.litK+dt/0.4); const f=(l.tier||1)>=3?0.29:0; c.g.position.x=lerp(c.litFrom[0],l.pos.x+Math.sin(c.litH)*f,c.litK); c.g.position.z=lerp(c.litFrom[1],l.pos.z+Math.cos(c.litH)*f,c.litK); c.heading=angLerp(c.heading,c.litH,Math.min(1,dt*9)); } } if(c.stT<=0)")
rep("'<path d=\"M3 14a9 9.5 0 0 1 18 0z\" fill=\"#9fd8d8\"/><rect x=\"2\" y=\"13.5\" width=\"20\" height=\"7\" rx=\"2\" fill=\"#7ec8c8\"/><circle cx=\"12\" cy=\"13\" r=\"4.2\" fill=\"#3d6b6b\"/><path d=\"M8.2 14.8h7.6a4.2 4.2 0 0 1-7.6 0z\" fill=\"#eadcb4\"/>'","'<path d=\"M4 15V11.500a8 8.500 0 0 1 16 0V15z\" fill=\"#6fb9bb\" stroke=\"#fff1dc\" stroke-width=\"1.800\"/><rect x=\"2\" y=\"14.500\" width=\"20\" height=\"6.500\" rx=\"2\" fill=\"#7ec8c8\"/><rect x=\"4\" y=\"14.500\" width=\"16\" height=\"2.300\" fill=\"#eadcb4\"/>'")
rep("window.__wm={BM,","window.__wm={litStand,helpers,helperFree,loadGame,saveGame,BM,")
rep("litter:T>=2?0.62:0.52","litter:T>=3?0.76:T>=2?0.62:0.52")
rep("k==='litter'?0.62:","k==='litter'?0.72:")
rep("legA=[0.35,0.35,-1,-1]; baseY=0.2; tailUp=0.2; }","legA=[0.35,0.35,-1,-1]; baseY=0.2; tailUp=0.2; if(c.useItem&&(c.useItem.tier||1)>=3){ bend=2.3; c.tailB=lerp(c.tailB||0,bend,Math.min(1,dt*12)); tailUp=0.05; swish=0.03; } /* tail curled round inside the hood */ }")
rep("  if(c.jump>0.02){ rx=c.reach>0","  if(c.jump>0.02&&st==='litter')legA=[-0.5,-0.5,0.4,0.4]; else if(c.jump>0.02){ rx=c.reach>0")
# helpers: saved where they stand
rep("bonds,helpers:paidN(),catId,","bonds,helpers:paidN(),hps:helpers.filter(h=>!h.vol).map(h=>[+h.g.position.x.toFixed(2),+h.g.position.z.toFixed(2),+(h.heading||0).toFixed(2)]),catId,")
rep("for(let i=0;i<(d.helpers||0);i++)makeHelper();","for(let i=0;i<(d.helpers||0);i++)helperBack(makeHelper(),(d.hps||[])[i]);")
rep("function makeHelper(o={}){","""function helperFree(hp,x,z,back){ /* back: a spot it stood in before, so close to things is fine */ const P={x,z}, m=back?-0.1:0.3; return inB(x,z,back?0.2:0.5)&&!inPond(x,z,back?0:0.4)&&!navObst().some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2]+m)&&!(W.decoObst||[]).some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2]+m)&&!helpers.some(h=>h!==hp&&dist2(h.g.position,P)<(back?0.35:0.7))&&!W.cats.some(c=>!(c.away>0)&&!c.outside&&dist2(c.g.position,P)<(back?0.25:0.85)); }
function helperBack(hp,at){ /* after loading: where it stood, or if that's taken (or an older save) anywhere with room, away from the others */ let q=Array.isArray(at)&&isFinite(at[0])&&isFinite(at[1])&&helperFree(hp,at[0],at[1],true)?{x:at[0],z:at[1]}:null; if(q)hp.heading=+at[2]||0;
  else { let bv=-1; for(let k=0,n=0;k<160&&n<12;k++){ const s=rIn(1); if(!helperFree(hp,s.x,s.z))continue; n++; const v=Math.min(9,...helpers.filter(h=>h!==hp).map(h=>dist2(h.g.position,s)))*rand(0.6,1); if(v>bv){ bv=v; q=s; } } hp.heading=rand(0,6.28); }
  if(q)hp.g.position.set(q.x,0,q.z); hp.face=hp.heading; hp.g.rotation.y=hp.heading; hp.t=rand(0.5,4); }
function makeHelper(o={}){""")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
