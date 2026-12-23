// ---- photos of bonded pairs: whole little rooms built in 3D, so the two cats really sit in, on and behind things ----
const PAIR_SILLY=new Set(['heist','whodunit','boxbag','curtain','laserduel','bedhog']);
const pairMesh=(geo,col,p,o={})=>{ const m=new THREE.Mesh(geo,o.flat?new THREE.MeshBasicMaterial({color:col,transparent:o.op!=null,opacity:o.op??1,side:o.two?THREE.DoubleSide:THREE.FrontSide,depthWrite:o.op==null}):new THREE.MeshToonMaterial({color:col,gradientMap:gradTex,side:o.two?THREE.DoubleSide:THREE.FrontSide})); m.position.set(...p); if(o.r)m.rotation.set(...o.r); if(o.s)m.scale.set(...o.s); (o.g||PK.g).add(m); return m; };
const PK={g:null,
  box:(w,h,d,col,p,o)=>pairMesh(new THREE.BoxGeometry(w,h,d),col,p,o),
  cyl:(r1,r2,h,col,p,o)=>pairMesh(new THREE.CylinderGeometry(r1,r2,h,28),col,p,o),
  sph:(r,col,p,o)=>pairMesh(new THREE.SphereGeometry(r,22,16),col,p,o),
  tor:(r,t,col,p,o)=>pairMesh(new THREE.TorusGeometry(r,t,12,40),col,p,o),
  disc:(r,col,p,o)=>pairMesh(new THREE.CircleGeometry(r,40),col,p,Object.assign({flat:true,r:[-Math.PI/2,0,0]},o)),
  quad:(w,h,col,p,o)=>pairMesh(new THREE.PlaneGeometry(w,h),col,p,Object.assign({flat:true},o)),
  tube:(pts,r,col,o)=>pairMesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(q=>new V3(...q))),40,r,8),col,[0,0,0],o),
  shape:(pts,col,p,o)=>pairMesh(new THREE.ShapeGeometry(new THREE.Shape(pts.map(q=>new THREE.Vector2(...q)))),col,p,Object.assign({two:true},o)),
  grp:(p,r)=>{ const g=new THREE.Group(); g.position.set(...p); if(r)g.rotation.set(...r); PK.g.add(g); return g; },
  shade:(x,z,rx,rz,y=0.012,op=0.2)=>PK.disc(1,0x3a2618,[x,y,z],{op,s:[rx,rz,1]}),
  /* wall, skirting and a plank floor */
  room:(o={})=>{ const z=o.z??-1.5; PK.quad(16,9,o.wall??pick([0xf6e3c8,0xe8eef6,0xf3e0e6,0xe6f0df]),[0,4,z]); PK.quad(16,0.05,0xcbb79c,[0,0.215,z+0.03]); PK.quad(16,0.19,0xf6efe3,[0,0.095,z+0.03]);
    PK.quad(16,9,o.floor??0xd9b48a,[0,0,z+4.5],{r:[-Math.PI/2,0,0]}); if(o.planks!==false)for(let i=0;i<14;i++){ PK.quad(16,0.012,0xb58c62,[0,0.003,z+0.3+i*0.42],{r:[-Math.PI/2,0,0]}); for(let j=0;j<6;j++)PK.quad(0.012,0.42,0xb58c62,[((j*2.7+i*1.13)%14)-7,0.003,z+0.51+i*0.42],{r:[-Math.PI/2,0,0]}); }
    PK.quad(16,0.5,0x6b4326,[0,0.005,z+0.25],{r:[-Math.PI/2,0,0],op:0.12}); },
  rug:(x,z,rx,rz)=>{ const c=pick([0xe58fb5,0x7fb2e5,0x8fcf96,0xf2b45f]); PK.disc(1,c,[x,0.006,z],{s:[rx,rz,1]}); PK.disc(1,0xffffff,[x,0.008,z],{op:0.3,s:[rx*0.82,rz*0.82,1]}); PK.disc(1,c,[x,0.01,z],{s:[rx*0.74,rz*0.74,1]}); },
  frame:(x,y,z,w,h)=>{ PK.box(w,h,0.05,0x8a6446,[x,y,z]); PK.quad(w-0.12,h-0.12,pick([0xbfe0f2,0xf4d7a8,0xd8ecc8]),[x,y,z+0.03]); PK.disc(w*0.13,0xe9a04a,[x+w*0.18,y+h*0.16,z+0.034],{r:[0,0,0]}); PK.shape([[-w/2+0.06,-h/2+0.06],[-w*0.1,h*0.1],[w*0.12,-h*0.1],[w*0.22,0],[w/2-0.06,-h/2+0.06]],0x7fae78,[x,y,z+0.036],{flat:true}); },
  plant:(x,z,s=1)=>{ PK.shade(x,z,0.3*s,0.2*s); PK.cyl(0.2*s,0.15*s,0.32*s,0xc98b5e,[x,0.16*s,z]); PK.cyl(0.22*s,0.22*s,0.07*s,0xb07648,[x,0.33*s,z]); for(let i=0;i<9;i++){ const a=i*2.4, q=0.13+0.1*(i%3); PK.sph(0.13*s,i%2?0x5fa35a:0x6cc06a,[x+Math.cos(a)*q*s,(0.58+(i%3)*0.13)*s,z+Math.sin(a)*q*s],{s:[0.5,1.75,0.5],r:[Math.sin(a)*0.55,0,-Math.cos(a)*0.55]}); } },
  win:(x,y,z,w,h)=>{ PK.box(w+0.2,h+0.2,0.06,0xffffff,[x,y,z]); PK.quad(w,h,0xbfe8f7,[x,y,z+0.035]); PK.shape([[-w/2,-h/2],[-w/2,-h*0.26],[-w*0.2,-h*0.17],[w*0.12,-h*0.27],[w/2,-h*0.18],[w/2,-h/2]],0x8fd17d,[x,y,z+0.04],{flat:true}); PK.box(0.05,h,0.05,0xffffff,[x,y,z+0.05]); PK.box(w,0.05,0.05,0xffffff,[x,y,z+0.05]); },
  cam:(p,l,fov=30)=>{ pCam.fov=fov; pCam.position.set(...p); pCam.lookAt(...l); },
  /* a cat, posed: o = {state,sit, y core height, rx,rz body, hx,hy,hz head, leg:[fl,fr,bl,br], lz: leg spread, eye, ears} */
  cat:(c,x,y,z,ry,o={})=>{ const s=c.pairK||1; c.g.scale.setScalar(s); c.g.position.set(x,y,z); cardPose(c,o.state||'idle',!!o.sit,ry); c.shake=0; c.g.position.set(x,y,z); const C=c.core, H=c.head;
    if(o.y!=null)C.position.y=o.y+(c.legLift||0)*Math.max(0,Math.cos(o.leg&&o.leg[2]!=null?o.leg[2]:c.legs[2].rotation.x)); /* long-legged breeds */ if(o.rx!=null)C.rotation.x=o.rx; C.rotation.z=o.rz??C.rotation.z; if(o.hx!=null)H.rotation.x=o.hx; H.rotation.y=o.hy??0; H.rotation.z=o.hz??0; if(o.hp)H.position.set(...o.hp);
    if(o.leg)c.legs.forEach((L,i)=>{ if(o.leg[i]!=null)L.rotation.x=o.leg[i]; }); if(o.lz)c.legs.forEach((L,i)=>{ if(o.lz[i]!=null)L.rotation.z=o.lz[i]; }); if(o.ears)c.ears.forEach((e,i)=>{ e.rotation.z=(i?1:-1)*(0.35+o.ears); }); if(o.eye!=null)c.eyes.forEach(e=>e.scale.y=o.eye); c.g.updateMatrixWorld(true); },
  /* pupils looking aside: dx, dy in the eye's own small measure */
  look:(c,dx,dy)=>{ c.eyes.forEach((e,i)=>{ const v=Array.isArray(dx)?dx[i]:dx; e.children[1].position.x+=v; e.children[1].position.y+=dy; e.children[2].position.x+=v; e.children[2].position.y+=dy; }); },
  /* the tail laid along points in the room, with more links if it needs them */
  tail:(c,pts,max)=>{ c.g.updateMatrixWorld(true); const T=c.tail[0].parent, st=T.getWorldPosition(new V3()), cv=new THREE.CatmullRomCurve3([st,...pts.map(q=>new V3(...q))]), L0=cv.getLength(), L=max?Math.min(max,L0):L0, n=Math.max(9,Math.ceil(L/0.085)), S0=c.tail.map(m=>m.scale.x);
    for(let i=0;i<n;i++){ const p=cv.getPointAt(i/(n-1)*L/L0), k=Math.min(8,Math.floor(i*9/n)); let m; if(i<9)m=c.tail[i]; else { m=new THREE.Mesh(c.tail[0].geometry.clone(),c.tail[k].material.clone()); T.add(m); PK.extra.push([T,m]); } if(i<9&&n>9)m.material=c.tail[k].material; T.worldToLocal(p); m.position.copy(p); m.scale.setScalar(S0[k]); } },
  head:c=>{ c.g.updateMatrixWorld(true); return c.head.getWorldPosition(new V3()); },
  on:(c,p)=>{ c.g.updateMatrixWorld(true); return c.head.localToWorld(new V3(...p)); },
  extra:[]};
const PAIR={
  hearts:{line:(n,m)=>`${n} and ${m} watch the birds together. Every morning.`,pose:(a,b)=>{ const z=-0.75;
      PK.quad(16,9,pick([0xf6e3c8,0xf3e0e6,0xe6f0df]),[0,2,z-0.1]); PK.quad(3.5,2.5,0xffffff,[0,1.2,z-0.05]); PK.quad(3.2,2.25,0xbfe8f7,[0,1.22,z-0.04]);
      PK.shape([[-1.6,0],[-1.6,0.5],[-0.9,0.72],[0,0.5],[0.8,0.74],[1.6,0.52],[1.6,0]],0x8fd17d,[0,0.095,z-0.035],{flat:true}); PK.shape([[-1.6,0],[-1.6,0.28],[-0.3,0.42],[1.6,0.2],[1.6,0]],0x7fc36e,[0,0.095,z-0.03],{flat:true});
      for(const [x,y,s] of [[-1.05,1.95,1],[0.85,2.08,0.8]])for(const [dx,dy,r] of [[0,0,0.16],[-0.17,-0.03,0.11],[0.17,-0.03,0.12]])PK.disc(r*s,0xffffff,[x+dx*s,y+dy*s,z-0.032],{r:[0,0,0],s:[1.2,0.8,1]});
      PK.tube([[1.65,1.5,z-0.01],[0.9,1.62,z-0.01],[-0.5,1.6,z-0.01]],0.028,0x7a5a3e,{flat:true}); for(const [x,y] of [[0.75,1.72],[-0.4,1.7],[1.25,1.68]])PK.disc(0.07,0x7fae78,[x,y,z],{r:[0,0,0.5],s:[1.5,0.75,1]});
      for(const [x,col] of [[-0.02,0xe2865a],[0.27,0x6b8fc8]]){ const y=1.745, s=x<0?1:-1; PK.disc(0.085,col,[x,y,z+0.01],{r:[0,0,0],s:[1.15,0.95,1]}); PK.disc(0.058,col,[x+0.075*s,y+0.085,z+0.012],{r:[0,0,0]}); PK.disc(0.012,0x2a1a10,[x+0.09*s,y+0.1,z+0.014],{r:[0,0,0]}); PK.shape([[0,0.018],[0.05*s,0],[0,-0.018]],0xe2b04a,[x+0.128*s,y+0.085,z+0.012],{flat:true}); PK.shape([[0,0.03],[-0.11*s,0.06],[-0.1*s,-0.02]],col,[x-0.07*s,y,z+0.009],{flat:true}); }
      PK.box(0.06,2.25,0.05,0xffffff,[1.05,1.22,z]); PK.box(0.06,2.25,0.05,0xffffff,[-1.05,1.22,z]);
      PK.box(4.4,0.14,1.7,0xf4ede0,[0,-0.07,0.05]); PK.box(4.4,0.05,0.06,0xd8c9b0,[0,-0.165,0.86]); for(const x of [-0.62,0.62])PK.shade(x,0,0.42,0.6,0.006,0.16);
      PK.cat(a,-0.62,0,0,Math.PI-0.1,{sit:true,hx:-0.15,hy:-0.25}); PK.cat(b,0.62,0,0,Math.PI+0.1,{sit:true,hx:-0.1,hy:0.3});
      for(const [c,s] of [[a,-1],[b,1]])PK.tail(c,[[s*0.42,0.3,0.66],[s*0.27,0.48,0.72],[s*0.17,0.66,0.74],[s*0.085,0.68,0.74],[s*0.038,0.57,0.74]]);
      PK.cam([0,1.2,5.0],[0,0.8,0],29); }},
  onebed:{line:()=>`We bought two beds. We needed one.`,pose:(a,b)=>{ PK.room({z:-1.35}); PK.frame(1.35,1.6,-1.3,0.9,0.68); PK.plant(-2.15,-0.95,1.1); const bc=pick([0x7fa8d8,0xe59ab4,0xa58fd0]);
      const bed=(x,z)=>{ PK.shade(x,z,0.98,0.74,0.008,0.22); PK.cyl(0.84,0.9,0.16,bc,[x,0.08,z],{s:[1,1,0.76]}); PK.disc(0.74,0xfff3e0,[x,0.165,z],{s:[1,0.76,1]}); PK.tor(0.8,0.12,bc,[x,0.2,z],{r:[-Math.PI/2,0,0],s:[1,0.76,1]}); };
      bed(-0.72,0); bed(1.42,0.1); 
      PK.cat(a,-1.02,0.13,-0.06,0.22,{state:'sleep',y:0.3,hx:0.3,hy:0.25,hz:-0.12,eye:0.06}); PK.cat(b,-0.34,0.13,0.02,-0.18,{state:'sleep',y:0.3,hx:0.16,hy:-0.05,hz:0.1,eye:0.5});
      PK.tail(a,[[-1.45,0.3,-0.45],[-1.66,0.26,-0.05],[-1.62,0.24,0.35]]); PK.tail(b,[[0.12,0.34,-0.42],[0.42,0.3,-0.05],[0.46,0.3,0.3]]);
      PK.cam([0.3,2.2,5.7],[0.3,0.66,0],28.5); }},
  bath:{line:(n,m)=>`${n} does ${m}'s hair. ${m} has no say in it.`,pose:(a,b)=>{ PK.room({z:-1.5}); PK.rug(0,0.2,1.75,0.95); PK.win(1.2,1.75,-1.46,1.0,0.95); PK.frame(-1.35,1.7,-1.45,0.75,0.6); PK.plant(1.95,-1.05,1.05);
      PK.shade(-0.5,0.05,0.5,0.45,0.014); PK.shade(0.35,0.1,0.5,0.62,0.014);
      PK.cat(b,0.36,0,0.02,0.12,{state:'sleep',y:0.3,hx:0.12,hy:-0.05,hz:-0.22,eye:0.3,ears:0.45}); PK.cat(a,-0.46,0,0.1,1.02,{sit:true,y:0.52,rx:-0.24,hx:0.55,hy:0.1,hz:-0.12,eye:0.12,leg:[0.3,0.3,-0.75,-0.75]});
      { const p=PK.on(a,[0,-0.15,0.3]); PK.sph(0.055,0xf28aa0,[p.x+0.02,p.y+0.02,p.z],{s:[0.8,0.5,1.5],r:[0.7,1.0,0]}); const h=PK.on(b,[0,0.27,0.1]); for(let i=0;i<5;i++)PK.sph(0.05,b.coat?COATS[b.coat.base].body:0xffffff,[h.x+(i-2)*0.045,h.y-0.01,h.z+(i%2)*0.04],{s:[0.35,1.5,0.35],r:[0.2,0,(i-2)*-0.35]}); }
      PK.tail(b,[[0.66,0.2,-0.5],[0.92,0.09,-0.22],[0.97,0.08,0.12],[0.86,0.08,0.4]],0.88); PK.tail(a,[[-1.12,0.12,0.0],[-1.1,0.08,0.42],[-0.8,0.08,0.66]],0.78);
      PK.cam([0.1,1.5,5.0],[0.02,0.72,0.1],28); }},
  doormat:{line:()=>`This is who meets us when we get home.`,pose:(a,b)=>{ PK.room({z:-2.3}); PK.quad(16,9,0xcfae86,[0,0.002,2.2],{r:[-Math.PI/2,0,0]}); for(let i=0;i<12;i++)PK.quad(0.014,9,0xb58c62,[-3.3+i*0.6,0.004,2],{r:[-Math.PI/2,0,0]});
      PK.box(2.1,0.05,1.25,0x9a7448,[0,0.03,0.25]); PK.box(1.9,0.02,1.05,0xb98f5c,[0,0.06,0.25]); { const g=PK.grp([0,0.075,0.62],[-Math.PI/2,0,0]); for(const [x,y,r] of [[0,0,0.075],[-0.1,0.09,0.036],[-0.035,0.13,0.036],[0.035,0.13,0.036],[0.1,0.09,0.036]])PK.disc(r,0x6b4c34,[x,y,0],{r:[0,0,0],g}); }
      for(const [x,r] of [[1.42,0.1],[1.72,-0.06]]){ const g=PK.grp([x,0,0.0],[0,r,0]), c=0x5b86c8; PK.shade(x,0.02,0.18,0.36,0.008,0.18); PK.box(0.22,0.05,0.56,0xfff7ea,[0,0.03,0.02],{g}); PK.sph(0.13,c,[0,0.09,0.17],{g,s:[0.85,0.65,1.1]}); PK.box(0.2,0.14,0.3,c,[0,0.11,-0.1],{g}); PK.disc(0.075,0x2f3b52,[0,0.183,-0.1],{g,s:[0.9,1.3,1]}); for(const z of [0.08,0.15])PK.box(0.12,0.012,0.02,0xffffff,[0,0.17-(z-0.08)*0.3,z],{g}); }
      PK.cyl(0.17,0.15,0.62,0x7a9a6a,[-1.65,0.31,-0.75]); PK.tube([[-1.62,0.3,-0.75],[-1.58,1.05,-0.75],[-1.5,1.22,-0.75],[-1.42,1.1,-0.75]],0.025,0x8a5a3b); PK.cyl(0.05,0.09,0.6,0xd8605f,[-1.7,0.72,-0.78],{r:[0,0,0.1]});
      PK.shade(-0.5,0.1,0.42,0.55,0.075); PK.shade(0.5,0.1,0.42,0.55,0.075);
      PK.cat(a,-0.5,0.07,0.05,0.16,{sit:true,hx:-0.62,hy:0,hz:0.16,eye:1}); PK.cat(b,0.5,0.07,0.05,-0.16,{sit:true,hx:-0.66,hy:0,hz:-0.12,eye:1});
      PK.tail(a,[[-0.95,0.2,-0.35],[-1.05,0.14,0.05],[-0.9,0.12,0.4]]); PK.tail(b,[[0.92,0.2,-0.35],[1.04,0.14,0.05],[0.9,0.12,0.4]]); PK.cam([0,3.3,3.9],[0,0.42,-0.05],31); }},
  yinyang:{line:(n,m)=>`We can't tell where ${n} ends and ${m} begins.`,pose:(a,b)=>{ PK.quad(16,16,0xd9b48a,[0,0,0],{r:[-Math.PI/2,0,0]}); for(let i=0;i<20;i++)PK.quad(16,0.014,0xb58c62,[0,0.003,-4+i*0.46],{r:[-Math.PI/2,0,0]}); const bc=pick([0x7fa8d8,0xe59ab4,0x8fc79a]);
      PK.shade(0.05,0.08,1.42,1.42,0.006,0.25); PK.cyl(1.26,1.32,0.16,bc,[0,0.08,0]); PK.disc(1.15,0xfff3e0,[0,0.165,0]); PK.tor(1.2,0.15,bc,[0,0.2,0],{r:[-Math.PI/2,0,0]}); PK.shade(0,0,0.95,0.95,0.17,0.12);
      PK.cat(a,-0.35,0.13,0.05,0.12,{state:'sleep',y:0.3,hx:0.42,hy:0.75,hz:-0.25,eye:0.06}); PK.cat(b,0.35,0.13,-0.05,Math.PI+0.12,{state:'sleep',y:0.3,hx:0.42,hy:0.75,hz:-0.25,eye:0.06});
      PK.tail(a,[[-0.22,0.42,-0.84],[0.15,0.38,-1.04],[0.6,0.36,-0.96],[0.92,0.34,-0.6],[0.98,0.32,-0.25]],0.82); PK.tail(b,[[0.22,0.42,0.84],[-0.15,0.38,1.04],[-0.6,0.36,0.96],[-0.92,0.34,0.6],[-0.98,0.32,0.25]],0.82);
      for(const c of [a,b])c.eyes.forEach(e=>e.scale.set(1.05,0.05,0.35));
      PK.cam([0,5.0,1.9],[0,0.2,0.02],32); }},
  heist:{line:(n,m)=>`${n} is the brains. ${m} is the ladder.`,pose:(a,b)=>{ PK.room({z:-1.1,wall:0xe6f0df}); for(let i=0;i<9;i++)PK.quad(16,0.02,0xd3dfcb,[0,0.6+i*0.42,-1.08]);
      PK.box(1.75,0.09,0.95,0xb98a5c,[1.33,1.86,-0.5]); PK.box(0.08,0.3,0.4,0x8a6446,[0.75,1.68,-0.85]); PK.box(0.08,0.3,0.4,0x8a6446,[1.9,1.68,-0.85]);
      { const x=0.76, y=1.91; PK.cyl(0.24,0.24,0.42,0xe89a4c,[x,y+0.19,-0.22]); for(let i=0;i<14;i++){ const t=i*2.4; PK.sph(0.055,i%2?0xf6c27a:0xd9813a,[x+Math.cos(t)*0.22,y+0.05+(i%5)*0.075,-0.22+Math.abs(Math.sin(t))*0.2],{s:[1.2,0.7,0.7],r:[0,0,t]}); } PK.cyl(0.27,0.27,0.5,0xe4f6ff,[x,y+0.25,-0.22],{flat:true,op:0.4}); PK.tor(0.25,0.02,0xffffff,[x,y+0.47,-0.22],{r:[Math.PI/2,0,0]}); PK.cyl(0.25,0.25,0.09,0xd8605f,[x,y+0.53,-0.22]); PK.sph(0.06,0xd8605f,[x,y+0.61,-0.22]); PK.box(0.3,0.17,0.01,0xfff7ea,[x,y+0.24,0.06]); const g=PK.grp([x,y+0.24,0.07]); PK.sph(0.05,0xe0507a,[-0.015,0,0],{g,s:[1.5,0.8,0.1]}); PK.shape([[0.05,0],[0.11,0.045],[0.11,-0.045]],0xe0507a,[0,0,0.006],{g,flat:true}); }
      PK.cyl(0.16,0.16,0.4,0x7fb2e5,[1.4,2.11,-0.4]); PK.cyl(0.15,0.15,0.3,0xf6e3b0,[1.8,2.06,-0.4]); PK.cyl(0.17,0.17,0.05,0x8a6446,[1.4,2.33,-0.4]); PK.cyl(0.16,0.16,0.05,0x8a6446,[1.8,2.23,-0.4]);
      PK.shade(-0.1,0,0.85,0.42); PK.cat(b,-0.12,0,0,Math.PI/2,{y:0.44,rx:0.03,hx:-0.12,hy:-1.05,hz:0.1,eye:1,ears:0.4,leg:[-0.12,-0.12,0.14,0.14],lz:[0.12,-0.12,0.12,-0.12]});
      PK.cat(a,-0.02,0.8,0,Math.PI/2,{y:0.6,rx:-0.92,hx:0.2,hy:-0.45,hz:0,eye:1,leg:[-1.35,-1.7,0.98,0.8]}); PK.tail(a,[[-0.5,1.0,0.05],[-0.78,1.12,0.1],[-0.95,1.42,0.1],[-0.82,1.68,0.1]]); PK.tail(b,[[-0.9,0.62,0.05],[-1.1,0.8,0.1],[-1.02,0.98,0.12]]);
      PK.cam([0.35,1.5,6.0],[0.35,1.27,0],30); }},
  whodunit:{line:(n,m)=>`Nobody saw anything. ${n} says it was ${m}.`,pose:(a,b)=>{ PK.room({z:-1.4}); PK.win(0,2.0,-1.36,1.5,1.0); PK.box(2.0,0.08,0.3,0xffffff,[0,1.4,-1.25]); PK.cyl(0.14,0.11,0.2,0xc98b5e,[-0.6,1.54,-1.2]); for(let i=0;i<5;i++)PK.sph(0.09,0x6cc06a,[-0.6+(i-2)*0.07,1.74+(i%2)*0.06,-1.2],{s:[0.5,1.5,0.5],r:[0,0,(2-i)*0.4]}); PK.disc(0.1,0x9a7448,[0.45,1.445,-1.17],{op:0.35,s:[1.3,0.8,1]});
      /* the pot, the soil and the poor plant */ const S=PK.sph; S(0.42,0x6b4a32,[0,0,0.55],{s:[1.35,0.24,0.75]}); for(let i=0;i<26;i++){ const t=i*2.4, r=0.35+0.12*(i%5); S(0.035+0.012*(i%3),i%2?0x6b4a32:0x57391f,[Math.cos(t)*r*1.5,0.015,0.6+Math.sin(t)*r*0.75]); }
      const pot=(x,z,ry,rx,rz,s,t0,t1)=>pairMesh(new THREE.CylinderGeometry(0.27,0.2,0.36,24,1,true,t0,t1),0xc97a4c,[x,0.12,z],{r:[rx,ry,rz],s:[s,s,s],two:true}); pot(-0.36,0.5,0.4,0,1.35,1,0,3.6); pot(0.42,0.72,1.9,1.2,0.4,0.85,0,1.5); pot(0.05,0.98,0.2,1.45,0,0.75,0,1.1); pot(-0.62,0.86,2.6,1.4,0.2,0.6,0,1.0);
      PK.tube([[-0.1,0.12,0.55],[0.12,0.2,0.62],[0.36,0.16,0.7]],0.022,0x4f8f4a); for(const [x,y,z,r] of [[0.12,0.27,0.62,0.6],[0.24,0.12,0.72,-0.7],[0.38,0.24,0.68,1.2],[0.5,0.13,0.74,1.7]])S(0.1,0x6cc06a,[x,y,z],{s:[0.5,1.35,0.4],r:[0.3,0,-r]}); S(0.075,0xff8fb1,[0.56,0.1,0.82]); S(0.035,0xffe27a,[0.57,0.13,0.88]);
      PK.shade(-0.95,0,0.5,0.5); PK.shade(0.95,0,0.5,0.5); const soil=(x,z)=>S(0.05,0x57391f,[x,0.012,z],{s:[1,0.2,1.2]}); soil(0.72,0.72); soil(0.86,0.55); soil(0.98,0.68);
      PK.cat(a,-0.95,0,0,0.42,{sit:true,hx:-0.02,hy:0.85,hz:0,eye:1}); PK.cat(b,0.95,0,0,-0.12,{sit:true,hx:-0.3,hy:0.62,hz:0.1,eye:0.85,ears:0.3}); PK.look(a,0.018,0); PK.look(b,0.022,0.018);
      for(const p of [[-0.02,-0.3,0.08],[0.06,-0.29,0.11]]){ const L=b.legs[1], q=L.localToWorld(new V3(...p)); S(0.035,0x57391f,[q.x,q.y,q.z]); }
      PK.tail(a,[[-1.35,0.16,-0.3],[-1.55,0.09,0.05],[-1.42,0.08,0.42]]); PK.tail(b,[[1.3,0.16,-0.35],[1.55,0.09,0],[1.42,0.08,0.4]]); PK.cam([0,1.55,4.9],[0,0.66,0.1],30); }},
  boxbag:{line:()=>`It has been like this since Tuesday.`,pose:(a,b)=>{ PK.room({z:-1.5}); PK.rug(0,0.15,1.9,0.85); PK.frame(1.3,1.85,-1.45,0.8,0.6); PK.plant(-2.05,-1.1,1.1);
      /* the box: open on top, one flap towards us */ const bx=-0.62, H=0.92, w=0.62, C=0xc8955a, D=0x9c6c3c; PK.shade(bx,0.05,0.95,0.75,0.014,0.22); PK.box(2*w,H,0.04,C,[bx,H/2,0.58]); PK.box(2*w,H,0.04,D,[bx,H/2,-0.58]); PK.box(0.04,H,1.16,C,[bx+w,H/2,0]); PK.box(0.04,H,1.16,C,[bx-w,H/2,0]); PK.box(2*w,0.03,1.16,D,[bx,0.02,0]);
      { const f=PK.grp([bx,H,0.6],[0.9,0,0]); PK.box(2*w-0.02,0.025,0.36,0xd9a96a,[0,0,0.18],{g:f}); const l=PK.grp([bx-w,H,0],[0,0,0.55]); PK.box(0.36,0.025,1.12,0xd9a96a,[-0.18,0,0],{g:l}); PK.box(0.3,0.03,0.02,0xe8d3a4,[bx,0.7,0.605]); PK.box(0.26,0.13,0.012,0xb07d45,[bx,0.4,0.605]); }
      PK.cat(a,bx+0.02,0.3,-0.08,0.35,{sit:true,y:0.44,rx:-0.45,hx:0.62,hy:0.62,hz:0,eye:1,leg:[0.5,0.5,-0.2,-0.2]}); PK.look(a,0.008,-0.02); { const C2=['tuxedo','socks','calico'].includes(a.coat.pattern)?0xffffff:COATS[a.coat.base].body; for(const x of [-0.05,0.36])PK.sph(0.1,C2,[bx+x,H+0.045,0.6],{s:[0.9,0.65,1.2],r:[0.4,0,0]}); }
      /* the paper bag, standing open */ const px=0.7, K=0xb88d58, bh=0.72; PK.shade(px,0.2,0.68,0.58,0.014,0.22); const bag=(q,wd,ry)=>{ const g=PK.grp(q,[0,ry,0]), P=[[-wd/2,0],[-wd/2,bh]]; for(let i=1;i<9;i++)P.push([-wd/2+wd*i/9,bh+(i%2?-0.045:0.01)]); P.push([wd/2,bh],[wd/2,0]); PK.shape(P,K,[0,0,0],{g}); }; bag([px,0,0.58],0.98,0); bag([px,0,-0.26],0.98,0); bag([px-0.49,0,0.16],0.84,Math.PI/2); bag([px+0.49,0,0.16],0.84,Math.PI/2);
      for(const x of [-0.25,0.05,0.3])PK.quad(0.012,0.6,0x8f6a3c,[px+x,0.33,0.585],{op:0.35,r:[0,0,x*0.12]}); PK.quad(0.34,0.24,0x7fae78,[px,0.34,0.587]); PK.disc(0.07,0xfff7ea,[px,0.34,0.59],{r:[0,0,0]});
      PK.cat(b,px+0.1,0.0,0.08,-0.75,{sit:true,y:0.36,rx:-0.62,hx:-0.05,hy:-0.18,hz:-0.12,eye:1,leg:[0.5,0.5,-0.2,-0.2]}); PK.look(b,-0.014,0.02); for(const L of [...a.legs,...b.legs])L.scale.setScalar(0.01); /* tucked away inside */
      { const K2=COATS[b.coat.base], fur=b.coat.pattern==='calico'?0xfaf6ef:K2.body, tip=['tuxedo','socks','calico'].includes(b.coat.pattern)?0xffffff:fur; PK.tube([[px-0.27,0.6,0.42],[px-0.38,0.8,0.48],[px-0.49,1.0,0.48]],0.078,fur); PK.sph(0.1,tip,[px-0.52,1.06,0.48],{s:[0.9,1.1,0.85]}); for(const d of [-0.05,0,0.05])PK.sph(0.035,tip,[px-0.545+d,1.15-Math.abs(d)*0.4,0.52]); for(const [q,h] of [[0.02,0],[0.09,0.09]])PK.tube([[px-0.75-q,1.18+h*0.3,0.5],[px-0.67-q*0.4,1.29+h*0.6,0.5],[px-0.52,1.33+h,0.5]],0.01,0xffffff,{flat:true,op:0.75}); }
      PK.cam([0.1,1.8,5.2],[0.08,0.78,0.05],30); }},
  curtain:{line:()=>`We thought it was one very long cat.`,pose:(a,b)=>{ PK.room({z:-0.9}); PK.win(0,1.95,-0.86,2.9,1.5); PK.tube([[-2.3,2.82,0.3],[0,2.83,0.3],[2.3,2.82,0.3]],0.035,0x8a6446); PK.sph(0.08,0x8a6446,[-2.05,2.82,0.3]); PK.sph(0.08,0x8a6446,[2.05,2.82,0.3]);
      const cu=pick([0xd8605f,0x5f8fce,0x6fb08a,0xb58ad0]), w=2.35, geo=new THREE.PlaneGeometry(w,2.78,90,30), v=geo.attributes.position; for(let i=0;i<v.count;i++){ const x=v.getX(i), y=v.getY(i)+1.39, d=Math.max(0,1-Math.abs(y-0.45)/0.75), bump=Math.exp(-((x+0.72)**2)/0.12)+Math.exp(-((x-0.72)**2)/0.12); v.setZ(i,Math.sin(x*19)*0.05*(1-0.6*Math.min(1,d*bump))+0.16*d*bump); } geo.computeVertexNormals(); pairMesh(geo,cu,[0,1.42,0.34],{two:true}); for(let i=0;i<8;i++)PK.tor(0.05,0.012,0xe2b04a,[-1.1+i*0.315,2.82,0.33]);
      { const g2=geo.clone(); pairMesh(g2,0xffffff,[0,1.42,0.345],{flat:true,op:0.0}); } PK.shade(0,0.2,1.7,0.42);
      PK.cat(a,-0.98,0,-0.12,-Math.PI/2,{y:0.46,rx:0,hx:-0.05,hy:1.0,hz:0.08,eye:1,leg:[0,0,0,0]}); PK.cat(b,1.02,0,-0.12,-Math.PI/2,{y:0.46,rx:0,hx:0,hy:0,leg:[0,0,0.05,-0.1]});
      PK.tail(b,[[1.7,0.66,-0.1],[1.86,0.95,-0.05],[1.8,1.22,0],[1.94,1.4,0.02]],0.8); PK.tail(a,[[-0.25,0.5,-0.2],[-0.15,0.6,-0.2],[-0.1,0.7,-0.2]]); PK.cam([0,1.35,6.1],[0,1.3,0],30); }},
  laserduel:{line:(n,m)=>`${m} found the dot. ${n} hasn't noticed yet.`,pose:(a,b)=>{ PK.room({z:-1.5}); PK.rug(0,0.25,1.9,0.9); const so=0x7f9ccf; PK.box(2.6,0.5,0.7,so,[-0.2,0.35,-1.1]); PK.box(2.6,0.75,0.22,so,[-0.2,0.85,-1.36]); for(const x of [-1.55,1.15])PK.box(0.24,0.72,0.74,0x6e8bc0,[x,0.46,-1.08]); PK.box(1.0,0.16,0.6,0x93aede,[-0.72,0.66,-1.02]); PK.box(1.0,0.16,0.6,0x93aede,[0.32,0.66,-1.02]); PK.plant(1.95,-1.05,1.15);
      PK.shade(-0.72,0.1,0.55,0.65,0.014); PK.shade(0.85,0.05,0.7,0.55,0.014);
      PK.cat(a,-0.78,0,0.05,0.62,{sit:true,hx:0,hy:0.3,hz:0.1,eye:1}); PK.cat(b,0.86,0,0.02,-1.12,{y:0.4,rx:0.26,hx:-0.3,hy:0.12,hz:0,eye:1.1,leg:[-1.1,-1.0,-0.1,-0.2],ears:-0.1}); PK.look(a,0.012,0); PK.look(b,-0.01,-0.004);
      { const p=a.core.localToWorld(new V3(0.03,-0.13,0.6)), d=new V3().subVectors(pCam.position,p).normalize(); PK.sph(0.034,0xff2a2a,[p.x,p.y,p.z],{flat:true}); PK.sph(0.075,0xff3a3a,[p.x,p.y,p.z],{flat:true,op:0.4}); PK.sph(0.13,0xff5a5a,[p.x,p.y,p.z],{flat:true,op:0.18}); PK.sph(0.012,0xffffff,[p.x+0.005,p.y+0.005,p.z+0.034],{flat:true}); }
      PK.tail(a,[[-1.35,0.16,-0.2],[-1.52,0.09,0.15],[-1.35,0.08,0.5]]); PK.tail(b,[[1.5,0.75,-0.25],[1.72,1.0,-0.2],[1.62,1.28,-0.15],[1.75,1.42,-0.1]]); PK.cam([0.08,1.4,5.1],[0.1,0.74,0],30); }},
  bedhog:{line:()=>`There's plenty of room, they say.`,pose:(a,b)=>{ PK.room({z:-1.75}); PK.box(3.9,1.35,0.14,0x8a6446,[0,0.65,-1.62]); PK.box(3.6,1.05,0.05,0xa77b52,[0,0.68,-1.54]); PK.box(3.8,0.5,3.6,0xfbf6ee,[0,-0.02,0.25]); PK.box(3.9,0.25,3.7,0x8a6446,[0,-0.25,0.25]);
      const Y=0.24, S=PK.sph, bl=pick([0x8fb4e0,0xe8a6be,0x9fcf9a]); for(const x of [-0.95,0.95])S(0.6,0xffffff,[x,Y+0.08,-1.12],{s:[1.35,0.3,0.62]});
      /* a blanket the cats lie on, and the person squeezed in at the very edge */ PK.box(3.84,0.05,2.5,bl,[0,Y+0.01,0.83]); PK.box(3.84,0.07,0.24,0xffffff,[0,Y+0.02,-0.4]);
      S(0.5,bl,[-1.5,Y,0.75],{s:[0.62,0.62,2.5]}); S(0.24,0xffffff,[-1.5,Y+0.06,-0.4],{s:[1.25,0.95,0.55]}); S(0.3,0xfff3d6,[-1.5,Y+0.1,-0.62],{s:[0.95,0.75,0.7]}); { const hx=-1.46, hy=Y+0.36, hz=-0.98, F=(u,v,r=0.242)=>[hx+u*r,hy+(v*0.84+0.42)*r,hz+(0.84-v*0.5)*r*0.98];
        S(0.24,0xf2c9a4,[hx,hy,hz]); S(0.262,0x6b4a32,[hx,hy+0.05,hz-0.085],{s:[1.04,1,0.92]}); for(const x of [-0.42,0.42]){ S(0.047,0xffffff,F(x,0.12),{flat:true,s:[1,1,0.5]}); const p=F(x+0.1,0.1,0.268); S(0.026,0x3a2a20,p,{flat:true}); const q=F(x,0.48,0.262); PK.tube([[q[0]-0.045,q[1]+(x<0?0:0.014),q[2]],[q[0],q[1]+(x<0?0.018:0.034),q[2]+0.004],[q[0]+0.045,q[1]+(x<0?0.002:0.012),q[2]]],0.011,0x5a3d29,{flat:true}); }
        const m=F(0,-0.42,0.25); PK.tube([[m[0]-0.05,m[1]+0.002,m[2]],[m[0]-0.005,m[1]-0.006,m[2]+0.004],[m[0]+0.035,m[1]+0.004,m[2]+0.002],[m[0]+0.06,m[1]+0.022,m[2]-0.004]],0.01,0xb5574a,{flat:true}); S(0.032,0xeab68e,F(0,-0.1,0.255)); }
      PK.shade(-0.05,0.05,0.75,0.55,Y+0.045,0.2); PK.shade(0.98,0.9,0.8,0.55,Y+0.045,0.2);
      for(const [c,x,z,ry] of [[a,-0.2,-0.1,0.7],[b,0.98,0.76,-0.62]]){ PK.cat(c,x,Y+0.03,z,ry,{state:'flop'}); c.head.rotation.set(0.95,0,-1.0); c.legs[0].rotation.x=-1.25; c.legs[1].rotation.x=-0.8; c.legs[2].rotation.x=1.1; c.legs[3].rotation.x=0.75; c.eyes.forEach(e=>e.scale.y=0.1); }
      PK.cam([0.15,3.3,4.4],[-0.05,0.25,0.05],31); }}};
for(const k in PAIR)CARD_SCENES[k]={line:PAIR[k].line};
const PAIR_ALL=['carpet',...Object.keys(PAIR)];
function pairPose(scene,cats){ const [a,b]=cats, mx=Math.max(a.g.scale.x,b.g.scale.x), undo=[]; PK.g=new THREE.Group(); pScene.add(PK.g); cardX.push(PK.g); PK.extra=[];
  for(const c of cats){ c.pairK=Math.max(0.86,c.g.scale.x/mx); const sc=c.g.scale.clone(), N=[c.core,c.head,...c.legs,...c.ears,...c.eyes,...c.eyes.flatMap(e=>e.children),...c.tail].map(o=>[o,o.position.clone(),o.rotation.clone(),o.scale.clone(),o.material]); undo.push(()=>{ c.g.scale.copy(sc); for(const [o,p,r,s,m] of N){ o.position.copy(p); o.rotation.copy(r); o.scale.copy(s); if(m)o.material=m; } }); }
  CARD_UNDO.push(()=>{ for(const [T,m] of PK.extra){ T.remove(m); m.geometry.dispose(); m.material.dispose(); } PK.extra=[]; undo.forEach(f=>f()); });
  PAIR[scene].pose(a,b); return [0,0,320,240]; }
