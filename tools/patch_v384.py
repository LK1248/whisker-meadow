"""v384: scratching pose = the upright stretch (hind legs straight, body reaching up the pad, both front legs fully extended,
paws raking downward, head tipped back); cats stand far enough back that only their paws touch the pad; pads reach the
first perch; gyms are scratched on their taller pole. Treats: up to 3 per cat every 30 s, with a big heart floating up."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

# taller pads (each item says how high), gyms scratch the tall pole only
rep("""function scrPad(g,x,r){ const H=0.62, y0=0.09;""","""function scrPad(g,x,r,H){ const y0=0.09;""")
rep("""const pt=scrPad(g,0,0.19);""","""const pt=scrPad(g,0,0.19,lv[0][1]-0.25);""")
rep("""const pt=scrPad(g,x,0.18);""","""const pt=scrPad(g,x,0.18,x>0?0.66:0.44);""")
rep("""function scrPole(it,p){ if(it.kind==='gym'){ const a=new V3(it.pos.x-0.7,0,it.pos.z), b=new V3(it.pos.x+0.7,0,it.pos.z); return dist2(a,p)<dist2(b,p)?a:b; } return""",
"""function scrPole(it,p){ if(it.kind==='gym'){ const r=it.mesh?it.mesh.rotation.y:0; return new V3(it.pos.x+0.7*Math.cos(r),0,it.pos.z-0.7*Math.sin(r)); } return""")
# stand back: only the paws reach the pad
rep("""off=0.2+0.24*c.g.scale.x""","""off=0.3+0.26*c.g.scale.x""")
# the pose
rep("""    rx=[-0.4,-0.78,-1.05][z]; const F=[-1.0,-1.4,-1.65][z]; legA=[F+Math.sin(ph)*a,F+Math.sin(ph+Math.PI)*a,0.25,0.25]; hx=-rx*0.55-0.1; eye=on?0.5:0.8; earOut=0.25; tailUp=0.35; swish=on?0.3:0.12; swSpd=5; }""",
"""    /* the upright stretch: hind legs straight under the hips, body reaching up, both front legs fully out on the pad, head tipped back */
    rx=-0.85; const F=-1.75, a2=on?0.16:0.03; legA=[F+Math.max(0,Math.sin(ph))*a2,F+Math.max(0,Math.sin(ph+Math.PI))*a2,0.85,0.85]; hx=0.1; coreY=0.6; eye=on?0.5:0.8; earOut=0.25; tailUp=-0.1; swish=on?0.3:0.12; swSpd=5; }""")
rep("""  let stretch=0, gal=false;\n""","""  let stretch=0, gal=false;\n  if(st==='scratch')stretch=0.12; /* long body in the stretch */\n""")
# treats: up to 3 per cat in any 30 s
rep("""const TREAT_CD=60;""","""const TREAT_N=3, TREAT_WIN=30;""")
rep("""  if(W.time<(c.treatCD||0)){""","""  c.treatTs=(c.treatTs||[]).filter(x=>W.time-x<TREAT_WIN&&x<=W.time);
  if(c.treatTs.length>=TREAT_N){""")
rep("""c.treatCD=W.time+TREAT_CD; treatUI();""","""c.treatTs.push(W.time); treatUI();""")
rep("""spawnFx('h',p.clone().setY(0.9),s.aff<40?2:1); rec('treat',c.name); }""","""spawnFx('h',p.clone().setY(0.9),s.aff<40?2:1); spawnFx('h',p.clone().setY(1.15*c.g.scale.x),1,0.02,0.6); /* one big heart */ rec('treat',c.name); }""")
open(p,'w',encoding='utf-8').write(s)
print('ok')
