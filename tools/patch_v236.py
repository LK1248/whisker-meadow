"""v236: scripted walks inside the meadow (to the gate for an adoption, back from it, a best friend joining) plan a
route around the trees, bowls, litter boxes, beds, ponds and decorations (grid A*, kept well clear of edges, then
straightened), instead of heading straight at the gate. If a cat on such a walk stops making progress (another cat
or a helper in the way), it plans again from where it is."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function walkPath(c,pts,end,sp){ c.path=pts; c.pathEnd=end; c.pathSpeed=sp; setState(c,'path'); }",
r"""function walkPath(c,pts,end,sp){ c.path=pts; c.pathEnd=end; c.pathSpeed=sp; c.plan=false; c.stuckT=0; c.stuckP=null; setState(c,'path'); }
// ---- route planning for scripted walks inside the meadow: grid A* around fixed obstacles, then straightened ----
function navObst(){ const L=[]; for(const it of items){ if(it.kind==='shelter'){ for(const [x,z] of it.posts)L.push([it.pos.x+x,it.pos.z+z,0.1]); continue; } const r=itemR(it); if(r&&!(it.kind==='ball'&&it.tier===1))L.push([it.pos.x,it.pos.z,r]); }
  for(const [x,z,r] of ponds().concat(W.decoObst||[]))L.push([x,z,r]); return L; }
function planTo(c,tx,tz){ try{ const B=bnd(), S=0.2, m=0.35, x0=B.x0+m, z0=B.z0+m, nx=Math.max(2,Math.floor((B.x1-m-x0)/S)+1), nz=Math.max(2,Math.floor((B.z1-m-z0)/S)+1), N=nx*nz;
  const pad=0.34*c.g.scale.x+0.12, O=navObst(), cost=new Float32Array(N); /* -1 = inside an obstacle; >0 = too close to one (costly, not forbidden) */
  for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){ const x=x0+i*S, z=z0+j*S; let k=0; for(const [ox,oz,r] of O){ const d=Math.hypot(x-ox,z-oz); if(d<r){ k=-1; break; } if(d<r+pad)k=Math.max(k,2+8*(1-(d-r)/pad)); } cost[j*nx+i]=k; }
  const cell=(x,z)=>[clamp(Math.round((x-x0)/S),0,nx-1),clamp(Math.round((z-z0)/S),0,nz-1)], p=c.g.position, [si,sj]=cell(p.x,p.z); let [gi,gj]=cell(tx,tz), exact=true;
  if(cost[gj*nx+gi]!==0){ exact=false; let bd=1e9, bi=gi, bj=gj; for(let j=0;j<nz;j++)for(let i=0;i<nx;i++)if(cost[j*nx+i]===0){ const d=(i-gi)**2+(j-gj)**2; if(d<bd){ bd=d; bi=i; bj=j; } } gi=bi; gj=bj; }
  const s0=sj*nx+si, g=gj*nx+gi, G=new Float32Array(N).fill(1e9), from=new Int32Array(N).fill(-1), done=new Uint8Array(N), H=[];
  const push=(n,f)=>{ H.push([f,n]); let i=H.length-1; while(i){ const q=(i-1)>>1; if(H[q][0]<=H[i][0])break; [H[q],H[i]]=[H[i],H[q]]; i=q; } };
  const pop=()=>{ const t=H[0], l=H.pop(); if(H.length){ H[0]=l; let i=0; for(;;){ const a=2*i+1, b=a+1; let k=i; if(a<H.length&&H[a][0]<H[k][0])k=a; if(b<H.length&&H[b][0]<H[k][0])k=b; if(k===i)break; [H[k],H[i]]=[H[i],H[k]]; i=k; } } return t[1]; };
  const hh=n=>{ const i=n%nx, j=(n-i)/nx, dx=Math.abs(i-gi), dz=Math.abs(j-gj); return Math.max(dx,dz)+0.414*Math.min(dx,dz); };
  G[s0]=0; push(s0,hh(s0));
  while(H.length){ const n=pop(); if(done[n])continue; done[n]=1; if(n===g)break; const i=n%nx, j=(n-i)/nx;
    for(let dj=-1;dj<=1;dj++)for(let di=-1;di<=1;di++){ if(!di&&!dj)continue; const ni=i+di, nj=j+dj; if(ni<0||nj<0||ni>=nx||nj>=nz)continue; const q=nj*nx+ni; if(done[q]||cost[q]<0)continue;
      if(di&&dj&&(cost[j*nx+ni]<0||cost[nj*nx+i]<0))continue; /* no cutting corners */
      const ng=G[n]+(di&&dj?1.414:1)*(1+cost[q]); if(ng<G[q]){ G[q]=ng; from[q]=n; push(q,ng+hh(q)); } } }
  if(from[g]<0&&g!==s0)return [new V3(tx,0,tz)];
  const cells=[]; for(let n=g;n>=0;n=from[n])cells.unshift(new V3(x0+(n%nx)*S,0,z0+Math.floor(n/nx)*S)); cells[0]=p.clone().setY(0); if(exact)cells[cells.length-1]=new V3(tx,0,tz);
  const clear=(a,b)=>{ const dx=b.x-a.x, dz=b.z-a.z, L2=dx*dx+dz*dz||1e-6; for(const [ox,oz,r] of O){ const t=clamp(((ox-a.x)*dx+(oz-a.z)*dz)/L2,0,1); if(Math.hypot(a.x+dx*t-ox,a.z+dz*t-oz)<r+pad*0.85)return false; } return true; };
  const out=[]; let i=0; while(i<cells.length-1){ let j=cells.length-1; while(j>i+1&&!clear(cells[i],cells[j]))j--; out.push(cells[j]); i=j; } /* straighten: skip ahead while the way is clear */
  return out.length?out:[new V3(tx,0,tz)]; }catch(e){ return [new V3(tx,0,tz)]; } }
function walkTo(c,x,z,end,sp){ walkPath(c,planTo(c,x,z),end,sp); c.plan=true; c.goal=new V3(x,0,z); }""")

rep("case 'path': { const wp=c.path&&c.path[0]; if(!wp){ pathDone(c); break; }",
    "case 'path': { const wp=c.path&&c.path[0]; if(!wp){ pathDone(c); break; }\n"
    "      if(c.plan){ c.stuckT=(c.stuckT||0)+dt; if(c.stuckT>1.2){ if(c.stuckP&&dist2(c.stuckP,c.g.position)<0.02){ c.path=planTo(c,c.goal.x,c.goal.z); rec('replan',c.name); } c.stuckP=c.g.position.clone(); c.stuckT=0; } } /* not getting anywhere: plan again from here */")

rep("walkPath(c,[new V3(rand(-.2,.2),0,-LV().half+0.85)],'greet',0.9); }", "walkTo(c,rand(-.2,.2),-LV().half+0.85,'greet',0.9); }")
rep("function backFromGate(c){ walkPath(c,[new V3(rand(-1,1),0,-LV().half+2.6)],'back',1); }", "function backFromGate(c){ walkTo(c,rand(-1,1),-LV().half+2.6,'back',1); }")
rep("walkPath(fr,[new V3(0.55,0,-LV().half+0.85)],'bye',1.2); }", "walkTo(fr,0.55,-LV().half+0.85,'bye',1.2); }")
rep("window.__wm={makeCat,", "window.__wm={planTo,walkTo,addItem,makeCat,")
open(P, 'w', encoding='utf-8').write(s)
print('v236 applied')
