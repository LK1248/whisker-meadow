# v396: Adoption Day decor worth $1000: road billboard, floating balloon banners, bunting + balloons around the fence, a big inflatable tube cat
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:70]); s=s.replace(a,b)
# bunting: optional flag scale
rep("""function bunting(grp,a,b,sag,n){""","""function bunting(grp,a,b,sag,n,k=1){""")
rep("""f.position.copy(p); f.rotation.y=yaw; grp.add(f); }""","""f.position.copy(p); f.rotation.y=yaw; f.scale.setScalar(k); grp.add(f); }""")
rep("""let adayBulbs=[];""","""let adayBulbs=[], adayAnims=[];""")
rep("""adayGlows=[]; adayLights=[]; adayBulbs=[]; if(!on)return;""","""adayGlows=[]; adayLights=[]; adayBulbs=[]; adayAnims=[]; if(!on)return;""")
rep("""  scene.add(adayG); }
function homeCredit""","""  adayMore(adayG,h); scene.add(adayG); }
function signTex(w,h,draw){ const cv=document.createElement('canvas'); cv.width=w; cv.height=h; draw(cv.getContext('2d'),w,h); const t=new THREE.CanvasTexture(cv); t.anisotropy=4; return t; }
function heartPath(x,cx,cy,r){ x.beginPath(); x.moveTo(cx,cy+r*0.9); x.bezierCurveTo(cx-r*1.6,cy-r*0.2,cx-r*0.7,cy-r*1.3,cx,cy-r*0.45); x.bezierCurveTo(cx+r*0.7,cy-r*1.3,cx+r*1.6,cy-r*0.2,cx,cy+r*0.9); x.fill(); }
function pawPath(x,cx,cy,r){ x.beginPath(); x.ellipse(cx,cy+r*0.35,r*0.62,r*0.5,0,0,Math.PI*2); x.fill(); for(const [dx,dy] of [[-0.62,-0.3],[-0.22,-0.68],[0.22,-0.68],[0.62,-0.3]]){ x.beginPath(); x.ellipse(cx+dx*r,cy+dy*r,r*0.2,r*0.25,0,0,Math.PI*2); x.fill(); } }
function billboardTex(){ return signTex(1024,400,(x,w,h)=>{ const g=x.createLinearGradient(0,0,0,h); g.addColorStop(0,'#fff9f0'); g.addColorStop(1,'#ffe3ec'); x.fillStyle=g; x.fillRect(0,0,w,h);
  x.fillStyle='#ff8fb1'; x.fillRect(0,0,w,30); x.fillRect(0,h-30,w,30); x.fillStyle='#ffd23f'; for(let i=0;i<w;i+=64){ x.beginPath(); x.arc(i+32,15,7,0,7); x.fill(); x.beginPath(); x.arc(i+32,h-15,7,0,7); x.fill(); }
  x.textAlign='center'; x.textBaseline='middle'; x.font='700 168px Fredoka, sans-serif'; x.lineJoin='round'; x.lineWidth=18; x.strokeStyle='#fff'; x.strokeText(T('Adoption Day'),w/2,170,940); x.fillStyle='#e2557f'; x.fillText(T('Adoption Day'),w/2,170,940);
  x.fillStyle='#e2557f'; heartPath(x,90,320,30); heartPath(x,w-90,320,30); x.fillStyle='#a5754a'; for(let i=0;i<5;i++)pawPath(x,250+i*131,318,30); }); }
function balloon(grp,x,y,z,col,sz=0.3){ const b=mesh(G.sphLo,new THREE.MeshLambertMaterial({color:col,emissive:col,emissiveIntensity:0.18}),{p:[x,y,z],s:[sz,sz*1.15,sz],cast:false}); grp.add(b); grp.add(mesh(G.cone,col,{p:[x,y-sz*1.18,z],s:[sz*0.18,sz*0.18,sz*0.18],r:[Math.PI,0,0],cast:false})); return b; }
const BAL_COLS=[0xff8fb1,0xffd23f,0x7fd1c2,0x9ab7ff,0xff6f61,0xc79bff];
function balloonBunch(grp,x,z,y0,n,seed){ const g=new THREE.Group(); g.position.set(x,0,z); grp.add(g); const tops=[];
  for(let i=0;i<n;i++){ const a=seed+i*2.4, r=i?0.32:0, bx=Math.cos(a)*r, bz=Math.sin(a)*r, by=y0+0.9+(i%3)*0.28; balloon(g,bx,by,bz,BAL_COLS[(seed*3+i)%BAL_COLS.length]); tops.push([bx,by-0.36,bz]); }
  for(const t of tops)g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([new V3(0,y0,0),new V3(...t)]),new THREE.LineBasicMaterial({color:0xffffff})));
  adayAnims.push(t=>{ g.rotation.z=0.05*Math.sin(t*1.3+seed); g.rotation.x=0.04*Math.sin(t*1.1+seed*2); }); return g; }
function tubeCat(grp,x,z){ const root=new THREE.Group(); root.position.set(x,0,z); grp.add(root);
  root.add(mesh(G.box,0x5e6b78,{p:[0,0.3,0],s:[1.3,0.6,1.3]})); root.add(mesh(G.cyl,0x2f3740,{p:[0,0.61,0],s:[0.55,0.04,0.55],cast:false})); for(const sx of [-1,1])root.add(mesh(G.box,0x47525e,{p:[sx*0.66,0.3,0],s:[0.04,0.4,0.9]}));
  const N=9, L=0.52, segs=[]; let par=root;
  for(let i=0;i<N;i++){ const sg=new THREE.Group(); sg.position.y=i?L:0.62; par.add(sg); const r=0.4-i*0.012; sg.add(mesh(G.cyl,i%2?0xf08a2c:0xf9b35c,{p:[0,L/2,0],s:[r,L*1.06,r]})); segs.push(sg); par=sg; }
  const hd=new THREE.Group(); hd.position.y=L+0.42; par.add(hd); const fur=0xf9b35c;
  hd.add(mesh(G.sph,fur,{s:[0.62,0.54,0.56]})); hd.add(mesh(G.sph,0xfff1df,{p:[0,-0.16,0.4],s:[0.3,0.2,0.2]}));
  for(const sx of [-1,1]){ hd.add(mesh(G.cone,fur,{p:[sx*0.36,0.5,0],s:[0.2,0.38,0.14],r:[0,0,-sx*0.35]})); hd.add(mesh(G.cone,0xff9fb8,{p:[sx*0.35,0.47,0.05],s:[0.11,0.24,0.06],r:[0,0,-sx*0.35]}));
    hd.add(mesh(G.sph,0x2b2320,{p:[sx*0.22,0.06,0.48],s:[0.085,0.12,0.06]})); hd.add(mesh(G.sph,0xffffff,{p:[sx*0.2,0.1,0.53],s:[0.03,0.035,0.02],cast:false}));
    for(const dy of [-0.04,0.04])hd.add(mesh(G.box,0x3d3532,{p:[sx*0.5,-0.14+dy,0.42],s:[0.36,0.012,0.012],r:[0,-sx*0.25,sx*dy*3],cast:false})); }
  hd.add(mesh(G.sph,0xff7a9a,{p:[0,-0.06,0.56],s:[0.07,0.05,0.04]}));
  const arms=[]; for(const sx of [-1,1]){ const sh=new THREE.Group(); sh.position.set(sx*0.36,L*0.6,0); segs[6].add(sh); let ap=sh; const as=[];
    for(let j=0;j<4;j++){ const a=new THREE.Group(); a.position.y=j?0.34:0; ap.add(a); a.add(mesh(G.cyl,j%2?0xf08a2c:0xf9b35c,{p:[0,0.17,0],s:[0.13,0.36,0.13]})); as.push(a); ap=a; }
    ap.add(mesh(G.sph,0xfff1df,{p:[0,0.4,0],s:[0.15,0.13,0.15]})); arms.push({sx,sh,as}); }
  const tail=new THREE.Group(); tail.position.set(0,L*0.3,-0.36); segs[1].add(tail); let tp=tail; const ts=[]; for(let j=0;j<4;j++){ const a=new THREE.Group(); a.position.y=j?0.3:0; tp.add(a); a.add(mesh(G.cyl,j%2?0xf08a2c:0xf9b35c,{p:[0,0.15,0],s:[0.09,0.32,0.09]})); ts.push(a); tp=a; }
  const S={p:1,next:4,ph:0,t:0};
  adayAnims.push((t,dt)=>{ S.next-=dt; if(S.ph===0&&S.next<=0){ S.ph=1; S.t=0; } /* air cut: it folds over, then the fan blows it back up */
    if(S.ph){ S.t+=dt; if(S.ph===1){ S.p=Math.max(0.15,1-S.t/0.7); if(S.t>1.1){ S.ph=2; S.t=0; } } else { S.p=Math.min(1,0.15+S.t/0.9); if(S.p>=1){ S.ph=0; S.next=4+Math.random()*5; } } }
    const c=1-S.p, side=Math.sin(t*0.7)>0?1:-1;
    segs.forEach((g,i)=>{ const w=0.06+0.04*i/N; g.rotation.z=w*Math.sin(t*3.1+i*0.75)+c*side*0.28*(i>1?1:0.3); g.rotation.x=0.05*Math.sin(t*2.3+i*0.9)+c*0.16*(i>2?1:0); g.scale.y=0.72+0.28*S.p; });
    for(const A of arms){ A.sh.rotation.z=A.sx*(-1.15+0.55*Math.sin(t*4.2+A.sx))*(0.4+0.6*S.p)-A.sx*c*0.8; A.as.forEach((a,j)=>{ a.rotation.z=A.sx*0.35*Math.sin(t*5+j*1.1+A.sx)*(1+c); a.rotation.x=0.2*Math.sin(t*3.3+j); }); }
    ts.forEach((a,j)=>{ a.rotation.x=-0.5+0.3*Math.sin(t*3+j*0.8); a.rotation.z=0.25*Math.sin(t*2.4+j); });
    hd.rotation.z=0.12*Math.sin(t*2.6); hd.rotation.x=c*0.5; });
  return root; }
function adayMore(grp,h){ const B=bnd(), rz=-h-9.5;
  /* billboard on the far side of the road */
  { const bb=new THREE.Group(); bb.position.set(2.6,0,rz-3.3); grp.add(bb);
    for(const sx of [-2.4,2.4])bb.add(mesh(G.cyl,0x7a5236,{p:[sx,1.8,-0.12],s:[0.12,3.6,0.12]})); bb.add(mesh(G.box,0x8a5a3b,{p:[0,0.9,-0.12],s:[4.9,0.1,0.1]}));
    bb.add(mesh(G.box,0xf3e7d3,{p:[0,3.95,0],s:[6.9,2.85,0.16]})); bb.add(mesh(G.box,0x7a5236,{p:[0,2.46,0.14],s:[6.6,0.1,0.32]}));
    const sg=new THREE.Mesh(new THREE.PlaneGeometry(6.6,2.58),new THREE.MeshBasicMaterial({map:billboardTex()})); sg.position.set(0,3.95,0.085); bb.add(sg);
    for(const sx of [-2.6,0,2.6]){ bb.add(mesh(G.cyl,0x3d3532,{p:[sx,2.62,0.38],s:[0.03,0.3,0.03],cast:false})); bb.add(mesh(G.sph,0xfff3c4,{p:[sx,2.8,0.42],s:[0.12,0.08,0.12],cast:false})); { const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:iconTexture('glowY'),transparent:true,depthWrite:false,opacity:0,blending:THREE.AdditiveBlending})); sp.position.set(sx,2.85,0.5); sp.scale.setScalar(1.4); bb.add(sp); adayGlows.push(sp); } }
    balloonBunch(bb,-3.4,0.1,3.6,5,1); balloonBunch(bb,3.4,0.1,3.6,5,4); const L=new THREE.PointLight(0xffe2b0,0,8,1.6); L.position.set(0,3.2,1.6); bb.add(L); adayLights.push(L); }
  /* the big inflatable tube cat, between the road and the meadow */
  tubeCat(grp,8.4,-h-6.4);
  /* bunting all around the fence, hung from tall poles with balloon bunches */
  const pts=[[B.x0,B.z0],[(B.x0+B.x1)/2,B.z0],[B.x1,B.z0],[B.x1,(B.z0+B.z1)/2],[B.x1,B.z1],[(B.x0+B.x1)/2,B.z1],[B.x0,B.z1],[B.x0,(B.z0+B.z1)/2]].map(([x,z])=>[x+(x===B.x0?-0.35:x===B.x1?0.35:0),z+(z===B.z0?-0.35:z===B.z1?0.35:0)]);
  pts.forEach(([x,z],i)=>{ if(i===1)return; /* the gate side's middle has the arch */ grp.add(mesh(G.cyl,0xffffff,{p:[x,1.3,z],s:[0.06,2.6,0.06]})); grp.add(mesh(G.sph,0xff8fb1,{p:[x,2.64,z],s:[0.1,0.1,0.1]})); balloonBunch(grp,x,z,2.5,4,i*1.7); });
  for(let i=0;i<pts.length;i++){ if(i===0||i===1)continue; /* the gate side already has its own bunting */ const a=pts[i], b=pts[(i+1)%pts.length], len=Math.hypot(b[0]-a[0],b[1]-a[1]); bunting(grp,new V3(a[0],2.5,a[1]),new V3(b[0],2.5,b[1]),Math.min(0.9,len*0.05),Math.max(8,Math.round(len*1.3)),1.7); }
  /* floating banners, held up by balloons, drifting over the fence line */
  const fl=[[B.x0+(B.x1-B.x0)*0.25,B.z0-0.8],[B.x0+(B.x1-B.x0)*0.75,B.z0-0.8],[B.x0-1.2,(B.z0+B.z1)/2],[B.x1+1.2,(B.z0+B.z1)/2]];
  fl.forEach(([x,z],i)=>{ const g=new THREE.Group(); g.position.set(x,0,z); if(i===2)g.rotation.y=0.5; if(i===3)g.rotation.y=-0.5; grp.add(g); const k=new THREE.Group(); g.add(k);
    const bn=new THREE.Mesh(new THREE.PlaneGeometry(2.7,0.97),new THREE.MeshBasicMaterial({map:adayBanner(),transparent:true,side:THREE.DoubleSide})); bn.position.y=4.1; k.add(bn);
    k.add(mesh(G.cyl,0xd9c3a3,{p:[0,4.62,0],s:[0.025,2.8,0.025],r:[0,0,Math.PI/2],cast:false}));
    for(const sx of [-1.25,1.25]){ k.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([new V3(sx,4.62,0),new V3(sx*0.55,5.4,0)]),new THREE.LineBasicMaterial({color:0xffffff}))); }
    for(let j=0;j<7;j++)balloon(k,(j-3)*0.28,5.55+(j%2)*0.32+(j===3?0.3:0),(j%3-1)*0.15,BAL_COLS[(i+j)%BAL_COLS.length],0.32);
    const base=0; adayAnims.push(t=>{ k.position.y=base+0.28*Math.sin(t*0.8+i*1.9); k.rotation.y=0.18*Math.sin(t*0.45+i); k.rotation.z=0.04*Math.sin(t*1.1+i); }); });
  /* extra: balloon arches at the gate posts, and a stack of balloons at the cottage corners */
  for(const sx of [-1.1,1.1])balloonBunch(grp,sx,-h-0.3,1.4,6,sx>0?3:7);
  for(const sx of [-2,2])balloonBunch(grp,sx,-h-3.4,1.8,5,sx>0?2:5); }
function homeCredit""")
# animate the new decor
rep("""    B.sp.material.opacity=n*0.95*on; B.b.material.color.copy(B.col).multiplyScalar(0.55+0.45*Math.max(on,1-n)); } }""",
"""    B.sp.material.opacity=n*0.95*on; B.b.material.color.copy(B.col).multiplyScalar(0.55+0.45*Math.max(on,1-n)); }
  for(const f of adayAnims)f(tt,dt); }""")
io.open(p,'w',encoding='utf-8').write(s); print('ok')
