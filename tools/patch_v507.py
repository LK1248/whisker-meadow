import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v507: runaways keep clear of the bushes (and everything else) outside the fence
rep("function outsideDecor(grp,h){ const BB=bnd()", r"""/* everything solid outside the fence, as circles [x, z, radius, 'big', height]: runaways walk round it and never lie down in it or behind it */
const OUTB=[]; let OUTO=[], OUTM=[]; /* bush lobes drawn in batches; all circles; stand-ins for the view check */
function outScan(){ const L=OUTB.map(b=>[b[0],b[1],Math.max(b[2],b[3])*0.97,'big',b[4]+b[5]]), bx=new THREE.Box3(), mt=new THREE.MeshBasicMaterial(); decorGroup.updateMatrixWorld(true);
  OUTM=OUTB.map(b=>{ const m=new THREE.Mesh(G.sphLo,mt); m.position.set(b[0],b[4],b[1]); m.scale.set(b[2],b[5],b[3]); m.updateMatrixWorld(true); return m; });
  decorGroup.traverse(o=>{ if(!o.isMesh||o.isInstancedMesh||TREES.includes(o.parent))return; bx.setFromObject(o); const w=bx.max.x-bx.min.x, d=bx.max.z-bx.min.z, x=(bx.max.x+bx.min.x)/2, z=(bx.max.z+bx.min.z)/2; if(bx.max.y<0.25||bx.min.y>0.6||Math.max(w,d)>12||inB(x,z,-0.6))return;
    const s=Math.max(0.06,Math.min(w,d)), l=Math.max(w,d), n=l>s*1.3?Math.min(14,Math.ceil(l/s)):1, r=(n>1?s:(w+d)/2)/2; for(let i=0;i<n;i++){ const k=n>1?-(l-s)/2+(l-s)*i/(n-1):0; L.push([x+(w>=d?k:0),z+(w>=d?0:k),r,'big',bx.max.y]); } });
  for(const t of TREES)if(t.parent===decorGroup&&!inB(t.position.x,t.position.z,-0.3))L.push([t.position.x,t.position.z,0.18*t.scale.x,'big',0]); OUTO=L; }
function outGap(x,z){ let m=9; for(const o of OUTO)m=Math.min(m,Math.hypot(o[0]-x,o[1]-z)-o[2]); return m; }
/* the nearest point outside with this much room around it */
function outFree(x,z,m){ if(outGap(x,z)>=m)return [x,z]; for(let r=0.15;r<3.2;r+=0.15)for(let i=0,n=Math.round(8+r*8);i<n;i++){ const a=i/n*6.283+r*2, X=x+Math.cos(a)*r, Z=z+Math.sin(a)*r; if(!inB(X,Z,-0.9)&&outPondD(X,Z)>OP_WALK&&outGap(X,Z)>=m)return [X,Z]; } return [x,z]; }
function outWalker(c){ return c.outside&&!c.leaving&&!c.gateWait&&!c.carried&&!(c.hopT>0)&&!((c.outNo||0)>W.time)&&(['hiding','reunion'].includes(c.state)||c.state==='path'&&['hide','home'].includes(c.pathEnd))&&!inB(c.g.position.x,c.g.position.z,-0.3); }
/* room to lie on its side (or sit up) facing the player here, with nothing in front of it */
function outLieOk(c,x,z,lie){ const s=c.g.scale.x, cx=camera.position.x-c.g.position.x, cz=camera.position.z-c.g.position.z, l=Math.hypot(cx,cz)||1, vx=cx/l, vz=cz/l, H=lie?1.3*s:0.25*s, tl=Math.min(2,l/Math.max(0.5,camera.position.y)); if(inB(x,z,-0.6-(lie?0.7*s:0))||outPondD(x,z)<OP_R+(lie?1.4:0.9))return false;
  return OUTO.every(o=>{ const rx=o[0]-x, rz=o[1]-z, a=Math.abs(rx*vz-rz*vx), b=rx*vx+rz*vz, e=Math.max(0,a-H); return Math.hypot(e,b)>o[2]+0.36*s&&!(o[4]>0.25&&e<o[2]&&b>0&&b<o[2]+Math.max(0,o[4]-0.15)*tl+0.2); }); }
function outSettle(c,lie){ const p=c.g.position; if(!c.outside||inB(p.x,p.z,-0.2)||outLieOk(c,p.x,p.z,lie))return; for(let r=0.2;r<5;r+=0.2)for(let i=0,n=Math.round(8+r*7);i<n;i++){ const a=i/n*6.283+r, X=p.x+Math.cos(a)*r, Z=p.z+Math.sin(a)*r; if(!outLieOk(c,X,Z,lie))continue; c.landFrom=p.clone(); c.landLo=false; c.landHi=r>0.8; c.landTo=new V3(X,0,Z); c.landK=0; c.landD=clamp(r*0.35,0.3,0.9); hop(c,r>0.8?0.45:0.14,c.landD+0.06); return; } }
function outsideDecor(grp,h){ OUTB.length=0; const BB=bnd()""")
rep("""IN3.put(G.sphLo,pick([0x6db657,0x7fc463,0x5fa84c]),b,[rand(-.3,.3),rand(.18,.3),rand(-.3,.3)],[rand(.3,.5),rand(.28,.4),rand(.3,.5)]);""",
"""{ const lp=[rand(-.3,.3),rand(.18,.3),rand(-.3,.3)], ls=[rand(.3,.5),rand(.28,.4),rand(.3,.5)]; IN3.put(G.sphLo,pick([0x6db657,0x7fc463,0x5fa84c]),b,lp,ls); OUTB.push([q.x+lp[0],q.z+lp[2],ls[0],ls[2],lp[1],ls[1]]); }""")
rep("""  IN.build(decorGroup);
  scene.add(decorGroup);""","""  IN.build(decorGroup);
  scene.add(decorGroup); outScan();""")
# choosing a spot sees the batched bushes too
rep("  for(const t of TREES){ v.setFromMatrixPosition(t.matrixWorld); if(Math.hypot(v.x-x0,v.z-z0)<8)","  for(const m of OUTM)if(Math.hypot(m.position.x-x0,m.position.z-z0)<10)M.push(m);\n  for(const t of TREES){ v.setFromMatrixPosition(t.matrixWorld); if(Math.hypot(v.x-x0,v.z-z0)<8)")
rep("outPondD(x,z)<OP_R+0.9||T.some(","outPondD(x,z)<OP_R+0.9||outGap(x,z)<0.45||T.some(")
rep("const k=cost(x,z)+r*0.4;","const k=cost(x,z)+r*0.4+(outGap(x,z)<0.6?8:0);")
# jumps come down on open grass
rep("  let r=Math.random()*C.reduce((a,q)=>a+q.w,0); for(const q of C)","  { const F=C.filter(q=>outGap(q.x+q.nx*0.85,q.z+q.nz*0.85)>0.5&&!(q.sd==='n'&&(Math.abs(q.x)<1.7||gate2()&&Math.abs(q.x-GATE2_X)<1.7))); if(F.length)C.splice(0,C.length,...F); } /* no bush where it lands, and not over a gate */\n  let r=Math.random()*C.reduce((a,q)=>a+q.w,0); for(const q of C)")
# walking: corners of the route are moved off bushes, the cat steers round them and is never inside one
rep("function walkPath(c,pts,end,sp){ c.goal=null; c.path=pondDetour(c.g.position,pts);","function walkPath(c,pts,end,sp){ c.goal=null; if(c.outside&&(end==='hide'||end==='home'))pts=outRoute(c,pts); c.path=pondDetour(c.g.position,pts);")
rep("function walkTo(c,x,z,end,sp){","""/* a runaway's walk outside the fence, planned round bushes, trees, sheds, the pond and the fence itself */
function outRoute(c,pts){ const out=[], isOut=v=>!inB(v.x,v.z,-0.5), nearGate=v=>Math.abs(v.x)<1&&v.z<0; const body=0.34*c.g.scale.x+0.04; let a=c.g.position.clone().setY(0); if(isOut(a)&&outGap(a.x,a.z)<body+0.05){ const f=outFree(a.x,a.z,body+0.1); a=new V3(f[0],0,f[1]); out.push(a.clone()); } const bad=(x,z)=>inB(x,z,-0.85)||outPondD(x,z)<OP_WALK;
  for(const q of pts){ let b=q; if(isOut(q)&&!nearGate(q)){ const f=outFree(q.x,q.z,0.5); b=new V3(f[0],0,f[1]); }
    if(isOut(a)&&isOut(b)&&dist2(a,b)>0.5){ const S=0.25, x0=Math.min(a.x,b.x)-5, z0=Math.min(a.z,b.z)-5, x1=Math.max(a.x,b.x)+5, z1=Math.max(a.z,b.z)+5; out.push(...planTo(c,b.x,b.z,{p:a,S,x0,z0,nx:Math.ceil((x1-x0)/S)+1,nz:Math.ceil((z1-z0)/S)+1,O:OUTO.filter(o=>o[0]>x0-2&&o[0]<x1+2&&o[1]>z0-2&&o[1]<z1+2).map(o=>[o[0],o[1],o[2]+body]) /* gaps narrower than the cat don't count */,bad})); } else out.push(b); a=b; }
  return out; }
function walkTo(c,x,z,end,sp){""")
rep("function planTo(c,tx,tz){ try{ const B=bnd(), S=0.2, m=0.35, x0=B.x0+m, z0=B.z0+m, nx=Math.max(2,Math.floor((B.x1-m-x0)/S)+1), nz=Math.max(2,Math.floor((B.z1-m-z0)/S)+1), N=nx*nz;","function planTo(c,tx,tz,F){ try{ const B=bnd(), S=F?F.S:0.2, m=0.35, x0=F?F.x0:B.x0+m, z0=F?F.z0:B.z0+m, nx=F?F.nx:Math.max(2,Math.floor((B.x1-m-x0)/S)+1), nz=F?F.nz:Math.max(2,Math.floor((B.z1-m-z0)/S)+1), N=nx*nz;")
rep("const pad=Math.round((0.34*c.g.scale.x+0.12)*20)/20,","const pad=Math.round((F?0.15:0.34*c.g.scale.x+0.12)*20)/20,")
rep("O=navObst(), cost=navCost(O,pad,x0,z0,nx,nz,S);","O=F?F.O:navObst(), cost=navCost(O,pad,x0,z0,nx,nz,S); if(F)for(let n=0;n<N;n++)if(F.bad(x0+(n%nx)*S,z0+Math.floor(n/nx)*S))cost[n]=-1;")
rep("0,nz-1)], p=c.g.position, [si,sj]=cell(p.x,p.z);","0,nz-1)], p=F?F.p:c.g.position, [si,sj]=cell(p.x,p.z);")
rep("<r+pad*0.85)return false; } return true; };\n  const out=[]; let i=0;","<r+pad*0.85)return false; } if(F)for(let k=1,n=Math.ceil(Math.sqrt(L2)/0.2);k<n;k++)if(F.bad(a.x+dx*k/n,a.z+dz*k/n))return false; return true; };\n  const out=[]; let i=0;")
rep("      if(passing(c)&&!inB(hp0.x,hp0.z,0.1))continue;","""      if(passing(c)&&!inB(hp0.x,hp0.z,0.1)){ if(outWalker(c)&&!c.landTo)for(const o of OUTO)if(spinePush(c,o[0],o[1],o[2],0.03))busy=true; continue; }""")
# found: it settles where there's room, in plain view
rep("setState(c,'reunion'); c.speed=0; if(!c.runFun)","setState(c,'reunion'); c.speed=0; outSettle(c,!!c.runFun); if(!c.runFun)")
# a runaway held up by something gets going again
rep("      if(c.plan){ c.stuckT=(c.stuckT||0)+dt;","""      if(!c.plan&&c.outside&&!c.leaving&&!c.gateWait&&['hide','home'].includes(c.pathEnd)&&!(c.hopT>0)){ c.rsT=(c.rsT||0)+dt; if(c.rsT>1.6){ c.rsT=0; const p=c.g.position, q=c.rsP; if(q&&Math.hypot(q[0]-p.x,q[1]-p.z)<0.3){ rec('unstick',c.name); c.rsN=(c.rsN||0)+1; if(c.rsN>1)c.outNo=W.time+(c.rsN>2?4:1); const RJ=W.runaway&&W.runaway.c===c&&!W.runaway.jOut?W.runaway.jump:null;
          if(RJ&&c.pathEnd==='hide'&&inB(p.x,p.z,0)&&!inB(wp.x,wp.z,0)){ const jo=W.runaway.jo; c.path.unshift(...planTo(c,RJ.x-(jo.x-RJ.x)*0.6,RJ.z-(jo.z-RJ.z)*0.6)); } else if(c.pathEnd==='home'&&inB(p.x,p.z,0)&&!inB(wp.x,wp.z,0)){ c.path=planTo(c,rand(-1,1),-LV().half+2); } else if((dist2(wp,p)<0.9||c.rsN>2)&&c.path.length>1&&!(c.pathEnd==='hide'&&RJ&&dist2(wp,RJ)<1))c.path.shift(); else if(dist2(wp,p)<0.9&&c.path.length===1){ pathDone(c); break; } else if(inB(p.x,p.z,0)&&inB(wp.x,wp.z,0)){ const n=planTo(c,wp.x,wp.z); c.path.shift(); c.path.unshift(...n); } else if(!inB(p.x,p.z,-0.5)&&!inB(wp.x,wp.z,-0.5)&&c.path.length>1){ const i=c.path.findIndex(v=>dist2(v,p)>1.3); c.path=outRoute(c,i>0?c.path.slice(i):c.path); }
          c.rsP=null; break; } c.rsN=0; c.rsP=[p.x,p.z]; } }
      if(c.plan){ c.stuckT=(c.stuckT||0)+dt;""")
rep("back=inB(p.x,p.z,0)?[new V3(rand(-1,1),0,-h+2)]:gateRoute(p);","back=inB(p.x,p.z,0)?planTo(c,rand(-1,1),-h+2):gateRoute(p); /* caught inside: round whatever is in the way */")
# walking home along the fence, it stays on the outside until the gate
rep("if(p.z>-h+0.95+lk||Math.abs(p.x-g)>=1.6)fence(c);","if(c.pathEnd==='home'&&c.outside&&!inB(p.x,p.z,0)&&Math.abs(p.x-g)>=1.6){ const B=bnd(), e=[[p.x-B.x0,'x',B.x0-0.32],[B.x1-p.x,'x',B.x1+0.32],[p.z-B.z0,'z',B.z0-0.32],[B.z1-p.z,'z',B.z1+0.32]].sort((a,b)=>a[0]-b[0])[0]; p[e[1]]=e[2]; } else if(p.z>-h+0.95+lk||Math.abs(p.x-g)>=1.6)fence(c);")
# the cat card always has two lines of trophies: three places each, empty ones faded, so it keeps its height from cat to cat
rep(""".cAw{display:flex;flex-wrap:wrap;gap:6px 10px;justify-content:center;margin-top:12px;""",""".cAw{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-auto-rows:69px;gap:4px;margin-top:12px;""")
rep("""color:var(--muted);min-width:62px}.cAw .none{flex-direction:row;gap:16px;opacity:.25;filter:grayscale(1)}""","""color:var(--muted);line-height:12.5px;min-width:0;text-align:center}.cAw.w4{grid-template-columns:repeat(4,minmax(0,1fr))}.cAw svg{flex:none}.cAw .lg{font-size:10.5px}.cAw.w4 svg{width:34px;height:34px}.cAw.w4 span{font-size:10.5px;line-height:11px}.cAw .none{opacity:.2;filter:grayscale(1)}""")
rep("""<div class="cAw">${aw.length?aw.map(([k,r])=>`<div>${medalSVG(r,'',46)}<span>${k}</span></div>`).join(''):`<div class="none">${medalSVG(0,'',40)}${medalSVG(0,'',40)}${medalSVG(0,'',40)}</div>`}</div>""","""<div class="cAw${aw.length>6?' w4':''}">${aw.map(([k,r])=>`<div>${medalSVG(r,'',42)}<span${T(k).length>18?' class="lg"':''}>${k}</span></div>`).join('')}${`<div class="none">${medalSVG(0,'',42)}</div>`.repeat(Math.max(0,(aw.length>6?8:6)-aw.length))}</div>""")
rep("aw=awTop(c,12)","aw=awTop(c,8)")
# a narrow lane right outside the fence stays free of bushes, so there is always a way round
rep("const q=outPt(rand(1.4,6)); if(clear(q.x,q.z))continue; const b=IN3.par","const q=outPt(rand(2.6,6.4)); if(clear(q.x,q.z))continue; const b=IN3.par")
rep("const q=outPt(rand(1.2,4)), x=q.x, z=q.z;","const q=outPt(rand(2.6,4.6)), x=q.x, z=q.z;")
rep("window.__wm={postcard,","window.__wm={outInfo:()=>({OUTO,OUTM}),outGap,outLieOk,outWalker,catCircles,foundCat,postcard,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
