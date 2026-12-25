import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
# nudged back to the wrong side of the fence: through the gateway again, not across the fence
rep("      if(c.path.length>1&&c.pathEnd!=='hide'){ const p","""      if(c.pathEnd==='out'||c.pathEnd==='home'){ const p=c.g.position, h=LV().half, gx=gate2Hinge&&Math.abs(p.x-GATE2_X)<Math.abs(p.x)?GATE2_X:0, inn=p.z>-h-0.1&&inB(p.x,p.z,-0.2), away=Math.abs(p.x-gx)<2.5&&Math.abs(p.z+h)<1.5; if(away&&c.pathEnd==='out'&&inn&&wp.z<-h-1.5){ c.path.unshift(new V3(gx,0,-h-0.9)); break; } if(away&&c.pathEnd==='home'&&p.z<-h-0.3&&wp.z>-h+1.5){ c.path.unshift(new V3(gx,0,-h+0.7)); break; } }
      if(c.path.length>1&&c.pathEnd!=='hide'){ const p""")
# rolling over: where there's room for it
rep("if(st==='idle')c.sit=dur>2&&Math.random()<0.6;\n","""if(st==='idle')c.sit=dur>2&&Math.random()<0.6;
  if(st==='flop'&&!c.carried&&!passing(c)&&c.g.parent===scene&&!(c.hopT>0)&&!(c.trap>0)){ const p=c.g.position, sc=c.g.scale.x, h=Math.atan2(-(camera.position.z-p.z),camera.position.x-p.x), ok=(x,z)=>inB(x,z,0.98*sc)&&clearAt(c,x,z,h)&&clearAt(c,x,z); if(!ok(p.x,p.z)){ let q=null; for(let r=0.15;r<1.8&&!q;r+=0.15)for(let i=0,n=Math.round(8+r*7);i<n;i++){ const a=i/n*6.283, X=p.x+Math.cos(a)*r, Z=p.z+Math.sin(a)*r; if(ok(X,Z)){ q=new V3(X,0,Z); break; } } if(q){ c.landFrom=p.clone(); c.landLo=false; c.landHi=false; c.landTo=q; c.landK=0; c.landD=clamp(Math.hypot(q.x-p.x,q.z-p.z)*0.35,0.25,0.5); hop(c,0.12,c.landD+0.06); } } }
""")
# asleep in a bed: turned the way that keeps the head clear
rep("c.g.position.set(it.pos.x,0,it.pos.z); c.useItem=it; it.occupant=c; return; }\n  if(a==='scratch'","c.g.position.set(it.pos.x,0,it.pos.z); c.useItem=it; it.occupant=c; return; }\n  if(a==='scratch'",0)
i=s.index("  if(a==='bed'&&!it.occupant){"); j=s.index("it.occupant=c; return; }",i)
s=s[:j]+"it.occupant=c; { const h0=c.heading; let bh=h0, bd=9; for(let k=0;k<12;k++){ c.heading=h0+(k%2?1:-1)*Math.ceil(k/2)*0.55; const d=deepAt(c,it.pos.x,it.pos.z); if(d<bd-0.01){ bd=d; bh=c.heading; } if(d<0.01)break; } c.heading=bh; } return; }"+s[j+len("it.occupant=c; return; }"):]
# small things keep a cat's width from the fence, or as much of it as there's room for
rep("else if(kind==='tree')edge=1.45;","else if(kind==='tree')edge=1.45; else if(['bowl','bed','litter','post','spa'].includes(kind))edge=Math.max(edge,Math.min(solidR(kind)+0.76,LV().half*0.5));")
# boxed in: over the top if there's no way round
rep("function clearSpot(c,x,z,h=c.heading){","function clearSpot(c,x,z,h=c.heading,way=true){")
rep("&&lowCeil({x:X,z:Z}))return false; const dx","&&lowCeil({x:X,z:Z}))return false; if(!way)return true; const dx")
rep("const k=clearSpot(c,p.x,p.z); const d=","let k=clearSpot(c,p.x,p.z); if(Math.hypot(k.x-p.x,k.z-p.z)<0.05||Math.hypot(k.x-p.x,k.z-p.z)>3.2)k=clearSpot(c,p.x,p.z,c.heading,false); const d=")
# in the gateway with a stroller close by, the step can be taken back after all
rep("passing(c)&&Math.abs(c.g.position.z+LV().half)<1.3||","passing(c)&&Math.abs(c.g.position.z+LV().half)<1.3&&!W.cats.some(o=>o!==c&&!passing(o)&&!o.carried&&!(o.away>0)&&dist2(o.g.position,c.g.position)<1.2)||")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
