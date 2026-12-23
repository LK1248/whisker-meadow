# v416: family photos, round 3 (from review round 2): photo cats are always clean, nothing gets cut off at the edge of
# the cat's picture, and scene fixes (window branch and birds, box sides, pencil, bed, yarn string, sofa, door, fridge, loaf in the sink)
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:80])
    s = s.replace(old, new)


# ---- a photo cat is clean: no dust, burrs or fleas, normal coat (put back afterwards) ----
rep("  const a=cats[0], sc=a.g.scale.x; for(const c of cats){ pScene.add(c.g);",
    "  const unClean=cats.map(c=>{ const L=[...(c.scruff?c.scruff.parts.concat(c.scruff.bits):[]),...(c.fleaG||[])], v=L.map(m=>m.visible), dull=c.coatMode==='dull'; L.forEach(m=>m.visible=false); if(dull)setCoat(c,''); return ()=>{ L.forEach((m,i)=>m.visible=v[i]); if(dull)setCoat(c,'dull'); }; }); /* the family keeps it brushed */\n"
    "  const a=cats[0], sc=a.g.scale.x; for(const c of cats){ pScene.add(c.g);")
rep("if(q.material)q.material.dispose(); }); }\n  for(const v of saved){ const c=v.c; v.parent.add(c.g);", "if(q.material)q.material.dispose(); }); }\n  unClean.forEach(f=>f());\n  for(const v of saved){ const c=v.c; v.parent.add(c.g);")

# ---- render a wider area around the cat (same size and place), so tails, paws and heads aren't clipped ----
rep("rect[1]+=F[1]-(rect[1]+(1-g.y)/2*rect[3]); } } /* the cat sits on what it should */",
    "rect[1]+=F[1]-(rect[1]+(1-g.y)/2*rect[3]); }\n"
    "  if(CARD_PAD.has(scene)&&cats.length===1){ const E=1.7, cx=rect[0]+rect[2]/2, cy=rect[1]+rect[3]/2; rect=[cx-rect[2]*E/2,cy-rect[3]*E/2,rect[2]*E,rect[3]*E]; pCam.fov=2*Math.atan(Math.tan(pCam.fov*Math.PI/360)*E)*180/Math.PI; pCam.updateProjectionMatrix(); } } /* the cat sits on what it should */")
rep("const CARD_ROOM=1.1;",
    "const CARD_PAD=new Set(['sunny','belly','dresser','window','pillow','yarn','stretch','sofa','tv','door','sink','tp','toilet','fridge']);\nconst CARD_ROOM=1.1;")

# ---- window: the branch comes from behind the frame, a second branch holds it up, both birds perch on it ----
rep("    x.strokeStyle='#7a5a3e'; x.lineCap='round'; x.lineWidth=4; x.beginPath(); x.moveTo(272,40); x.quadraticCurveTo(240,54,198,50); x.stroke(); x.lineWidth=2; x.beginPath(); x.moveTo(234,50); x.lineTo(226,38); x.stroke(); x.lineCap='butt'; E('#7fae78',224,36,6,4); E('#7fae78',262,42,7,4);\n"
    "    for(const [bx,by,col] of [[214,40,'#e2865a'],[250,39,'#6b8fc8']]){",
    "    x.save(); x.beginPath(); x.rect(70,24,200,150); x.clip(); x.strokeStyle='#7a5a3e'; x.lineCap='round'; x.lineWidth=5; x.beginPath(); x.moveTo(300,128); x.quadraticCurveTo(262,96,250,50); x.stroke(); x.lineWidth=4; x.beginPath(); x.moveTo(290,36); x.quadraticCurveTo(240,54,198,50); x.stroke(); x.lineWidth=2; x.beginPath(); x.moveTo(234,50); x.lineTo(226,38); x.moveTo(262,84); x.lineTo(248,78); x.stroke(); x.lineCap='butt'; E('#7fae78',224,36,6,4); E('#7fae78',262,42,7,4); E('#7fae78',246,77,6,4); x.restore();\n"
    "    for(const [bx,by,col] of [[214,45,'#e2865a'],[250,41.5,'#6b8fc8']]){")

# ---- box: the box's side walls fill the gap beside the flaps ----
rep("x.fillStyle='#d9a96a'; x.beginPath(); x.moveTo(55,131); x.lineTo(63,113);",
    "x.fillStyle='#a87642'; x.beginPath(); x.moveTo(55,131); x.lineTo(63,113); x.lineTo(63,131); x.fill(); x.beginPath(); x.moveTo(265,131); x.lineTo(257,113); x.lineTo(257,131); x.fill(); x.fillStyle='#d9a96a'; x.beginPath(); x.moveTo(55,131); x.lineTo(63,113);")

# ---- laptop: the pencil lies along the notebook's right side ----
rep("B(0.025,0.025,0.4,L(0xe2b04a),-0.7,0.0125,0.42).rotation.y=0.5;", "B(0.025,0.025,0.4,L(0xe2b04a),-0.74,0.0125,0.27).rotation.y=0.3;")

# ---- pillow: a wider bed, a slightly smaller cat ----
rep("R('#8a6446',30,82,260,92); R('#a77b52',38,90,244,76); R('rgba(255,255,255,.10)',38,90,244,8);",
    "R('#8a6446',12,82,296,92); R('#a77b52',20,90,280,76); R('rgba(255,255,255,.10)',20,90,280,8);")
rep("pillow:[160,148,1],", "pillow:[160,148,0.85],")

# ---- yarn: the string leaves the ball along its edge and runs off the card ----
rep("x.beginPath(); x.moveTo(bx-16,by+15); x.bezierCurveTo(170,234,120,206,80,226); x.bezierCurveTo(60,236,40,222,20,232); x.stroke();",
    "x.beginPath(); x.moveTo(bx+2,by+r-0.5); x.bezierCurveTo(bx-40,by+r+1,172,230,124,216); x.bezierCurveTo(84,204,40,238,-6,230); x.stroke();")

# ---- sofa: the cat curls up at the side of the seat, a soft shadow on the cushion ----
rep("sofa:[175,150,0.72],", "sofa:[236,150,0.72],")
rep("E('#f3e6cf',62,124,22,16); E('rgba(0,0,0,.08)',62,128,20,10); } },",
    "E('#f3e6cf',62,124,22,16); E('rgba(0,0,0,.08)',62,128,20,10); E('rgba(40,30,40,.13)',238,151,40,6); } },")
rep("if(!['box','laundry','window','selfie','bag','fridge','dinner','blanket','sink','dresser','pillow'].includes(scene))",
    "if(!['box','laundry','window','selfie','bag','fridge','dinner','blanket','sink','dresser','pillow','sofa'].includes(scene))")

# ---- door: the red dot higher, above the cat's head ----
rep("E('rgba(255,40,40,.35)',168,52,10,10); E('#ff3030',168,52,4,4); E('#fff',167,51,1.4,1.4);",
    "E('rgba(255,40,40,.35)',168,26,10,10); E('#ff3030',168,26,4,4); E('#fff',167,25,1.4,1.4);")

# ---- fridge: a middle shelf with food; door shelves and bottles follow the door's slant ----
rep("E('#f2a65a',212,172,14,8); E('#9fb4c8',108,174,12,5); },",
    "E('#f2a65a',212,172,14,8); E('#9fb4c8',108,174,12,5);\n"
    "      R('#cfe2ee',90,126,140,4); R('#fff',100,98,14,28); R('#7fb2e5',100,98,14,6); R('#f2d49a',124,112,26,14); R('#e9c46a',124,112,26,3); E('#e05a5a',170,119,7,7); E('#8fd17d',186,120,6,6); R('#e9e1d3',200,114,22,12); E('#fff',205,113,3,2.5); E('#fff',211,113,3,2.5); E('#fff',217,113,3,2.5); },")
rep("for(const yy of [60,120,170]){ x.fillStyle='#dfe6e9'; x.beginPath(); x.moveTo(246,yy); x.lineTo(308,yy+12); x.lineTo(308,yy+18); x.lineTo(246,yy+6); x.fill(); } R('#fff',256,40,8,18); R('#e58fb5',268,44,6,12); } },",
    "const sl=(px,yy)=>yy+(px-246)*0.194, prod=(px,w,h,col,yy)=>{ const yl=sl(px,yy), yr=sl(px+w,yy); x.fillStyle=col; x.beginPath(); x.moveTo(px,yl); x.lineTo(px+w,yr); x.lineTo(px+w,yr-h); x.lineTo(px,yl-h); x.fill(); x.fillStyle='rgba(0,0,0,.08)'; x.beginPath(); x.moveTo(px+w*0.65,yl+(yr-yl)*0.65); x.lineTo(px+w,yr); x.lineTo(px+w,yr-h); x.lineTo(px+w*0.65,yl+(yr-yl)*0.65-h); x.fill(); };\n"
    "      for(const [yy,L] of [[60,[[252,8,18,'#fff'],[264,7,13,'#e58fb5'],[276,9,16,'#f2d49a']]],[120,[[254,10,22,'#7fb2e5'],[270,8,17,'#fff'],[284,9,12,'#e2865a']]],[170,[[256,12,14,'#e2b04a'],[274,10,20,'#8fd17d']]]]){ for(const p of L)prod(p[0],p[1],p[2],p[3],yy); x.fillStyle='#dfe6e9'; x.beginPath(); x.moveTo(246,yy); x.lineTo(308,yy+12); x.lineTo(308,yy+18); x.lineTo(246,yy+6); x.fill(); } } },")

# ---- sink: a loaf, sideways ----
rep("sink:{pose:(a,sc,cam)=>{ a.g.position.y=0.5*sc; cardPose(a,'idle',true,1.57);",
    "sink:{pose:(a,sc,cam)=>{ a.g.position.y=0.5*sc; a.loafPet={y:0}; cardPose(a,'pet',false,1.57); a.loafPet=null;")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
