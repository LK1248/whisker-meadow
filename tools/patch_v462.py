# v462: rain falls everywhere in view, not only over the meadow
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("const RN=700,","const RN=2600,")
rep("function seedRain(){ const R=ext()+6; for(let i=0;i<RN;i++){ const x=rand(-R,R),y=rand(0,14),z=rand(-R,R); rainPos.set([x,y,z,x,y+0.35,z],i*6); }",
"""/* the patch of world the camera can see, up to the height the drops start from: [x0,x1,z0,z1] */
const RAIN_V=new THREE.Vector3(); let rainN=0;
function rainBox(){ const c=camera.position, b=[c.x,c.x,c.z,c.z], add=(x,z)=>{ b[0]=Math.min(b[0],x); b[1]=Math.max(b[1],x); b[2]=Math.min(b[2],z); b[3]=Math.max(b[3],z); }; let first=true;
  camera.updateMatrixWorld(); for(const sx of [-1,1])for(const sy of [-1,1]){ const v=RAIN_V.set(sx,sy,0.5).unproject(camera).sub(c), L=Math.hypot(v.x,v.z)||1e-6;
    for(const y of [0,14]){ let k=c.y>y?(v.y<-1e-4?(c.y-y)/-v.y:1e9):0; k=Math.min(k,95/L); const x=c.x+v.x*k, z=c.z+v.z*k; if(first){ b[0]=b[1]=x; b[2]=b[3]=z; first=false; } else add(x,z); } }
  b[0]-=1; b[1]+=1; b[2]-=1; b[3]+=1; return b; }
function seedRain(){ const [x0,x1,z0,z1]=rainBox(); for(let i=0;i<RN;i++){ const x=rand(x0,x1),y=rand(0,14),z=rand(z0,z1); rainPos.set([x,y,z,x,y+0.35,z],i*6); }""")
rep("if(rain.visible){ for(let i=0;i<RN;i++){ const o=i*6; rainPos[o+1]-=14*dt; rainPos[o+4]-=14*dt; if(rainPos[o+1]<0){ rainPos[o+1]+=14; rainPos[o+4]+=14; } }",
"""if(rain.visible){ const [x0,x1,z0,z1]=rainBox(); rainN=Math.round(clamp((x1-x0)*(z1-z0)*0.9,600,RN)); rainGeo.setDrawRange(0,rainN*2); /* about as thick as before, close up or far out */
    for(let i=0;i<RN;i++){ const o=i*6; rainPos[o+1]-=14*dt; rainPos[o+4]-=14*dt; const low=rainPos[o+1]<0; if(low){ rainPos[o+1]+=14; rainPos[o+4]+=14; }
      if(low||rainPos[o]<x0||rainPos[o]>x1||rainPos[o+2]<z0||rainPos[o+2]>z1){ rainPos[o]=rainPos[o+3]=rand(x0,x1); rainPos[o+2]=rainPos[o+5]=rand(z0,z1); } } /* lands somewhere else each time, and follows the camera */""")
open(p,'w',encoding='utf-8',newline='').write(s)
