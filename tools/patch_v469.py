# rain: each drop has its own place on the screen instead of in the world, so it stays evenly thick at any zoom
import re
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read().replace('\r\n','\n')
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
cut("/* the patch of world the camera can see, up to the height","const rainbow=new THREE.Group();","""/* every drop has its own spot on the screen (u across, w up, f how near), so the rain is evenly thick wherever the camera is and however fast it zooms.
   Everything that moves a drop (falling, panning) is the same all over the screen, and a drop that leaves one side comes back on the other. */
const RAINU=new Float32Array(RN).map(()=>rand(-1.1,1.1)), RAINW=new Float32Array(RN).map(()=>rand(-1.6,1.1)), RAINF=new Float32Array(RN).map(()=>rand(0.4,1)), RAIN_T=new THREE.Vector3(), RAIN_NEAR=9;
rain.matrixAutoUpdate=false; rain.onBeforeRender=(r,s,c)=>{ rain.matrixWorld.copy(c.matrixWorld); }; /* the drops are placed relative to the camera */
function seedRain(){ RAIN_T.copy(cam.target); rainFall(0); }
function rainFall(dt){ camera.updateMatrixWorld(); const e=camera.matrixWorld.elements, q=camera.projectionMatrix.elements, px=q[0], py=q[5], D=Math.max(cam.dist,RAIN_NEAR), tx=cam.target.x-RAIN_T.x, ty=cam.target.y-RAIN_T.y, tz=cam.target.z-RAIN_T.z; RAIN_T.copy(cam.target);
  const mx=(tx*e[0]+ty*e[1]+tz*e[2])*px/cam.dist, my=(tx*e[4]+ty*e[5]+tz*e[6])*py/cam.dist, far=cam.dist*2, sh=items.filter(i=>i.kind==='shelter');
  for(let i=0;i<RN;i++){ const f=RAINF[i], o=i*6, len=0.35*py*e[5]/(D*f), H=2.2+len; let u=RAINU[i]-mx/f, w=RAINW[i]-my/f-14*dt*py*e[5]/(D*f);
    if(w<-1.1-len||w>1.1){ w=((w+1.1+len)%H+H)%H-1.1-len; if(dt>0)u=rand(-1.1,1.1); } if(u<-1.1||u>1.1)u=((u+1.1)%2.2+2.2)%2.2-1.1; RAINU[i]=u; RAINW[i]=w;
    const x=u/px, y=w/py, dy=e[1]*x+e[5]*y-e[9], d=Math.min(dy<-1e-4?camera.position.y*0.97/-dy:1e9,far)*f; let y2=(w+len)/py; /* never behind the ground */
    if(sh.length){ const X=e[12]+d*(e[0]*x+e[4]*y-e[8]), Z=e[14]+d*(e[2]*x+e[6]*y-e[10]), Y=e[13]+d*dy; if(Y<2)for(const k of sh)if(Math.abs(X-k.pos.x)<1.4&&Math.abs(Z-k.pos.z)<1.4){ y2=y; break; } } /* dry under a roof */
    rainPos[o]=rainPos[o+3]=x*d; rainPos[o+1]=y*d; rainPos[o+4]=y2*d; rainPos[o+2]=rainPos[o+5]=-d; }
  rainGeo.attributes.position.needsUpdate=true; }
""")
cut("  if(rain.visible){ const [x0,x1,z0,z1]=rainBox()","  if(rainbow.visible){ weather.bowT-=dt;","  if(rain.visible){ rainFall(dt); if(weather.k<0.02&&!weather.raining)rain.visible=false; }\n")
open(p,'w',encoding='utf-8',newline='').write(s)
s=open(p,encoding='utf-8',newline='').read().replace('const RAIN_V=new THREE.Vector3();\n',''); open(p,'w',encoding='utf-8',newline='').write(s)
