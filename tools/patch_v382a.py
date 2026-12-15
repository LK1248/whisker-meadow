"""v382a: scratching posts look nothing like the cat tree (sage carpet, straw sisal, no purple perches, a spring toy on top);
cats also scratch the cat tree trunk and the cat gym poles"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

rep("""    g.add(mesh(G.box,0xd9c3a3,{p:[0,0.035,0],s:[B,0.07,B]})); g.add(mesh(G.box,0xc9b08e,{p:[0,0.072,0],s:[B-0.06,0.008,B-0.06],cast:false}));
    g.add(mesh(G.cyl,0xc8a27a,{p:[0,H/2+0.07,0],s:[pr,H,pr]}));
    for(let i=0;i<Math.round(H/0.075);i++) g.add(mesh(new THREE.TorusGeometry(pr/2+0.006,0.013,5,14),i%2?0xb8915f:0xa98058,{p:[0,0.12+i*0.075,0],r:[Math.PI/2,0,0],cast:false})); /* sisal rope */
    const top=H+0.07; if(z===0) g.add(mesh(G.cyl,0xf4a6b8,{p:[0,top+0.02,0],s:[pr+0.06,0.04,pr+0.06]}));
    else { const r=z===2?0.46:0.34; g.add(mesh(G.cyl,0x9a86cf,{p:[0,top+0.03,0],s:[r,0.06,r]})); g.add(mesh(G.sph,0xb6a5e3,{p:[0,top+0.07,0],s:[r-0.06,0.04,r-0.06],cast:false}));
      g.add(mesh(G.cyl,0xffffff,{p:[r*0.42,top-0.15,0],s:[0.006,0.3,0.006],cast:false})); it.toy=mesh(G.sph,z===2?0xffd84d:0xff8fb1,{p:[r*0.42,top-0.31,0],s:[0.055,0.055,0.055]}); g.add(it.toy); } }""",
"""    /* not a cat tree: square sage-green carpet base, a thick straw-colored sisal column, a carpet cap, and a toy on a spring */
    g.add(mesh(G.box,0x7fb8a4,{p:[0,0.04,0],s:[B,0.08,B]})); g.add(mesh(G.box,0x96cdb9,{p:[0,0.083,0],s:[B-0.05,0.01,B-0.05],cast:false}));
    g.add(mesh(G.cyl,0xe8d29c,{p:[0,H/2+0.08,0],s:[pr,H,pr]}));
    for(let i=0;i<Math.round(H/0.05);i++) g.add(mesh(new THREE.TorusGeometry(pr/2+0.004,0.012,5,16),i%2?0xc4a15e:0xf0dca8,{p:[0,0.11+i*0.05,0],r:[Math.PI/2,0,0],cast:false})); /* wound sisal */
    const top=H+0.08; g.add(mesh(G.box,0x7fb8a4,{p:[0,top+0.035,0],s:[pr+0.1,0.07,pr+0.1]}));
    const sp=[0.1,0.16,0.2][z]; for(let i=0;i<6;i++) g.add(mesh(new THREE.TorusGeometry(0.025,0.006,4,10),0x9aa3ad,{p:[0,top+0.08+i*sp/6,0],r:[Math.PI/2,0,0],cast:false})); /* spring */
    it.toy=mesh(G.sph,[0xff8fb1,0xffd84d,0x7fc8ff][z],{p:[0,top+0.1+sp,0],s:[0.12,0.12,0.12]}); g.add(it.toy);
    for(const a of [0,2.1,4.2]) g.add(mesh(G.cyl,0xffffff,{p:[Math.sin(a)*0.05,top+0.17+sp,Math.cos(a)*0.05],s:[0.012,0.1,0.012],r:[Math.cos(a)*0.6,0,-Math.sin(a)*0.6],cast:false})); }""")
rep("const IC={post:'<rect x=\"5\" y=\"19\" width=\"14\" height=\"3\" rx=\"1\" fill=\"#d9c3a3\"/><rect x=\"10\" y=\"6\" width=\"4\" height=\"13\" fill=\"#c8a27a\"/><path d=\"M10 9h4M10 12h4M10 15h4\" stroke=\"#a98058\" stroke-width=\"1.3\"/><ellipse cx=\"12\" cy=\"5.5\" rx=\"6\" ry=\"1.8\" fill=\"#9a86cf\"/>'",
    "const IC={post:'<rect x=\"4.5\" y=\"18.5\" width=\"15\" height=\"3.5\" rx=\"1\" fill=\"#7fb8a4\"/><rect x=\"9.5\" y=\"8\" width=\"5\" height=\"10.5\" fill=\"#e8d29c\"/><path d=\"M9.5 10h5M9.5 12.5h5M9.5 15h5\" stroke=\"#d9bd7e\" stroke-width=\"1.2\"/><rect x=\"8.5\" y=\"6.5\" width=\"7\" height=\"2\" rx=\"0.6\" fill=\"#7fb8a4\"/><path d=\"M12 6.5v-2\" stroke=\"#9aa3ad\" stroke-width=\"1.2\"/><circle cx=\"12\" cy=\"3.3\" r=\"2\" fill=\"#ff8fb1\"/>'")
# trees and gyms are scratchable too: the cat goes to the nearest trunk
rep("const n=nearest(items.filter(i=>i.kind==='post'&&!i.occupant),c); if(n&&dist2(n.pos,p)<8){ const [x,z]=approach(c,n,0.2+0.24*c.g.scale.x); goTo(c,x,z,'scratch',n); return; } }",
    "const n=nearest(items.filter(i=>(i.kind==='post'||(i.kind==='tree'||i.kind==='gym')&&Math.random()<0.6)&&!i.occupant),c); if(n&&dist2(n.pos,p)<8){ const q=scrPole(n,p), off=(n.kind==='post'?0.2:0.16)+0.24*c.g.scale.x, dx=p.x-q.x, dz=p.z-q.z, d=Math.hypot(dx,dz)||1; c.scrQ=q; goTo(c,q.x+dx/d*off,q.z+dz/d*off,'scratch',n); return; } }")
rep("function itemR(it){",
    "function scrPole(it,p){ if(it.kind==='gym'){ const a=new V3(it.pos.x-0.7,0,it.pos.z), b=new V3(it.pos.x+0.7,0,it.pos.z); return dist2(a,p)<dist2(b,p)?a:b; } return new V3(it.pos.x,0,it.pos.z); } /* the trunk a cat scratches */\nfunction itemR(it){")
rep("if(a==='scratch'&&it&&items.includes(it)&&!it.occupant){ c.heading=Math.atan2(it.pos.x-c.g.position.x,it.pos.z-c.g.position.z); setState(c,'scratch',rand(3.5,5.5)); c.useItem=it; it.occupant=c; c.scrH=it.size||0; return; }",
    "if(a==='scratch'&&it&&items.includes(it)&&!it.occupant){ const q=c.scrQ||it.pos; c.heading=Math.atan2(q.x-c.g.position.x,q.z-c.g.position.z); setState(c,'scratch',rand(3.5,5.5)); c.useItem=it; it.occupant=c; c.scrH=it.kind==='post'?it.size||0:2; return; }")
rep("if(c.useItem)c.heading=angLerp(c.heading,Math.atan2(c.useItem.pos.x-c.g.position.x,c.useItem.pos.z-c.g.position.z),dt*4);",
    "if(c.useItem){ const q=c.scrQ||c.useItem.pos; c.heading=angLerp(c.heading,Math.atan2(q.x-c.g.position.x,q.z-c.g.position.z),dt*4); }")
open(p,'w',encoding='utf-8').write(s); print('patched v382a')
