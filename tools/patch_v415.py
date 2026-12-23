# v415: family photos, round 2 (from the review): cats stand on the floor/furniture they belong on (a ground anchor per
# scene), the light comes from the right like the 3D light, and many scene fixes (see the review notes)
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:80])
    s = s.replace(old, new)


# ---- ground anchor: where the spot under the cat lands on the card [x, y, size, groundY] ----
rep("const CARD_ROOM=1.1;",
    "const CARD_FOOT={sunny:[160,203,1],dresser:[150,114,1],window:[168,172,1],pillow:[160,148,1],yarn:[150,196,1],stretch:[160,198,1],sofa:[175,150,0.72],tv:[170,205,0.85],bag:[160,214,1],toilet:[240,206,1],door:[165,206,1,0],fridge:[160,180,0.6],sink:[160,176,1]};\n"
    "const CARD_ROOM=1.1;")
rep("pCam.aspect=rect[2]/rect[3]; pCam.fov*=CARD_ROOM; pCam.updateProjectionMatrix();",
    "{ const F=(window.__cardFoot&&window.__cardFoot[scene])||CARD_FOOT[cats.length>1?'':scene]; if(F&&F[2]&&F[2]!==1){ const cx=rect[0]+rect[2]/2, cy=rect[1]+rect[3]/2; rect[2]*=F[2]; rect[3]*=F[2]; rect[0]=cx-rect[2]/2; rect[1]=cy-rect[3]/2; }\n"
    "  pCam.aspect=rect[2]/rect[3]; pCam.fov*=CARD_ROOM; pCam.updateProjectionMatrix();\n"
    "  if(F){ a.g.updateMatrixWorld(true); pCam.updateMatrixWorld(true); const g=new V3(a.g.position.x,F[3]!=null?F[3]*sc:a.g.position.y,a.g.position.z).project(pCam); rect[0]+=F[0]-(rect[0]+(g.x+1)/2*rect[2]); rect[1]+=F[1]-(rect[1]+(1-g.y)/2*rect[3]); } } /* the cat sits on what it should */")
rep("if(!['box','laundry','window','selfie','bag','fridge','dinner','blanket','sink','toilet'].includes(scene))",
    "if(!['box','laundry','window','selfie','bag','fridge','dinner','blanket','sink','dresser','pillow'].includes(scene))")

# ---- light from the right (matches the 3D light), the hanging lamp on the right ----
rep("sh.addColorStop(0,'rgba(255,240,210,.18)'); sh.addColorStop(1,'rgba(70,45,25,.16)');",
    "sh.addColorStop(0,'rgba(70,45,25,.16)'); sh.addColorStop(1,'rgba(255,240,210,.18)');")
rep("    else { x.strokeStyle='#8a6446'; x.lineWidth=2; x.beginPath(); x.moveTo(50,0);",
    "    else { x.save(); x.translate(212,0); x.strokeStyle='#8a6446'; x.lineWidth=2; x.beginPath(); x.moveTo(50,0);")
rep("E('rgba(255,232,160,.35)',50,60,40,22); } }", "E('rgba(255,232,160,.35)',50,60,40,22); x.restore(); } }")

# ---- belly / carpet: seams in the floorboards ----
rep("R('#c99a6a',0,0,320,240); for(let i=0;i<8;i++)R('rgba(0,0,0,.06)',0,i*32,320,2);",
    "R('#c99a6a',0,0,320,240); for(let i=0;i<8;i++){ R('rgba(0,0,0,.06)',0,i*32,320,2); for(let j=0;j<4;j++)R('rgba(0,0,0,.05)',((j*97+i*53)%300)+8,i*32+2,2,30); }")

# ---- dresser: a real top to sit on, a soft shadow on it (not on the drawer fronts) ----
rep("R('#a0714a',40,120,200,120); R('#8a5e3b',40,120,200,10);",
    "R('#a0714a',40,120,200,120); R('#c0915f',34,108,212,12); R('#8a5e3b',34,120,212,6); E('rgba(60,35,18,.22)',150,114,46,4);")
rep("R('#fff',206,96,24,26); x.strokeStyle='#fff'; x.lineWidth=4; x.beginPath(); x.arc(232,108,7,-1.4,1.4); x.stroke(); R('#7fc7e8',206,102,24,4); R('#5fb35a',58,100,8,20); E('#e8a0b5',62,98,10,8);",
    "R('#fff',206,86,24,26); x.strokeStyle='#fff'; x.lineWidth=4; x.beginPath(); x.arc(232,98,7,-1.4,1.4); x.stroke(); R('#7fc7e8',206,92,24,4); R('#5fb35a',58,90,8,20); E('#e8a0b5',62,88,10,8);")

# ---- window: clouds, two little birds on a branch, a cushion on the sill (in front of the middle frame) ----
rep("E('#4a3426',110,70,6,4); E('#4a3426',225,56,6,4); x.strokeStyle='#4a3426'; x.lineWidth=2; for(const [bx,by] of [[110,70],[225,56]]){ x.beginPath(); x.moveTo(bx-9,by-4); x.quadraticCurveTo(bx-4,by-8,bx,by); x.quadraticCurveTo(bx+4,by-8,bx+9,by-4); x.stroke(); }",
    "for(const [cx,cy,q] of [[112,54,1],[236,92,0.8]]){ for(const [dx,dy,rx,ry] of [[0,0,22,9],[-14,3,13,7],[15,2,14,7],[3,-7,12,8]])E('rgba(255,255,255,.92)',cx+dx*q,cy+dy*q,rx*q,ry*q); }\n"
    "    x.strokeStyle='#7a5a3e'; x.lineCap='round'; x.lineWidth=4; x.beginPath(); x.moveTo(272,40); x.quadraticCurveTo(240,54,198,50); x.stroke(); x.lineWidth=2; x.beginPath(); x.moveTo(234,50); x.lineTo(226,38); x.stroke(); x.lineCap='butt'; E('#7fae78',224,36,6,4); E('#7fae78',262,42,7,4);\n"
    "    for(const [bx,by,col] of [[214,40,'#e2865a'],[250,39,'#6b8fc8']]){ x.fillStyle=col; x.beginPath(); x.moveTo(bx+5,by-1); x.lineTo(bx+13,by-5); x.lineTo(bx+12,by+1); x.fill(); E(col,bx,by,7,6); E(col,bx-5,by-5,4.5,4.5); E('rgba(255,255,255,.35)',bx+1,by+1,4,3); x.fillStyle='#e2b04a'; x.beginPath(); x.moveTo(bx-9,by-6); x.lineTo(bx-13,by-4.5); x.lineTo(bx-9,by-3.5); x.fill(); E('#2a1a10',bx-6,by-6,1,1); }")
rep("R('#f4ede0',50,178,240,16); R('#d8c9b0',50,192,240,6); R('#d9b48a',0,198,320,42); }",
    "R('#f4ede0',50,178,240,16); R('#d8c9b0',50,192,240,6); R('#d9b48a',0,198,320,42); E(pick(['#e58fb5','#7fb2e5','#f2c879']),168,177,72,13); E('rgba(255,255,255,.25)',168,172,54,6); E('rgba(0,0,0,.08)',168,186,66,4); }")

# ---- box: a back flap and the inside wall behind the cat; side flaps that fold out ----
rep("roomBits(x,R,E,170,{plant:scene==='pillow'?null:40}); R('#f1ece3',220,26,64,48); R(pick(['#f2a65a','#7fb2e5','#e58fb5']),226,32,52,36); E(rug,160,205,120,24); if(scene==='pillow'){ E('#fff',160,180,130,40); E('#eef3fb',160,170,105,30); } }",
    "roomBits(x,R,E,170,{plant:scene==='pillow'?null:40}); R('#f1ece3',220,26,64,48); R(pick(['#f2a65a','#7fb2e5','#e58fb5']),226,32,52,36);\n"
    "    if(scene==='pillow'){ const du=pick(['#e8b3c6','#a9c6e8','#c6dfb5','#f2d49a']); R('#8a6446',30,82,260,92); R('#a77b52',38,90,244,76); R('rgba(255,255,255,.10)',38,90,244,8); R('#fbf6ee',0,150,320,90); R('rgba(0,0,0,.08)',0,150,320,4); x.fillStyle=du; x.beginPath(); x.moveTo(0,198); x.quadraticCurveTo(160,178,320,198); x.lineTo(320,240); x.lineTo(0,240); x.fill(); x.strokeStyle='rgba(255,255,255,.3)'; x.lineWidth=2; for(const xx of [70,160,250]){ x.beginPath(); x.moveTo(xx,192); x.quadraticCurveTo(xx+8,214,xx-4,240); x.stroke(); } E('rgba(80,90,110,.12)',160,166,118,15); E('#fff',160,150,112,26); E('#eef3fb',160,145,92,17); E('rgba(80,90,110,.16)',166,152,58,8); }\n"
    "    else { E(rug,160,205,120,24); if(scene==='box'){ x.fillStyle='#d9a96a'; x.beginPath(); x.moveTo(63,113); x.lineTo(257,113); x.lineTo(248,86); x.lineTo(72,86); x.fill(); R('rgba(0,0,0,.08)',63,110,194,3); R('#9c6c3c',63,113,194,18); } } }")
rep("x.fillStyle='#d9a96a'; x.beginPath(); x.moveTo(55,130); x.lineTo(20,110); x.lineTo(60,104); x.fill(); x.beginPath(); x.moveTo(265,130); x.lineTo(300,108); x.lineTo(262,104); x.fill();",
    "x.fillStyle='#d9a96a'; x.beginPath(); x.moveTo(55,131); x.lineTo(63,113); x.lineTo(30,104); x.lineTo(20,124); x.fill(); x.beginPath(); x.moveTo(265,131); x.lineTo(257,113); x.lineTo(290,104); x.lineTo(300,124); x.fill(); x.strokeStyle='#b07d45'; x.lineWidth=1.5; x.beginPath(); x.moveTo(55,131); x.lineTo(63,113); x.moveTo(265,131); x.lineTo(257,113); x.stroke();")

# ---- laptop: the desk edge level with the view, a plant and a notebook on the desk ----
rep("const desk=new THREE.Mesh(new THREE.PlaneGeometry(7*k,2.6*k),L(0xc28e5a)); desk.rotation.x=-Math.PI/2; desk.position.z=-0.2*k; pX.add(desk);",
    "const desk=new THREE.Mesh(new THREE.PlaneGeometry(7*k,2.6*k),L(0xc28e5a)); desk.rotation.x=-Math.PI/2; desk.position.z=-0.2*k; const dg=new THREE.Group(); dg.rotation.y=0.29; dg.add(desk); pX.add(dg);\n"
    "    { const pot=new THREE.Mesh(new THREE.CylinderGeometry(0.13*k,0.1*k,0.22*k,14),L(0xc98b5e)); pot.position.set(-1.15*k,0.11*k,-0.45*k); pX.add(pot); for(let i=0;i<6;i++){ const an=i*1.05, lf=new THREE.Mesh(new THREE.SphereGeometry(0.08*k,10,8),L(i%2?0x5fa35a:0x6cc06a)); lf.scale.set(0.55,1.7,0.55); lf.position.set((-1.15+Math.cos(an)*0.07)*k,(0.36+(i%2)*0.05)*k,(-0.45+Math.sin(an)*0.07)*k); lf.rotation.set(Math.sin(an)*0.55,0,-Math.cos(an)*0.55); pX.add(lf); }\n"
    "      B(0.42,0.025,0.56,L(0x6b8fc8),-1.0,0.0125,0.35).rotation.y=0.3; B(0.37,0.006,0.5,L(0xfbf6ee),-1.0,0.028,0.35).rotation.y=0.3; B(0.025,0.025,0.4,L(0xe2b04a),-0.7,0.0125,0.42).rotation.y=0.5; }")
rep("E('rgba(255,255,255,.5)',248,40,8,6); R('#5fb35a',290,96,6,30); E('#6cc06a',293,92,14,10); }",
    "E('rgba(255,255,255,.5)',248,40,8,6); }")

# ---- yarn: a bigger, wound yarn ball; no hanging lamp in this one ----
rep("roomBits(x,R,E,165,{plant:290}); E(rug,160,200,130,26); },",
    "roomBits(x,R,E,165,{plant:290,k:0}); E(rug,160,200,130,26); },")
rep("fg:(x,R,E)=>{ x.strokeStyle='#e0507a'; x.lineWidth=2; x.beginPath(); x.moveTo(196,196); x.bezierCurveTo(170,230,120,205,80,226); x.bezierCurveTo(60,236,40,222,20,232); x.stroke(); E('#e0507a',203,186,15,15); x.strokeStyle='#b83a60'; x.lineWidth=1.4; for(let i=0;i<5;i++){ x.beginPath(); x.arc(203,186,13,i*1.3,i*1.3+1.9); x.stroke(); } E('rgba(255,255,255,.35)',198,180,4,3); } },",
    "fg:(x,R,E)=>{ const yc=pick(['#e0507a','#7fb2e5','#e9a35a','#a77bc4']), bx=226, by=190, r=22; x.strokeStyle=yc; x.lineWidth=2.2; x.lineCap='round'; x.beginPath(); x.moveTo(bx-16,by+15); x.bezierCurveTo(170,234,120,206,80,226); x.bezierCurveTo(60,236,40,222,20,232); x.stroke();\n"
    "      E('rgba(60,35,18,.2)',bx-2,by+r-2,r+5,5); E(yc,bx,by,r,r); x.save(); x.beginPath(); x.arc(bx,by,r,0,7); x.clip(); x.strokeStyle='rgba(0,0,0,.2)'; x.lineWidth=1.3; for(let i=0;i<7;i++){ x.beginPath(); x.ellipse(bx,by,r*1.02,r*0.36,i*0.45+0.2,0,7); x.stroke(); } x.strokeStyle='rgba(255,255,255,.3)'; for(let i=0;i<5;i++){ x.beginPath(); x.ellipse(bx-1,by-1,r*0.92,r*0.28,-i*0.6-0.3,0,7); x.stroke(); }\n"
    "      const sg=x.createRadialGradient(bx+8,by-8,2,bx,by,r); sg.addColorStop(0,'rgba(255,255,255,.28)'); sg.addColorStop(0.55,'rgba(255,255,255,0)'); sg.addColorStop(1,'rgba(0,0,0,.28)'); x.fillStyle=sg; x.fillRect(bx-r,by-r,r*2,r*2); x.restore(); x.lineCap='butt'; } },")

# ---- stretch: the long front stretch, seen from the side ----
rep("stretch:{pose:(a,sc,cam)=>{ cardPose(a,'flop',false,1.57,c=>{ c.head.rotation.x=-0.5; }); cam([0.1,2.4,1.5],[0,0.1,0.05]); return [10,20,300,200]; },\n"
    "    bg:(x,R,E,wall,rug)=>{ R('#d9b48a',0,0,320,240); x.strokeStyle='rgba(90,60,35,.16)'; x.lineWidth=1.5; for(let yy=10;yy<240;yy+=22){ x.beginPath(); x.moveTo(0,yy); x.lineTo(320,yy); x.stroke(); } E(rug,160,125,150,92); E('rgba(255,255,255,.22)',160,125,112,66); x.fillStyle='rgba(255,236,170,.30)'; x.beginPath(); x.moveTo(0,40); x.lineTo(150,0); x.lineTo(320,150); x.lineTo(130,240); x.lineTo(0,240); x.fill(); } },",
    "stretch:{pose:(a,sc,cam)=>{ cardPose(a,'idle',false,1.57,c=>{ c.cardBow=true; c.stretchKind='bow'; for(let i=0;i<30;i++){ c.stretch=0.9; animateCat(c,0.05,W.time+i*0.05); } c.cardBow=false; c.stretch=0; }); cam([0.3,0.75,3.0],[0,0.3,0]); return [20,40,280,210]; },\n"
    "    bg:(x,R,E,wall,rug)=>{ R(wall,0,0,320,240); roomBits(x,R,E,150,{plant:296,k:0}); E(rug,160,200,140,24); E('rgba(255,255,255,.2)',160,200,104,16); x.fillStyle='rgba(255,236,170,.22)'; x.beginPath(); x.moveTo(320,60); x.lineTo(320,240); x.lineTo(150,240); x.lineTo(230,150); x.fill(); } },")
rep("    if(c.stretchKind==='bow'){ rx=lerp(rx,0.42,k2); coreY=lerp(coreY,0.36,k2); hx=lerp(hx,-0.5,k2); legA=legA.map((v,i)=>lerp(v,i<2?-1.25:-0.42,k2)); tailUp=lerp(tailUp,1.3,k2); eye=Math.min(eye,1-0.7*k2); }",
    "    if(c.stretchKind==='bow'){ rx=lerp(rx,0.42,k2); coreY=lerp(coreY,0.36,k2); hx=lerp(hx,-0.5,k2); legA=legA.map((v,i)=>lerp(v,i<2?-1.25:-0.42,k2)); tailUp=lerp(tailUp,1.3,k2); eye=Math.min(eye,1-0.7*k2); if(c.cardBow){ legA[0]=legA[1]=-1.62; rx=0.5; coreY=0.33; } } /* the photo: front legs all the way out */")

# ---- tv: the grass stays inside the screen ----
rep("R('#bfe8f7',102,30,138,80); E('#8fd17d',171,108,80,14);",
    "R('#bfe8f7',102,30,138,80); x.save(); x.beginPath(); x.rect(102,30,138,80); x.clip(); E('#8fd17d',171,112,90,16); x.restore();")

# ---- bag: the cat sits inside it ----
rep("E('#f2a65a',230,112,10,8); E('#e8c35a',252,110,14,6); R('#7fae78',270,96,6,22); },",
    "E('#f2a65a',230,112,10,8); E('#e8c35a',252,110,14,6); R('#7fae78',270,96,6,22);\n"
    "      x.fillStyle='#9c7443'; x.beginPath(); x.moveTo(92,108); for(let i=1;i<=8;i++)x.lineTo(92+i*17,i%2?102:110); x.lineTo(228,200); x.lineTo(92,200); x.fill(); x.fillStyle='#b88d58'; x.beginPath(); x.moveTo(92,108); x.lineTo(84,160); x.lineTo(96,160); x.fill(); x.beginPath(); x.moveTo(228,108); x.lineTo(236,160); x.lineTo(224,160); x.fill(); },")
rep("fg:(x,R,E)=>{ x.fillStyle='#c9a06a'; x.beginPath(); x.moveTo(88,128); x.lineTo(232,128); x.lineTo(240,226); x.lineTo(80,226); x.fill(); x.fillStyle='#b88d58'; x.beginPath(); x.moveTo(88,128); x.lineTo(110,140); x.lineTo(210,140); x.lineTo(232,128); x.fill(); x.strokeStyle='rgba(90,60,35,.25)'; x.lineWidth=1.5; for(const xx of [120,160,200]){ x.beginPath(); x.moveTo(xx,142); x.lineTo(xx+2,224); x.stroke(); } R('rgba(255,255,255,.18)',100,170,40,22); } },",
    "fg:(x,R,E)=>{ x.fillStyle='#c9a06a'; x.beginPath(); x.moveTo(84,160); for(let i=1;i<=10;i++)x.lineTo(84+i*15.2,i%2?155:161); x.lineTo(242,226); x.lineTo(78,226); x.fill(); R('rgba(0,0,0,.10)',82,161,158,4); x.strokeStyle='rgba(90,60,35,.25)'; x.lineWidth=1.5; for(const xx of [120,160,200]){ x.beginPath(); x.moveTo(xx,166); x.lineTo(xx+2,224); x.stroke(); } R('rgba(255,255,255,.18)',100,180,40,22); E('rgba(0,0,0,.10)',160,228,86,5); } },")

# ---- toilet: drinking from it, seen from the side, front paws on the rim, head in the bowl; the fountain small behind ----
rep("toilet:{pose:(a,sc,cam)=>{ a.g.position.y=0.62*sc; cardPose(a,'idle',true,1.2,c=>{ c.head.rotation.set(0.75,0,0); }); cam([1.4,1.6,2.8],[0,0.75,0]); return [70,10,190,150]; },",
    "toilet:{pose:(a,sc,cam)=>{ cardPose(a,'scratch',false,-1.57,c=>{ c.head.rotation.set(1.3,0,0); }); cam([0,0.75,3.2],[0,0.6,0]); return [60,30,200,180]; },")
rep("      R('#fbfbf8',126,40,92,56); R('#e9ece9',126,90,92,6); R('#fbfbf8',120,36,104,8); E('#fbfbf8',170,128,58,22); R('#fbfbf8',140,128,60,44); E('#dfe6e8',170,126,46,15); E('#9fd3e8',170,128,36,10); E('rgba(0,0,0,.08)',170,186,52,8);\n"
    "      R('#7fb2e5',24,150,70,26); E('#7fb2e5',59,150,35,9); E('#bfe0ff',59,148,28,6); R('#cfe9f5',54,118,10,30); E('#9fd3e8',59,116,12,6); for(const [dx,dy] of [[-16,-22],[16,-30],[0,-38],[22,-12]]){ x.fillStyle='rgba(255,255,255,.9)'; x.beginPath(); const sx=59+dx, sy=130+dy; x.moveTo(sx,sy-5); x.lineTo(sx+1.5,sy-1.5); x.lineTo(sx+5,sy); x.lineTo(sx+1.5,sy+1.5); x.lineTo(sx,sy+5); x.lineTo(sx-1.5,sy+1.5); x.lineTo(sx-5,sy); x.lineTo(sx-1.5,sy-1.5); x.fill(); } } },",
    "      x.save(); x.translate(286,176); x.scale(0.55,0.55); x.translate(-59,-150); R('#7fb2e5',24,150,70,26); E('#7fb2e5',59,150,35,9); E('#bfe0ff',59,148,28,6); R('#cfe9f5',54,118,10,30); E('#9fd3e8',59,116,12,6); for(const [dx,dy] of [[-16,-22],[16,-30],[0,-38],[22,-12]]){ x.fillStyle='rgba(255,255,255,.9)'; x.beginPath(); const sx=59+dx, sy=130+dy; x.moveTo(sx,sy-5); x.lineTo(sx+1.5,sy-1.5); x.lineTo(sx+5,sy); x.lineTo(sx+1.5,sy+1.5); x.lineTo(sx,sy+5); x.lineTo(sx-1.5,sy+1.5); x.lineTo(sx-5,sy); x.lineTo(sx-1.5,sy-1.5); x.fill(); } x.restore(); E('rgba(0,0,0,.08)',286,192,24,4);\n"
    "      R('#fbfbf8',26,66,58,80); R('#e9ece9',26,140,58,6); R('#ffffff',22,62,66,8); R('#c9ced2',70,74,10,4); R('#f1f3f1',84,52,12,90); R('rgba(0,0,0,.06)',92,52,4,90); R('#e9ece9',84,134,124,6); },\n"
    "    fg:(x,R,E)=>{ x.fillStyle='#fbfbf8'; x.beginPath(); x.moveTo(80,140); x.lineTo(206,140); x.quadraticCurveTo(204,178,160,188); x.lineTo(152,206); x.lineTo(106,206); x.lineTo(102,188); x.quadraticCurveTo(80,176,80,140); x.fill(); R('#ffffff',80,137,128,6); R('rgba(0,0,0,.06)',80,143,128,3); x.strokeStyle='rgba(0,0,0,.08)'; x.lineWidth=3; x.beginPath(); x.moveTo(204,146); x.quadraticCurveTo(200,178,160,188); x.stroke(); E('rgba(0,0,0,.09)',130,208,52,5); } },")

# ---- tp: wider paper, a bigger roll, a little shading and an embossed pattern ----
rep("    fg:(x,R,E)=>{ const strip=(pts,w)=>{ x.strokeStyle='rgba(0,0,0,.12)'; x.lineWidth=w+3; x.lineCap='round'; const path=(o)=>{",
    "    fg:(x,R,E)=>{ const strip=(pts,w)=>{ w*=1.45; x.strokeStyle='rgba(0,0,0,.12)'; x.lineWidth=w+3; x.lineCap='round'; const path=(o)=>{")
rep("path(2); x.strokeStyle='#fdfdfb'; x.lineWidth=w; path(0); };",
    "path(2); x.strokeStyle='#fdfdfb'; x.lineWidth=w; path(0); x.strokeStyle='rgba(150,160,165,.18)'; x.lineWidth=w*0.35; path(w*0.18); x.strokeStyle='#fdfdfb'; x.lineWidth=w*0.55; path(-w*0.08); x.setLineDash([2,5]); x.strokeStyle='rgba(160,170,175,.45)'; x.lineWidth=1.2; path(0); x.setLineDash([]); };")
rep("E('#fdfdfb',262,118,12,9); E('#c9a06a',262,118,4,4);",
    "E('rgba(0,0,0,.12)',264,122,18,13); E('#fdfdfb',262,118,17,13); E('rgba(150,160,165,.25)',262,118,12,9); E('#fdfdfb',261,117,11,8); E('#c9a06a',262,118,5,5);")

# ---- door: jumping straight up at the red dot ----
rep("door:{pose:(a,sc,cam)=>{ a.g.position.y=0.55*sc; cardPose(a,'pounce',false,Math.PI+0.2);",
    "door:{pose:(a,sc,cam)=>{ a.g.position.y=0.3*sc; cardPose(a,'scratch',false,Math.PI+0.5);")

# ---- sink: sitting right in it, sideways ----
rep("sink:{pose:(a,sc,cam)=>{ a.g.position.y=0.5*sc; cardPose(a,'sleep',false,0.5);",
    "sink:{pose:(a,sc,cam)=>{ a.g.position.y=0.5*sc; cardPose(a,'idle',true,1.57);")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')

# ---- round 2 tweaks ----
s = io.open(P, encoding='utf-8').read()
rep("  else { cardPose(a,'idle',true,0.6); camAt([1.5,1.0,2.5],[0,0.5,0]); }",
    "  else { cardPose(a,'idle',true,0.6); camAt([1.5,1.0,2.5],[0,0.5,0]); }\n  if(window.__cardExtra&&window.__cardExtra[scene])window.__cardExtra[scene](a,sc,camAt); /* test hook: pose tuning */")
rep("roomBits(x,R,E,170,{plant:scene==='pillow'?null:40});", "roomBits(x,R,E,170,{plant:scene==='pillow'?null:40,k:Math.floor(Math.random()*2)});")
rep("    else { x.save(); x.translate(212,0);", "    else { x.save(); if(!o.lampLeft)x.translate(212,0);")
rep("roomBits(x,R,E,120,{k:2,noFloor:false});", "roomBits(x,R,E,120,{k:2,noFloor:false,lampLeft:true});")
rep("door:{pose:(a,sc,cam)=>{ a.g.position.y=0.3*sc; cardPose(a,'scratch',false,Math.PI+0.5);",
    "door:{pose:(a,sc,cam)=>{ cardPose(a,'scratch',false,Math.PI+0.5,c=>{ c.g.position.y=0.3*sc; });")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok2')

# ---- round 3: chosen poses; a photo pose ignores what the cat was doing in the game ----
s = io.open(P, encoding='utf-8').read()
rep("function cardPose(c,state,sit,rotY,extra){ c.state=state;", "function cardPose(c,state,sit,rotY,extra){ c.speed=0; c.gaze=0; c.beg=0; c.elev=0; c.stretch=0; c.shake=0; c.hopT=0; c.state=state;")
rep("toilet:{pose:(a,sc,cam)=>{ cardPose(a,'scratch',false,-1.57,c=>{ c.head.rotation.set(1.3,0,0); });",
    "toilet:{pose:(a,sc,cam)=>{ cardPose(a,'scratch',false,-1.57,c=>{ c.head.rotation.set(1.2,0,0); c.core.rotation.x=-0.6; });")
rep("door:{pose:(a,sc,cam)=>{ cardPose(a,'scratch',false,Math.PI+0.5,c=>{ c.g.position.y=0.3*sc; });",
    "door:{pose:(a,sc,cam)=>{ cardPose(a,'scratch',false,Math.PI+1.2); a.g.position.y=0.45*sc;")
rep("toilet:[240,206,1],door:[165,206,1,0],", "toilet:[215,206,0.75],door:[175,206,1,0],")
rep("sink:[160,176,1]}", "sink:[160,184,1]}")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok3')
