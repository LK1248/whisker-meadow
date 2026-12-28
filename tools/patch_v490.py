"""v490: helpers wait out the rain under an umbrella, beside a gazebo if one is near"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("function updateHelper(hp,dt,t){\n","""/* ---- rain: out comes an umbrella, over to a gazebo if one is near, and there they stand until it's dry ---- */
const UMB_C=[[0xff8fa8,0xfff4e6],[0x6cc5c0,0xfff4e6],[0xffcf4a,0xfff4e6],[0xb79cff,0xfff4e6]], UMB_TOP=[-0.17,1.08,-0.33]; let umbN=0; /* the tip of the pole, seen from the hand */
function umbMesh(){ const g=new THREE.Group(), C=UMB_C[umbN++%UMB_C.length].map(c=>new THREE.Color(c)), q=new THREE.SphereGeometry(1,24,6,0,Math.PI*2,0,1).toNonIndexed(), P=q.attributes.position, col=new Float32Array(P.count*3);
  for(let i=0;i<P.count;i+=3){ const x=(P.getX(i)+P.getX(i+1)+P.getX(i+2)), z=(P.getZ(i)+P.getZ(i+1)+P.getZ(i+2)), k=Math.floor((Math.atan2(z,x)+Math.PI)/(Math.PI/4))%2; for(let j=0;j<3;j++)C[k].toArray(col,(i+j)*3); } q.setAttribute('color',new THREE.BufferAttribute(col,3)); q.translate(0,-1,0); q.scale(0.78,0.62,0.78);
  const len=Math.hypot(...UMB_TOP); g.quaternion.setFromUnitVectors(new V3(0,1,0),new V3(...UMB_TOP).normalize()); g.add(mesh(G.cyl,0x8a6242,{p:[0,len/2-0.04,0],s:[0.016,len+0.08,0.016]})); g.add(mesh(G.cyl,0xc8553d,{p:[0,-0.06,0],s:[0.028,0.14,0.028]})); g.add(mesh(G.sph,0x8a6242,{p:[0,len+0.03,0],s:[0.024,0.04,0.024]}));
  const top=new THREE.Mesh(q,new THREE.MeshToonMaterial({vertexColors:true,gradientMap:gradTex,side:THREE.DoubleSide})); top.position.y=len; top.castShadow=true; g.add(top); g.top=top; g.visible=false; return g; }
function rainSpot(hp){ /* beside the nearest gazebo, clear of its roof and of everything else; null: right here */ const p=hp.g.position, O=navObst().concat(W.decoObst||[]), S=items.filter(i=>i.kind==='shelter'), h=LV().half; let best=null, bv=1e9;
  const ok=(x,z)=>inB(x,z,0.8)&&z>-h+1.8&&!inPond(x,z,0.4)&&!O.some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2]+0.5)&&!S.some(i=>Math.abs(i.pos.x-x)<1.95&&Math.abs(i.pos.z-z)<1.95)&&!helpers.some(o=>o!==hp&&(dist2(o.g.position,{x,z})<1.4||o.task&&o.task.kind==='rain'&&dist2(o.target,{x,z})<1.4));
  for(const i of S){ if(dist2(i.pos,p)>10)continue; for(let k=0;k<16;k++)for(const R of [2.1,2.4,2.8]){ const a=k*Math.PI/8, x=i.pos.x+Math.sin(a)*R, z=i.pos.z+Math.cos(a)*R, v=Math.hypot(x-p.x,z-p.z)+R+Math.max(0,0.2-Math.cos(a-0.55))*4 /* rather not behind it */; if(v<bv&&ok(x,z)){ bv=v; best={x,z}; } } }
  if(!best&&!ok(p.x,p.z))for(let k=0;k<12;k++)for(const R of [0.8,1.5,2.4,3.2]){ const x=p.x+Math.sin(k*0.524)*R, z=p.z+Math.cos(k*0.524)*R; if(R<bv&&ok(x,z)){ bv=R; best={x,z}; } } /* not in the gateway or under a tree */
  return best; }
function helperRain(hp,dt){ const on=weather.raining&&!W.unpaid, st=hp.state; if(on!==!!hp.wasRain){ hp.wasRain=on; hp.rainD=rand(0.4,1.6); } hp.rainD=Math.max(0,(hp.rainD||0)-dt); const go=on?hp.rainD<=0:hp.rainD>0&&!!hp.inRain;
  if(on&&go&&!hp.inRain){ if(st==='kneel')hp.t=Math.min(hp.t,1); /* finishes what it's doing */ else if(st==='idle'||st==='walk'||st==='reach'){ if(!hp.rubBy){ helperDrop(hp); hp.inRain=true; hp.umbH=0.55+rand(-0.5,0.5); const q=rainSpot(hp); if(q){ hp.target.set(q.x,0,q.z); hp.task={kind:'rain'}; hp.state='walk'; hp.t=15; } else hp.state='rain'; } } }
  if(hp.inRain&&!go){ if(hp.task&&hp.task.kind==='rain'){ hp.task=null; hp.route=null; hp.state='rain'; } if(!(hp.umbA>0)){ hp.inRain=false; if(hp.state==='rain'){ hp.state='idle'; hp.t=rand(0.2,0.8); } } }
  if(hp.state==='rain'){ hp.speed=lerp(hp.speed,0,Math.min(1,dt*6)); hp.heading=angLerp(hp.heading,hp.umbH||0.55,Math.min(1,dt*2.5)); }
  const up=hp.inRain&&go; hp.umbO=clamp((hp.umbO||0)+(up&&hp.umbA>=1?dt/0.5:-dt/0.6),0,1); hp.umbA=clamp((hp.umbA||0)+(up||hp.umbO>0?dt/0.55:-dt/0.55),0,1); }
function helperUmb(hp,t){ /* arm up, then it opens; closes first, then goes away */ const a=hp.umbA||0; if(!(a>0)){ if(hp.umb)hp.umb.visible=false; return; } const u=hp.umb||(hp.umb=umbMesh()); if(!u.parent)hp.hips.add(u); const e=a*a*(3-2*a), o=hp.umbO, k=o<=0?0:o>=1?1:o*o*(3-2*o)+Math.sin(o*Math.PI)*0.12, A=hp.arms[0], th=lerp(A.rotation.x,-1.1+Math.sin(t*1.3)*0.02,e); A.rotation.x=th; A.rotation.z=0;
  hp.arms[1].rotation.x=lerp(hp.arms[1].rotation.x,hp.arms[1].rotation.x*0.4,e); u.visible=true; u.position.set(0.27,0.55-0.46*Math.cos(th),-0.46*Math.sin(th)); u.scale.setScalar(clamp(a*2.2,0.01,1)); u.top.scale.set(lerp(0.12,1,k),lerp(1.9,1,k),lerp(0.12,1,k)); hp.g.rotation.z=0; }
function updateHelper(hp,dt,t){ helperRain(hp,dt); updateHelper0(hp,dt,t); helperUmb(hp,t); }
function updateHelper0(hp,dt,t){
""")
rep("  const tk=hp.task;\n  if(tk&&Math.hypot(hp.target.x","  const tk=hp.task; if(tk&&tk.kind==='rain'){ hp.task=null; hp.state='rain'; return; } /* here will do */\n  if(tk&&Math.hypot(hp.target.x")
rep("if(helpers.length&&c.age>0.3&&s.aff>35&&","if(helpers.length&&!weather.raining&&c.age>0.3&&s.aff>35&&")
rep("window.__wm={","window.__wm={rainSpot,umbMesh,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
