"""v458b: the gate door is solid (opens away from the walker, waits for a cat in its way) and straw bales are solid; flatter stones."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[1] / 'whisker-meadow.html'
s = p.read_bytes().decode('utf-8')
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
# --- straw bale: right against the trunk, solid, only where there's room around it
rep("if(Math.random()<0.4&&free(x+1.1,z+0.4,0.3))grp.add(mesh(G.cyl,0xe9cf7a,{p:[x+0.9,0.2,z+0.3],s:[0.28,0.4,0.28],r:[Math.PI/2,0,0.4]})); }",
    "if(Math.random()<0.4){ const T=W.decoObst.pop(), a0=rand(0,6.28); for(let i=0;i<8;i++){ const a=a0+i*0.785, bx=x+Math.cos(a)*0.62, bz=z+Math.sin(a)*0.62; if(!inB(bx,bz,1.15)||inPond(bx,bz,1)||!free(bx,bz,0.95))continue; grp.add(mesh(G.cyl,0xe9cf7a,{p:[bx,0.26,bz],s:[0.28,0.4,0.28],r:[Math.PI/2,0,a]})); W.decoObst.push([bx,bz,0.33,'low',0.52]); W.trunkIts[W.trunkIts.length-1].bale=Math.atan2(bx-x,bz-z); break; } W.decoObst.push(T); } }")
rep("{p:[q.x,0.08,q.z],s:[rand(.2,.4),rand(.1,.2),rand(.2,.35)]})); }\n  for(let i=0;i<Math.round(k*0.7)", "{p:[q.x,0.02,q.z],s:[rand(.2,.4),rand(.05,.09),rand(.2,.35)]})); } /* flat enough to walk over */\n  for(let i=0;i<Math.round(k*0.7)")
# scratching a trunk: not from the bale's side
rep("/* bigger trees: from the open back side */", "/* bigger trees: from the open back side */ if(n.bale!=null&&Math.abs(angDiff(n.bale,Math.atan2(dx,dz)))<1.5){ const a=n.bale+(angDiff(n.bale,Math.atan2(dx,dz))<0?-1.7:1.7); dx=Math.sin(a); dz=Math.cos(a); }")
# --- the gate door
i = s.index("function gateTick(dt){"); j = s.index("function fence(c){")
s = s[:i] + r"""/* the door is solid: points along it, for a turn of phi */
const GATES=[{d:1,hold:0},{d:1,hold:0}];
function leafPts(X,phi){ const h=LV().half, ux=Math.cos(phi), uz=-Math.sin(phi); return [0.1,0.33,0.56,0.79,1.02].map(t=>[X-0.53+ux*t,-h+uz*t,0.05]); }
let leafT=-1, leafL=[];
function leafNow(){ const L=[]; if(gateHinge)L.push(...leafPts(0,gateHinge.rotation.y)); if(gate2Hinge)L.push(...leafPts(GATE2_X,gate2Hinge.rotation.y)); return L; }
function gateSwing(G,X,open,dt){ const h=LV().half, want=gateWant(X), N=W.cats.filter(c=>!(c.away>0)&&!c.carried&&c.g.visible&&c.g.position.y<0.6&&Math.abs(c.g.position.x-X)<2.4&&Math.abs(c.g.position.z+h)<2.4), deep=(P,phi)=>{ let m=-9; for(const q of leafPts(X,phi))for(const b of P)m=Math.max(m,b[2]+0.05-Math.hypot(q[0]-b[0],q[1]-b[1])); return m; };
  if(open<0.02&&want){ /* opens towards the side with room: away from whoever is walking up */
    const P=N.flatMap(c=>{ const w=c.state==='path'&&!c.gateWait?0.55:0, dx=X-c.g.position.x, dz=-h-c.g.position.z, d=Math.hypot(dx,dz)||1; return catCircles(c).flatMap(q=>w?[q,[q[0]+dx/d*w,q[1]+dz/d*w,q[2]]]:[q]); }).concat(people().map(m=>[m.g.position.x,m.g.position.z,0.22]));
    const sc=d=>Math.max(0,...[0.3,0.7,1.1,1.62].map(a=>deep(P,-d*a))); G.d=sc(1)<=sc(-1)+0.02?1:-1; }
  const next=clamp(open+(want?dt*2.4:-dt*1.3),0,1); if(next===open)return open;
  const cc=N.map(c=>[c,catCircles(c)]), P=cc.flatMap(q=>q[1]), d1=deep(P,G.d*swingY(next));
  if(d1>0.02&&d1>deep(P,G.d*swingY(open))&&G.hold<2.5){ G.hold+=dt; /* a cat in the way: the door waits, and the cat strolls off */
    if(G.hold>0.25)for(const [c,q] of cc)if(!passing(c)&&c.state!=='path'&&!c.pinP&&!(c.petT>0)&&!(c.hopT>0)&&!c.landTo&&!((c.yieldT||0)>W.time)&&['idle','walk','groom','watch','sleep','flop','itch'].includes(c.state)&&deep(q,G.d*swingY(next))>0){ const r=clearSpot(c,clampX(X+(c.g.position.x<X?-1.6:1.6),0.6),-h+1.8); c.yieldT=W.time+1.6; goTo(c,r.x,r.z,null); }
    return open; }
  if(d1<0)G.hold=Math.max(0,G.hold-dt); return next; }
function gateTick(dt){ if(!gateHinge)return;
  const was=gateOpen; gateOpen=gateSwing(GATES[0],0,gateOpen,dt); if(was<0.02&&gateOpen>=0.02)Snd.pop&&Snd.pop(); gateHinge.rotation.y=GATES[0].d*swingY(gateOpen);
  if(gate2Hinge){ const was2=gate2Open; gate2Open=gateSwing(GATES[1],GATE2_X,gate2Open,dt); if(was2<0.02&&gate2Open>=0.02)Snd.pop&&Snd.pop(); gate2Hinge.rotation.y=GATES[1].d*swingY(gate2Open); } }
""" + s[j:]
rep("let leafT=-1, leafL=[];\n", "")
# solid for every cat, also one on its way through
rep("      if(passing(c)&&!inB(hp0.x,hp0.z,0.1))continue;\n", "      if(LEAF.length&&hp0.z<-LV().half+2.2&&!(c.hopT>0))for(const q of LEAF)spinePush(c,q[0],q[1],q[2]);\n      if(passing(c)&&!inB(hp0.x,hp0.z,0.1))continue;\n")
rep("let busy=true; solO=helpers.length?navObst():null;", "const LEAF=leafNow(); let busy=true; solO=helpers.length?navObst():null;")
rep("  if(!passing(c)&&!(c.hopT>0)){ const F=bnd(); for(const b of B)", "  if(z<-LV().half+2.2&&!(c.hopT>0))for(const q of leafNow())put(q[0],q[1],q[2]);\n  if(!passing(c)&&!(c.hopT>0)){ const F=bnd(); for(const b of B)")
# planned around, and nobody settles where the open door stands
rep("  for(const [x,z,r] of ponds().concat(W.decoObst||[]))L.push([x,z,r]); return L; }", "  for(const X of gate2Hinge?[0,GATE2_X]:[0])for(const t of [0.35,0.7,1.0])L.push([X-0.56,-LV().half+t,0.05]); /* the open door */\n  for(const [x,z,r] of ponds().concat(W.decoObst||[]))L.push([x,z,r]); return L; }")
p.write_bytes(s.encode('utf-8'))
