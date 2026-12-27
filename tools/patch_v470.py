# runaways: never hide where a building, haystack, rock or bush covers them from the camera
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read().replace('\r\n','\n')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("function runaway(c){ const h=LV().half,","""/* a hiding place near (x0,z0) where the cat, and the small circle it walks there, stays in view: not behind or inside a building, haystack, rock or bush. Trees don't count, they fade. */
const HR=new THREE.Raycaster();
function openSpot(x0,z0){ if(!decorGroup)return [x0,z0]; decorGroup.updateMatrixWorld(true); const h=LV().half, B=bnd(), M=[], T=[], v=new V3(), bx=new THREE.Box3(); 
  decorGroup.traverse(o=>{ if(!o.isMesh||o.isInstancedMesh||!o.visible)return; const g=o.geometry; if(!g.boundingSphere)g.computeBoundingSphere(); const r=g.boundingSphere.radius*o.matrixWorld.getMaxScaleOnAxis(); v.setFromMatrixPosition(o.matrixWorld);
    if(Math.hypot(v.x-x0,v.z-z0)>r+9||TREES.some(t=>t===o.parent))return; if(bx.setFromObject(o).max.y>0.25)M.push(o); });
  for(const t of TREES){ v.setFromMatrixPosition(t.matrixWorld); if(Math.hypot(v.x-x0,v.z-z0)<8)T.push([v.x,v.z,0.18*t.scale.x+0.3]); }
  const D=[[CAM_TH0,3],[cam.theta,3],[CAM_TH0-0.45,1],[CAM_TH0+0.45,1]].map(([t,w])=>[new V3(Math.sin(0.98)*Math.sin(t),Math.cos(0.98),Math.sin(0.98)*Math.cos(t)),w]), down=new V3(0,-1,0), P=[[0,0],[0.9,0],[-0.9,0],[0,0.9],[0,-0.9],[0.64,0.64],[-0.64,0.64],[0.64,-0.64],[-0.64,-0.64]];
  const hit=(x,y,z,d,far)=>{ HR.set(v.set(x,y,z),d); HR.far=far; return HR.intersectObjects(M,false).length>0; };
  const cost=(x,z)=>{ let k=0; for(const [a,b] of P){ const X=x+a, Z=z+b; if(hit(X,6,Z,down,5.85)||T.some(q=>Math.hypot(X-q[0],Z-q[1])<q[2]))k+=6; for(const [d,w] of D)if(hit(X,0.45,Z,d,14))k+=w; else if(hit(X,0.2,Z,d,14))k+=w*0.5; } return k; };
  let best=null, bk=1e9; for(let r=0;r<=5;r+=0.6){ const n=r?Math.ceil(r*4):1; for(let i=0;i<n;i++){ const a=i/n*6.283, x=x0+Math.cos(a)*r, z=z0+Math.sin(a)*r;
      if(r&&(inB(x,z,-1.7)||Math.abs(z+h+9.5)<2.3||Math.abs(x)<5.5&&z<-h&&z>-h-8||Math.hypot(x-(B.x1+4.2),z-h*0.3)<3.2||outPondD(x,z)<OP_R+1.2))continue;
      const k=cost(x,z)+r*0.4; if(k<bk){ bk=k; best=[x,z]; } } if(bk<=r*0.4+0.3)break; }
  return best; }
function runaway(c){ const h=LV().half,""")
rep("pts.push(new V3(sp.q.p[0],0,sp.q.p[1]));","{ const o=openSpot(sp.q.p[0],sp.q.p[1]); pts.push(new V3(o[0],0,o[1])); }")
rep("window.__wm={PEEKS,","window.__wm={openSpot,PEEKS,")
open(p,'w',encoding='utf-8',newline='').write(s)
