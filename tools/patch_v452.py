import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:80]); s=s.replace(o,n)
rep("function rIn(m=0){","""// the decorative pond outside the east fence: an oval, treated as a circle of radius OP_R once z is stretched by OP_K
const OP_R=2.1, OP_K=1.3, OP_WALK=2.5;
function outPond(){ return {x:bnd().x1+4.2,z:LV().half*0.3}; }
function outPondD(x,z){ const o=outPond(); return Math.hypot(x-o.x,(z-o.z)*OP_K); }
function outShore(p){ const o=outPond(), u=p.x-o.x, v=(p.z-o.z)*OP_K, d=Math.hypot(u,v); if(d<OP_WALK){ const k=OP_WALK/(d||1); p.x=o.x+(d?u*k:OP_WALK); p.z=o.z+v*k/OP_K; } return p; }
/* a walk outside the fence goes round the pond, never over it */
function pondDetour(from,pts){ const o=outPond(), S=v=>[v.x-o.x,(v.z-o.z)*OP_K], T=(a,r)=>new V3(o.x+Math.cos(a)*r,0,o.z+Math.sin(a)*r/OP_K), ST=Math.PI/6, RA=OP_WALK/Math.cos(ST/2)+0.02;
  const clear=(a,b)=>{ const [ax,ay]=S(a),[bx,by]=S(b), dx=bx-ax, dy=by-ay, t=clamp(-(ax*dx+ay*dy)/(dx*dx+dy*dy||1e-6),0,1); return Math.hypot(ax+dx*t,ay+dy*t)>=OP_WALK-0.01; };
  const out=[]; let a=new V3(from.x,0,from.z);
  for(const q of pts){ const b=outShore(q.clone()); if(!clear(a,b)){ const [ax,ay]=S(a),[bx,by]=S(b), t0=Math.atan2(ay,ax), D=angDiff(t0,Math.atan2(by,bx)), n=Math.max(1,Math.ceil(Math.abs(D)/ST)), L=[a]; for(let i=0;i<=n;i++)L.push(T(t0+D*i/n,RA)); L.push(b);
      let i=0; while(i<L.length-1){ let j=L.length-1; while(j>i+1&&!clear(L[i],L[j]))j--; if(j<L.length-1)out.push(L[j]); i=j; } }
    out.push(b); a=b; }
  return out; }
function rIn(m=0){""")
rep("function walkPath(c,pts,end,sp){ c.path=pts;","function walkPath(c,pts,end,sp){ c.path=pondDetour(c.g.position,pts);")
rep("p:[X1+5.8,h*0.3+0.6]","p:[X1+7.6,h*0.3+0.6]")
# picked up outside and let go over the water: it lands on the bank
assert s.count("c.outside=true; if(c.wildMeow!=null){")==2
s=s.replace("c.outside=true; if(c.wildMeow!=null){","c.outside=true; outShore(c.g.position); if(c.wildMeow!=null){")
# trees, bushes, rocks and flowers stay out of it
rep("if(Math.abs(z-(-h-9.5))<2)continue;\n    const t=treeMesh","if(Math.abs(z-(-h-9.5))<2||outPondD(x,z)<OP_R+0.8)continue;\n    const t=treeMesh")
rep("if(Math.abs(z-(-h-9.5))<1.8)continue; decorGroup.add(mesh(G.sphLo","if(Math.abs(z-(-h-9.5))<1.8||outPondD(x,z)<OP_R+1.1)continue; decorGroup.add(mesh(G.sphLo")
rep("const q=outPt(rand(1.6,6)); grp.add","const q=outPt(rand(1.6,6)); if(outPondD(q.x,q.z)<OP_R+0.3)continue; grp.add")
rep("if(Math.abs(z-(-h-9.5))<1.4)continue;\n    IN2","if(Math.abs(z-(-h-9.5))<1.4||outPondD(x,z)<OP_R+0.2)continue;\n    IN2")
rep("window.__wm={","window.__wm={outPond,outPondD,outShore,pondDetour,runaway,comeHome,outsideHome,dropCat,")
io.open(P,'w',encoding='utf-8').write(s); print('ok')
