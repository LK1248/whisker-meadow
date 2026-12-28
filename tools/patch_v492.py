"""v492: helpers on a stool (or under an umbrella) keep clear of the toys hanging from treehouses and cat trees"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("function reachSpot(hp,c){","""const TOY_V=new THREE.Vector3();
function hangers(p,lift,top){ /* [x, z, half width] of the toys that hang low enough to touch somebody standing this high */ const L=[]; for(const it of items)if(it.toys&&it.mesh&&dist2(it.pos,p)<5)for(const t of it.toys){ it.mesh.updateWorldMatrix(true,false); TOY_V.copy(t.pv.position); it.mesh.localToWorld(TOY_V); const r=t.big?0.36:0.12; if(TOY_V.y-t.len-r-0.1<lift+top&&TOY_V.y>lift)L.push([TOY_V.x,TOY_V.z,r]); } return L; }
function liftFor(c){ const L=c.g.position.y+0.42*c.g.scale.y-1.38; return L>0.12?Math.min(1.25,L):0; }
function reachSpot(hp,c){""")
rep("p=hp.g.position, O=navObst(); let best=null, bv=1e9;\n  for(let R=0.46;","p=hp.g.position, O=navObst(), HG=hangers({x:hx,z:hz},liftFor(c),1.74); let best=null, bv=1e9;\n  for(let R=0.46;")
rep("    const v=R*6+Math.abs(angDiff(a,c.heading))*0.5+Math.hypot(x-p.x,z-p.z)*0.25; if(v<bv)","    let hv=0; for(const q of HG){ const d=Math.hypot(q[0]-x,q[1]-z)-q[2]; if(d<0.42)hv=99; else hv+=Math.max(0,0.8-d)*3; } if(hv>=99)continue; /* no ball in the face */\n    const v=hv+R*6+Math.abs(angDiff(a,c.heading))*0.5+Math.hypot(x-p.x,z-p.z)*0.25; if(v<bv)")
rep("const hy=c.g.position.y+0.42*c.g.scale.y, L=hy-1.38; hp.lift=L>0.12?Math.min(1.25,L):0; hp.state='reach';","hp.lift=liftFor(c); hp.state='reach';")
rep("if(W.time<c.swatAt||c.petT>0||","if(W.time<c.swatAt||c.petT>0||W.time-(c.helpU??-99)<0.6||")
rep("  const ok=(x,z)=>inB(x,z,0.8)&&","  const HG=hangers(p,0,2.15).concat(...S.map(i=>hangers(i.pos,0,2.15))), ok=(x,z)=>!HG.some(q=>Math.hypot(q[0]-x,q[1]-z)<q[2]+0.85)&&inB(x,z,0.8)&&")
rep("window.__wm={","window.__wm={hangers,reachSpot,liftFor,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
