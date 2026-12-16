"""v383: scratching posts are gone; cat trees and cat gyms carry a straw sisal scratch pad low on the trunk/poles, and that is where cats scratch.
Old saves: any posts are taken away and their price is given back."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

# a straw sisal pad wrapped around a trunk, from just above the base to cat-scratch height
rep("""function scrPole(it,p){""","""function scrPad(g,x,r){ const H=0.62, y0=0.09; g.add(mesh(G.cyl,0xe8d29c,{p:[x,y0+H/2,0],s:[r,H,r]})); for(let i=0;i<Math.round(H/0.045);i++) g.add(mesh(new THREE.TorusGeometry(r/2+0.004,0.011,5,16),i%2?0xc4a15e:0xf0dca8,{p:[x,y0+0.02+i*0.045,0],r:[Math.PI/2,0,0],cast:false})); for(const y of [y0,y0+H]) g.add(mesh(new THREE.TorusGeometry(r/2+0.01,0.016,6,16),0x9b7a4c,{p:[x,y,0],r:[Math.PI/2,0,0],cast:false})); return y0+H; } /* scratch pad */
function scrPole(it,p){""")
# tree: pad on the lower trunk, rope rings above it
rep("""    for(let i=0;i<Math.round(top/0.13)-1;i++) g.add(mesh(new THREE.TorusGeometry(0.115,0.02,6,16),0xa98058,{p:[0,0.15+i*0.13,0],r:[Math.PI/2,0,0],cast:false}));""",
"""    { const pt=scrPad(g,0,0.19); for(let y=pt+0.1;y<top-0.08;y+=0.13) g.add(mesh(new THREE.TorusGeometry(0.115,0.02,6,16),0xa98058,{p:[0,y,0],r:[Math.PI/2,0,0],cast:false})); }""")
# gym: pads on both poles
rep("""    for(const [x,top] of [[-0.7,1.35],[0.7,1.95]])for(let i=0;i<Math.round(top/0.13)-1;i++)g.add(mesh(new THREE.TorusGeometry(0.105,0.02,6,16),0xa98058,{p:[x,0.15+i*0.13,0],r:[Math.PI/2,0,0],cast:false}));""",
"""    for(const [x,top] of [[-0.7,1.35],[0.7,1.95]]){ const pt=scrPad(g,x,0.18); for(let y=pt+0.1;y<top-0.08;y+=0.13) g.add(mesh(new THREE.TorusGeometry(0.105,0.02,6,16),0xa98058,{p:[x,y,0],r:[Math.PI/2,0,0],cast:false})); }""")
# no more posts in the shop or among the toys
rep("""  {id:'post',name:()=>'Scratching post',desc:'Scratch & stretch',cost:()=>grow('post',18),max:()=>2+W.level,buy(){addItem('post');}},\n""","")
rep("""TOYS=['ball','tree','bed','nip','gym','post']""","""TOYS=['ball','tree','bed','nip','gym']""")
# cats scratch the pads on trees and gyms
rep("""items.filter(i=>(i.kind==='post'||(i.kind==='tree'||i.kind==='gym')&&Math.random()<0.6)&&!i.occupant)""","""items.filter(i=>(i.kind==='tree'||i.kind==='gym')&&!i.occupant)""")
rep("""off=(n.kind==='post'?0.2:0.16)+0.24*c.g.scale.x""","""off=0.2+0.24*c.g.scale.x""")
rep("""c.scrH=it.kind==='post'?it.size||0:2;""","""c.scrH=1;""")
# old saves: posts are taken away and refunded
rep("""  for(const i of d.items){ const it=addItem(""","""  for(const i of d.items){ if(i.kind==='post'){ W.money+=18; continue; } const it=addItem(""")
open(p,'w',encoding='utf-8').write(s)
print('ok')
