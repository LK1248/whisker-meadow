# v462b: rain is equally thick near and far: each drop is placed on a random line of sight
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("const RN=2600,","const RN=1700,")
rep("const RAIN_V=new THREE.Vector3(); let rainN=0;","const RAIN_V=new THREE.Vector3();")
rep("function seedRain(){ const [x0,x1,z0,z1]=rainBox(); for(let i=0;i<RN;i++){ const x=rand(x0,x1),y=rand(0,14),z=rand(z0,z1); rainPos.set([x,y,z,x,y+0.35,z],i*6); }",
"""/* somewhere on a random line of sight, so it looks equally thick near and far */
function rainSpot(o){ const c=camera.position, v=RAIN_V.set(rand(-1.05,1.05),rand(-1.1,1.05),0.5).unproject(camera).sub(c), L=Math.hypot(v.x,v.z)||1e-6, y=rand(0,Math.min(14,c.y*0.8)), k=Math.min(v.y<-1e-4?(c.y-y)/-v.y:1e9,rand(40,95)/L); rainPos[o]=rainPos[o+3]=c.x+v.x*k; rainPos[o+2]=rainPos[o+5]=c.z+v.z*k; }
function seedRain(){ camera.updateMatrixWorld(); for(let i=0;i<RN;i++){ const o=i*6; rainSpot(o); rainPos[o+1]=rand(0,14); rainPos[o+4]=rainPos[o+1]+0.35; }""")
rep(" rainN=Math.round(clamp((x1-x0)*(z1-z0)*0.9,600,RN)); rainGeo.setDrawRange(0,rainN*2); /* about as thick as before, close up or far out */","")
rep("{ rainPos[o]=rainPos[o+3]=rand(x0,x1); rainPos[o+2]=rainPos[o+5]=rand(z0,z1); } }","rainSpot(o); }")
open(p,'w',encoding='utf-8',newline='').write(s)
