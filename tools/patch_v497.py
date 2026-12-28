"""v497: happy runaways explore outside instead of staying in one place"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("function openSpot(x0,z0){ if(!decorGroup)return [x0,z0];","function openSpot(x0,z0,roam){ if(!decorGroup)return roam?null:[x0,z0];")
rep("  const cost=(x,z)=>{ let k=0; for(const [a,b] of P){","""  if(roam){ /* for a cat out exploring: places in plain view nearby, and whether the way between two of them is free */
    const free=(x,z)=>!(inB(x,z,-1.3)||Math.abs(z+h+9.5)<2.6||Math.abs(x)<4&&z<-h&&z>-h-8||Math.hypot(x-(B.x1+4.2),z-h*0.3)<3.2||outPondD(x,z)<OP_R+0.9||T.some(q=>Math.hypot(x-q[0],z-q[1])<q[2]+0.2));
    const solid=(x,z)=>[[0,0],[0.35,0],[-0.35,0],[0,0.35],[0,-0.35]].some(([a,b])=>hit(x+a,6,z+b,down,5.85)), pts=[];
    for(let r=0;r<=7;r+=1.4){ const n=r?Math.ceil(r*2.2):1; for(let i=0;i<n;i++){ const a=(i+r*0.3)/n*6.283, x=x0+Math.cos(a)*r, z=z0+Math.sin(a)*r; if(free(x,z)&&!solid(x,z)&&!D.slice(0,2).some(([d])=>hit(x,0.4,z,d,14)))pts.push([x,z]); } }
    return {pts,clear:(ax,az,bx,bz)=>{ const n=Math.ceil(Math.hypot(bx-ax,bz-az)/0.35); for(let i=1;i<=n;i++){ const x=ax+(bx-ax)*i/n, z=az+(bz-az)*i/n; if(!free(x,z)||solid(x,z))return false; } return true; }}; }
  const cost=(x,z)=>{ let k=0; for(const [a,b] of P){""")
rep("function runaway(c){","""/* a happy one is out exploring: strolls about, stops to sniff and look, now and then a little dash */
function roamTick(c,dt){ const p=c.g.position; if(!c.hideC){ c.hideC=p.clone(); c.roam=Object.assign({t:rand(0.6,1.4),go:false,act:'look',last:null},openSpot(p.x,p.z,true)||{pts:[]}); } const R=c.roam; R.t-=dt;
  if(R.go){ const near=moveToward(c,dt,R.dash?2.3:0.95,0.25); if(near||Math.hypot(c.target.x-p.x,c.target.z-p.z)<0.35||R.t<=0){ R.go=false; R.act=pick(['look','sniff','sniff','sit']); R.t=R.act==='sit'?rand(2.5,4.5):rand(1.3,2.8); if(R.dash&&!(c.hopT>0))hop(c,0.3*c.g.scale.x,0.42); R.dash=false; if(R.act==='sniff'&&Math.random()<0.4)showIcon(c,'sniff',1.4); } return; }
  c.speed=lerp(c.speed,0,Math.min(1,dt*6)); if(R.t>0)return;
  const L=R.pts.filter(q=>{ const d=Math.hypot(q[0]-p.x,q[1]-p.z); return d>1.6&&d<6&&!(R.last&&Math.hypot(q[0]-R.last[0],q[1]-R.last[1])<1.5); }); /* somewhere new, not straight back */
  for(let i=0;i<6&&L.length;i++){ const q=L.splice(Math.floor(Math.random()*L.length),1)[0]; if(!R.clear(p.x,p.z,q[0],q[1]))continue; R.last=[p.x,p.z]; c.target.set(q[0],0,q[1]); const d=Math.hypot(q[0]-p.x,q[1]-p.z); R.dash=d>2.5&&Math.random()<0.25; R.t=d/(R.dash?1.2:0.5)+3; R.go=true; return; }
  R.last=null; R.act='look'; R.t=rand(0.8,1.6); }
function runaway(c){""")
rep("    case 'hiding': { if(!c.hideC){","    case 'hiding': { if(c.runFun){ roamTick(c,dt); break; } if(!c.hideC){")
rep("  else if(st==='sleep'||st==='shelter'&&!moving||(st==='hiding'&&!moving)){","""  else if(st==='hiding'&&c.runFun&&!moving){ const a=c.roam?c.roam.act:'look'; coreY=0.45; legA=[0,0,0,0]; tailUp=1.0; swish=0.22; earOut=0; if(a==='sniff'){ hx=0.62+0.05*Math.sin(t*9); hy=Math.sin(t*1.7)*0.25; tailUp=0.8; coreY=0.42; } else { hy=Math.sin(t*1.15+c.id)*0.6; hx=-0.08; if(a==='sit'){ rx=-0.42; coreY=0.36; legA=[0.42,0.42,-1.1,-1.1]; hx=0.3; tailUp=0.2; swish=0.3; } } } /* out exploring */
  else if(st==='sleep'||st==='shelter'&&!moving||(st==='hiding'&&!moving)){""")
rep("if(c.state==='path'&&c.pathEnd==='hide'&&!inB(c.g.position.x,c.g.position.z,-0.3)){","if((c.state==='path'&&c.pathEnd==='hide'||c.state==='hiding'&&c.runFun)&&!inB(c.g.position.x,c.g.position.z,-0.3)){")
rep("scene.add(m); R.trail.push(m); R.lastPaw=p.clone(); }","scene.add(m); R.trail.push(m); if(c.state==='hiding'){ (R.roamP=R.roamP||[]).push(m); if(R.roamP.length>90){ const o=R.roamP.shift(); scene.remove(o); R.trail.splice(R.trail.indexOf(o),1); } } R.lastPaw=p.clone(); }")
rep("const k=Math.max(urgency,swell); R.meowT=","const k=c.runFun?Math.min(0.3,Math.max(urgency,swell)):Math.max(urgency,swell); /* having fun: no worried calling */ R.meowT=")
rep("if(L<0.9||c.state==='swim'||c.state==='path'){ c.way=null; return null; }","if(L<0.9||c.state==='swim'||c.state==='path'||c.state==='hiding'){ c.way=null; return null; }")
rep("window.__wm={","window.__wm={roamTick,openSpot,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
