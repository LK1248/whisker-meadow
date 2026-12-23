# v412: family photos: rooms get a lived-in look (wall shading, floorboards, skirting, pictures, shelves, plants, lamps),
# five new everyday scenes, and after 5 adoptions some silly ones (toilet drinking, toilet paper, laser at the door,
# the fridge, the dinner table, hiding under the blanket, the sink)
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:70])
    s = s.replace(old, new)


CARD2 = r"""
// ---- family photos: more scenes; the silly ones only after a few adoptions ----
const SILLY=new Set(['toilet','tp','door','fridge','dinner','blanket','sink']), SILLY_FROM=5;
Object.assign(CARD_SCENES,{
  yarn:{line:(n)=>`${n} vs. the yarn ball. The yarn ball never stood a chance.`},
  stretch:{line:(n)=>`${n} does the long stretch every morning. Then naps.`},
  sofa:{line:(n)=>`${n} claimed the sofa. We sit on the floor now.`},
  tv:{line:(n)=>`${n} found the bird channel. We don't get the remote back.`},
  bag:{line:(n)=>`We went grocery shopping. ${n} kept the bag.`},
  toilet:{line:(n)=>`We bought ${n} a fancy water fountain. ${n} prefers the toilet.`},
  tp:{line:(n)=>`${n} redecorated the bathroom. Very proud of it.`},
  door:{line:(n)=>`${n} is sure the red dot lives behind the door.`},
  fridge:{line:(n)=>`${n} hears the fridge open from three rooms away.`},
  dinner:{line:(n)=>`${n} knows it's against the house rules. Cuteness always wins.`},
  blanket:{line:(n)=>`${n} is very well hidden. Nobody tell ${n} about the tail.`},
  sink:{line:(n)=>`${n} has a bed, a sofa and a basket. ${n} chose the sink.`}});
// a lived-in room: soft light from the left, floorboards, skirting, and a few things on the wall (a bit hand-made, not polished)
function roomBits(x,R,E,fy,o){ o=o||{}; const sh=x.createLinearGradient(0,0,320,0); sh.addColorStop(0,'rgba(255,240,210,.18)'); sh.addColorStop(1,'rgba(70,45,25,.16)'); x.fillStyle=sh; x.fillRect(0,0,320,fy);
  const cg=x.createLinearGradient(0,0,0,fy); cg.addColorStop(0,'rgba(70,45,25,.10)'); cg.addColorStop(0.25,'rgba(70,45,25,0)'); x.fillStyle=cg; x.fillRect(0,0,320,fy);
  if(!o.noFloor){ const fl=o.floor||'#d9b48a'; R(fl,0,fy,320,240-fy); x.strokeStyle='rgba(90,60,35,.16)'; x.lineWidth=1.5; for(let yy=fy+9,k=0;yy<240;yy+=9+k*2.2,k++){ x.beginPath(); x.moveTo(0,yy); x.lineTo(320,yy); x.stroke(); for(let j=0;j<4;j++){ const xx=((k*97+j*83)%300)+10; x.beginPath(); x.moveTo(xx,yy); x.lineTo(xx-2,Math.min(240,yy+9+k*2.2)); x.stroke(); } }
    const fg=x.createLinearGradient(0,fy,0,240); fg.addColorStop(0,'rgba(60,35,18,.16)'); fg.addColorStop(1,'rgba(60,35,18,0)'); x.fillStyle=fg; x.fillRect(0,fy,320,24); }
  R('#f6efe3',0,fy-7,320,7); R('rgba(0,0,0,.10)',0,fy-1,320,2);
  if(o.wall!==false){ const k=o.k??Math.floor(Math.random()*3);
    if(k===0){ R('#8a6446',22,26,54,42); R(pick(['#bfe0f2','#f4d7a8','#d8ecc8']),27,31,44,32); E('#e9c46a',58,40,5,5); x.fillStyle='#7fae78'; x.beginPath(); x.moveTo(27,63); x.lineTo(44,45); x.lineTo(58,63); x.fill(); x.fillStyle='rgba(0,0,0,.10)'; x.fillRect(24,68,54,3); }
    else if(k===1){ R('#b78657',14,70,86,6); for(let i=0;i<6;i++)R(['#c86b6b','#6b8fc8','#e2b04a','#7fae78','#a77bc4','#e58fb5'][i],20+i*9,48+(i%2)*4,7,22-(i%2)*4); R('#e9e1d3',80,56,12,14); E('#6cc06a',86,50,9,7); R('rgba(0,0,0,.12)',14,76,86,3); }
    else { x.strokeStyle='#8a6446'; x.lineWidth=2; x.beginPath(); x.moveTo(50,0); x.lineTo(50,30); x.stroke(); x.fillStyle='#f2c879'; x.beginPath(); x.moveTo(34,46); x.lineTo(66,46); x.lineTo(58,30); x.lineTo(42,30); x.fill(); E('rgba(255,232,160,.35)',50,60,40,22); } }
  if(o.plant){ const px=o.plant; R('#c98b5e',px-11,fy-20,22,20); R('#b07648',px-12,fy-22,24,4); x.fillStyle='#5fa35a'; for(let i=0;i<5;i++){ x.beginPath(); x.ellipse(px+(i-2)*6,fy-34-(i%2)*8,5,13,(i-2)*0.35,0,7); x.fill(); } } }
const CARD2={
  yarn:{pose:(a,sc,cam)=>{ cardPose(a,'idle',true,0.9,c=>{ c.bat=0.5; animateCat(c,0.02,W.time); }); cam([1.3,1.1,2.6],[0,0.45,0]); return [30,24,240,180]; },
    bg:(x,R,E,wall,rug)=>{ R(wall,0,0,320,240); roomBits(x,R,E,165,{plant:290}); E(rug,160,200,130,26); },
    fg:(x,R,E)=>{ x.strokeStyle='#e0507a'; x.lineWidth=2; x.beginPath(); x.moveTo(225,196); x.bezierCurveTo(180,230,120,205,80,226); x.bezierCurveTo(60,236,40,222,20,232); x.stroke(); E('#e0507a',232,186,15,15); x.strokeStyle='#b83a60'; x.lineWidth=1.4; for(let i=0;i<5;i++){ x.beginPath(); x.arc(232,186,13,i*1.3,i*1.3+1.9); x.stroke(); } E('rgba(255,255,255,.35)',227,180,4,3); } },
  stretch:{pose:(a,sc,cam)=>{ cardPose(a,'flop',false,1.57,c=>{ c.head.rotation.x=-0.5; }); cam([0.1,2.4,1.5],[0,0.1,0.05]); return [10,20,300,200]; },
    bg:(x,R,E,wall,rug)=>{ R('#d9b48a',0,0,320,240); x.strokeStyle='rgba(90,60,35,.16)'; x.lineWidth=1.5; for(let yy=10;yy<240;yy+=22){ x.beginPath(); x.moveTo(0,yy); x.lineTo(320,yy); x.stroke(); } E(rug,160,125,150,92); E('rgba(255,255,255,.22)',160,125,112,66); x.fillStyle='rgba(255,236,170,.30)'; x.beginPath(); x.moveTo(0,40); x.lineTo(150,0); x.lineTo(320,150); x.lineTo(130,240); x.lineTo(0,240); x.fill(); } },
  sofa:{pose:(a,sc,cam)=>{ a.g.position.y=0.42*sc; cardPose(a,'sleep',false,0.6); cam([0.9,1.5,2.4],[0,0.55,0]); return [50,34,220,165]; },
    bg:(x,R,E,wall)=>{ R(wall,0,0,320,240); roomBits(x,R,E,178,{k:0}); const so=pick(['#7f9ccf','#c98a8a','#8fb38a','#c9a36b']); R(so,18,70,284,96); R('rgba(0,0,0,.10)',18,150,284,16); R(so,6,96,36,90); R(so,278,96,36,90); R('rgba(255,255,255,.12)',18,70,284,8); R('rgba(0,0,0,.14)',158,74,4,70); R(so,30,140,260,40); R('rgba(255,255,255,.10)',30,140,260,6); R('#6b4c34',26,182,10,14); R('#6b4c34',284,182,10,14); E('#f3e6cf',62,124,22,16); E('rgba(0,0,0,.08)',62,128,20,10); } },
  tv:{pose:(a,sc,cam)=>{ cardPose(a,'watch',true,Math.PI+0.35); cam([0.6,0.8,2.4],[0,0.5,0]); return [70,70,190,145]; },
    bg:(x,R,E,wall,rug)=>{ R(wall,0,0,320,240); roomBits(x,R,E,172,{wall:false,plant:30}); R('#3a3a42',96,24,150,92); R('#bfe8f7',102,30,138,80); E('#8fd17d',171,108,80,14); R('#8a6446',148,62,46,4); E('#c86b6b',160,55,8,6); E('#c86b6b',168,52,4,4); E('#e2b04a',172,52,2,1.4); R('#6b4c34',140,116,62,8); R('#6b4c34',100,150,142,10); E(rug,170,212,130,22); x.fillStyle='rgba(191,232,247,.18)'; x.beginPath(); x.moveTo(102,110); x.lineTo(240,110); x.lineTo(290,200); x.lineTo(60,200); x.fill(); } },
  bag:{pose:(a,sc,cam)=>{ a.g.position.y=0.05*sc; cardPose(a,'idle',true,0.35); cam([1.2,1.1,2.6],[0,0.5,0]); return [60,30,200,150]; },
    bg:(x,R,E,wall)=>{ R(wall,0,0,320,240); roomBits(x,R,E,170,{k:1,floor:'#e3d3b8'}); R('#efe6d6',200,120,110,50); R('#d8c9b0',200,118,110,6); E('#f2a65a',230,112,10,8); E('#e8c35a',252,110,14,6); R('#7fae78',270,96,6,22); },
    fg:(x,R,E)=>{ x.fillStyle='#c9a06a'; x.beginPath(); x.moveTo(88,128); x.lineTo(232,128); x.lineTo(240,226); x.lineTo(80,226); x.fill(); x.fillStyle='#b88d58'; x.beginPath(); x.moveTo(88,128); x.lineTo(110,140); x.lineTo(210,140); x.lineTo(232,128); x.fill(); x.strokeStyle='rgba(90,60,35,.25)'; x.lineWidth=1.5; for(const xx of [120,160,200]){ x.beginPath(); x.moveTo(xx,142); x.lineTo(xx+2,224); x.stroke(); } R('rgba(255,255,255,.18)',100,170,40,22); } },
  toilet:{pose:(a,sc,cam)=>{ a.g.position.y=0.62*sc; cardPose(a,'idle',true,1.2,c=>{ c.head.rotation.set(0.75,0,0); }); cam([1.4,1.6,2.8],[0,0.75,0]); return [70,10,190,150]; },
    bg:(x,R,E)=>{ R('#e8f1f4',0,0,320,240); x.strokeStyle='rgba(120,150,165,.25)'; x.lineWidth=1; for(let yy=10;yy<168;yy+=20){ x.beginPath(); x.moveTo(0,yy); x.lineTo(320,yy); x.stroke(); } for(let xx=10;xx<320;xx+=20){ x.beginPath(); x.moveTo(xx,0); x.lineTo(xx,168); x.stroke(); } roomBits(x,R,E,170,{wall:false,floor:'#cfd8dc'});
      R('#fbfbf8',126,40,92,56); R('#e9ece9',126,90,92,6); R('#fbfbf8',120,36,104,8); E('#fbfbf8',170,128,58,22); R('#fbfbf8',140,128,60,44); E('#dfe6e8',170,126,46,15); E('#9fd3e8',170,128,36,10); E('rgba(0,0,0,.08)',170,186,52,8);
      R('#7fb2e5',24,150,70,26); E('#7fb2e5',59,150,35,9); E('#bfe0ff',59,148,28,6); R('#cfe9f5',54,118,10,30); E('#9fd3e8',59,116,12,6); for(const [dx,dy] of [[-16,-22],[16,-30],[0,-38],[22,-12]]){ x.fillStyle='rgba(255,255,255,.9)'; x.beginPath(); const sx=59+dx, sy=130+dy; x.moveTo(sx,sy-5); x.lineTo(sx+1.5,sy-1.5); x.lineTo(sx+5,sy); x.lineTo(sx+1.5,sy+1.5); x.lineTo(sx,sy+5); x.lineTo(sx-1.5,sy+1.5); x.lineTo(sx-5,sy); x.lineTo(sx-1.5,sy-1.5); x.fill(); } } },
  tp:{pose:(a,sc,cam)=>{ cardPose(a,'flop',false,0.3); cam([0.3,1.9,2.6],[0,0.25,0]); return [40,40,240,180]; },
    bg:(x,R,E)=>{ R('#e8f1f4',0,0,320,240); x.strokeStyle='rgba(120,150,165,.22)'; x.lineWidth=1; for(let yy=10;yy<100;yy+=20){ x.beginPath(); x.moveTo(0,yy); x.lineTo(320,yy); x.stroke(); } roomBits(x,R,E,100,{wall:false,floor:'#cfd8dc'}); R('#b9c2c6',36,30,30,5); E('#c9a06a',51,42,8,8); E('#a77d4a',51,42,3,3); },
    fg:(x,R,E)=>{ const strip=(pts,w)=>{ x.strokeStyle='rgba(0,0,0,.12)'; x.lineWidth=w+3; x.lineCap='round'; x.beginPath(); x.moveTo(pts[0][0]+2,pts[0][1]+3); for(let i=1;i<pts.length;i++)x.lineTo(pts[i][0]+2,pts[i][1]+3); x.stroke(); x.strokeStyle='#fdfdfb'; x.lineWidth=w; x.beginPath(); x.moveTo(...pts[0]); for(let i=1;i<pts.length;i++)x.lineTo(...pts[i]); x.stroke(); };
      strip([[51,50],[60,90],[90,120],[70,160],[110,190],[160,170],[200,200],[250,180],[300,210]],9); strip([[30,230],[80,200],[130,215],[150,150],[190,130],[230,150],[260,120]],8); strip([[200,236],[230,212],[280,226],[316,196]],8); E('#fdfdfb',262,118,12,9); E('#c9a06a',262,118,4,4); x.lineCap='butt'; } },
  door:{pose:(a,sc,cam)=>{ a.g.position.y=0.55*sc; cardPose(a,'pounce',false,Math.PI+0.2); cam([0.7,0.9,2.9],[0,0.8,0]); return [80,14,180,140]; },
    bg:(x,R,E,wall)=>{ R(wall,0,0,320,240); roomBits(x,R,E,190,{wall:false,plant:290}); R('#a77b52',110,0,110,190); R('#8a6446',104,0,6,190); R('#8a6446',220,0,6,190); R('rgba(0,0,0,.08)',122,14,86,70); R('rgba(0,0,0,.08)',122,96,86,80); E('#e2b04a',206,110,5,5); E('rgba(255,40,40,.35)',168,52,10,10); E('#ff3030',168,52,4,4); E('#fff',167,51,1.4,1.4); for(let i=0;i<4;i++){ x.strokeStyle='rgba(255,255,255,.35)'; x.lineWidth=1.5; x.beginPath(); x.moveTo(132+i*16,170); x.lineTo(126+i*16,182); x.stroke(); } E('rgba(0,0,0,.14)',165,206,40,7); } },
  fridge:{pose:(a,sc,cam)=>{ cardPose(a,'idle',true,0.25); cam([0.9,1.0,3.0],[0,0.5,0]); return [100,92,120,90]; },
    bg:(x,R,E,wall)=>{ R(wall,0,0,320,240); roomBits(x,R,E,200,{wall:false,floor:'#e3d3b8'}); R('#f4f6f7',78,6,164,194); R('#dde3e6',78,6,164,4); R('#e7f6ff',90,18,140,176); E('rgba(255,255,230,.55)',160,30,60,16); R('#cfe2ee',90,70,140,4); R('#cfe2ee',90,126,140,4); R('#cfe2ee',90,180,140,4);
      R('#ffffff',100,34,18,34); R('#7fb2e5',100,40,18,8); x.fillStyle='#ffd36b'; x.beginPath(); x.moveTo(130,68); x.lineTo(160,68); x.lineTo(130,50); x.fill(); E('#e58fb5',190,58,14,10); E('#8fd17d',214,60,10,8); x.fillStyle='#9fb4c8'; x.beginPath(); x.ellipse(118,116,20,8,0,0,7); x.fill(); x.beginPath(); x.moveTo(98,116); x.lineTo(86,108); x.lineTo(86,124); x.fill(); E('#f2a65a',200,114,16,10); },
    fg:(x,R,E)=>{ x.fillStyle='#eef1f2'; x.beginPath(); x.moveTo(242,6); x.lineTo(312,26); x.lineTo(312,214); x.lineTo(242,200); x.fill(); R('#cfd6da',300,80,4,60); for(const yy of [60,120,170]){ x.fillStyle='#dfe6e9'; x.beginPath(); x.moveTo(246,yy); x.lineTo(308,yy+12); x.lineTo(308,yy+18); x.lineTo(246,yy+6); x.fill(); } R('#fff',256,40,8,18); R('#e58fb5',268,44,6,12); } },
  dinner:{pose:(a,sc,cam)=>{ a.g.position.y=0.38*sc; cardPose(a,'idle',true,0.05,c=>{ c.head.rotation.set(0.25,0,0); }); cam([0.2,1.15,3.1],[0,0.85,0]); return [90,12,140,105]; },
    bg:(x,R,E,wall)=>{ R(wall,0,0,320,240); roomBits(x,R,E,150,{k:0}); R('#8a6446',120,40,80,90); R('#a77b52',126,46,68,78); E('rgba(255,232,160,.30)',160,20,90,30); x.strokeStyle='#8a6446'; x.lineWidth=2; x.beginPath(); x.moveTo(160,0); x.lineTo(160,10); x.stroke(); E('#f2c879',160,14,18,7); },
    fg:(x,R,E)=>{ R('#fbf6ee',0,112,320,128); R('rgba(0,0,0,.06)',0,112,320,6); x.strokeStyle='rgba(200,107,107,.35)'; x.lineWidth=3; for(let i=0;i<8;i++){ x.beginPath(); x.moveTo(i*44,112); x.lineTo(i*44,240); x.stroke(); x.beginPath(); x.moveTo(0,130+i*16); x.lineTo(320,130+i*16); x.stroke(); }
      E('#fff',160,146,40,13); E('#e9e1d3',160,146,30,9); x.fillStyle='#9fb4c8'; x.beginPath(); x.ellipse(160,145,18,6,0,0,7); x.fill(); x.beginPath(); x.moveTo(142,145); x.lineTo(132,139); x.lineTo(132,151); x.fill(); E('#fff',60,150,30,10); E('#e9a35a',60,148,16,5); E('#fff',262,150,30,10); E('#8fd17d',258,148,12,5); E('#e58f8f',268,147,8,4); R('#c9ced2',100,140,3,22); R('#c9ced2',216,140,3,22); R('rgba(255,255,255,.9)',228,120,10,26); E('rgba(200,107,107,.8)',233,121,5,3); } },
  blanket:{pose:(a,sc,cam)=>{ cardPose(a,'sleep',false,-1.57); cam([0.2,1.3,3.0],[0,0.25,0]); return [40,60,240,180]; },
    bg:(x,R,E,wall)=>{ R(wall,0,0,320,240); roomBits(x,R,E,120,{k:2,noFloor:false}); R('#8a6446',20,40,280,90); R('#a77b52',28,48,264,74); E('#fff',100,118,54,20); E('#eef3fb',100,114,44,13); },
    fg:(x,R,E)=>{ const bl=pick(['#e8b3c6','#a9c6e8','#c6dfb5','#f2d49a']); x.fillStyle=bl; x.beginPath(); x.moveTo(0,240); x.lineTo(0,150); x.quadraticCurveTo(40,128,90,134); x.quadraticCurveTo(150,92,206,128); x.quadraticCurveTo(232,140,236,150); x.lineTo(240,240); x.fill(); x.fillStyle='rgba(0,0,0,.10)'; x.beginPath(); x.moveTo(0,240); x.lineTo(0,200); x.quadraticCurveTo(120,180,240,214); x.lineTo(240,240); x.fill(); x.strokeStyle='rgba(255,255,255,.35)'; x.lineWidth=2; for(const xx of [60,120,180]){ x.beginPath(); x.moveTo(xx,150); x.quadraticCurveTo(xx+10,190,xx-4,236); x.stroke(); }
      x.fillStyle='#fbf6ee'; x.beginPath(); x.moveTo(236,150); x.lineTo(320,150); x.lineTo(320,240); x.lineTo(240,240); x.fill(); R('rgba(0,0,0,.06)',236,150,84,6); } },
  sink:{pose:(a,sc,cam)=>{ a.g.position.y=0.5*sc; cardPose(a,'sleep',false,0.5); cam([0.6,1.7,2.5],[0,0.6,0]); return [70,36,180,135]; },
    bg:(x,R,E)=>{ R('#eef3f1',0,0,320,240); x.strokeStyle='rgba(120,150,140,.22)'; x.lineWidth=1; for(let yy=10;yy<140;yy+=20){ x.beginPath(); x.moveTo(0,yy); x.lineTo(320,yy); x.stroke(); } R('#cfe9f5',100,6,120,64); R('#e7eef0',96,2,128,4); E('rgba(255,255,255,.5)',130,30,16,10); R('#c9ced2',156,92,8,26); E('#c9ced2',160,90,10,4); R('#f6efe3',0,140,320,100); E('#fbfbf8',160,152,92,30); E('#dfe6e8',160,148,76,22); R('#e58fb5',40,118,14,24); E('#fff',47,116,8,4); R('#7fae78',266,124,8,18); E('#6cc06a',270,120,12,8); },
    fg:(x,R,E)=>{ x.fillStyle='#fbfbf8'; x.beginPath(); x.moveTo(60,160); x.quadraticCurveTo(160,206,260,160); x.lineTo(270,182); x.quadraticCurveTo(160,232,50,182); x.fill(); R('#f6efe3',0,196,320,44); R('rgba(0,0,0,.06)',0,196,320,4); E('rgba(0,0,0,.06)',160,198,110,6); } }};
"""

# the new scenes and helpers go after CARD_ROOM
rep("const CARD_ROOM=1.1;", CARD2 + "const CARD_ROOM=1.1;")

# scene choice: silly scenes join after SILLY_FROM adoptions (and then often); a test hook can force a scene
rep("const seen=new Set(W.stat.cards||[]), pool=Object.keys(CARD_SCENES).filter(k=>k!=='carpet'), fresh=pool.filter(k=>!seen.has(k));\n  const scene=cats.length>1?'carpet':pick(fresh.length&&Math.random()<0.8?fresh:pool);",
    "const silly=W.homes.length>=SILLY_FROM&&Math.random()<0.45, seen=new Set(W.stat.cards||[]), pool=Object.keys(CARD_SCENES).filter(k=>k!=='carpet'&&SILLY.has(k)===silly), fresh=pool.filter(k=>!seen.has(k));\n  const scene=window.__cardForce||(cats.length>1?'carpet':pick(fresh.length&&Math.random()<0.8?fresh:pool));")

# poses
rep("  else { cardPose(a,'idle',true,0.6); camAt([1.5,1.0,2.5],[0,0.5,0]); }\n  if(!['box','laundry','window','selfie'].includes(scene))",
    "  else if(CARD2[scene]){ rect=CARD2[scene].pose(a,sc,camAt)||rect; }\n  else { cardPose(a,'idle',true,0.6); camAt([1.5,1.0,2.5],[0,0.5,0]); }\n  if(!['box','laundry','window','selfie','bag','fridge','dinner','blanket','sink','toilet'].includes(scene))")
# a cat in the air (jumping at the door) casts its shadow on the floor
rep("m.rotation.x=-Math.PI/2; m.position.set(c.g.position.x,c.g.position.y+0.004*sc,c.g.position.z);",
    "m.rotation.x=-Math.PI/2; m.position.set(c.g.position.x,(scene==='door'?0:c.g.position.y)+0.004*sc,c.g.position.z);")

# backgrounds: new scenes, and the old rooms get the lived-in look
rep("  else if(scene==='box'||scene==='laundry'||scene==='pillow'){ R(wall,0,0,320,240); R('#f1ece3',220,26,64,48); R(pick(['#f2a65a','#7fb2e5','#e58fb5']),226,32,52,36); R('#d9b48a',0,170,320,70); R('#efe6d6',0,164,320,7); E(rug,160,205,120,24);",
    "  else if(CARD2[scene])CARD2[scene].bg(x,R,E,wall,rug);\n  else if(scene==='box'||scene==='laundry'||scene==='pillow'){ R(wall,0,0,320,240); roomBits(x,R,E,170,{plant:scene==='pillow'?null:40}); R('#f1ece3',220,26,64,48); R(pick(['#f2a65a','#7fb2e5','#e58fb5']),226,32,52,36); E(rug,160,205,120,24);")
rep("  else { x.fillStyle=wall; x.fillRect(0,0,320,240); R('#fff',196,22,98,96);",
    "  else { x.fillStyle=wall; x.fillRect(0,0,320,240); roomBits(x,R,E,170,{k:1,plant:28}); R('#fff',196,22,98,96);")
rep("x.fillStyle='rgba(255,236,170,.45)'; x.beginPath(); x.moveTo(202,112); x.lineTo(288,112); x.lineTo(250,205); x.lineTo(140,205); x.fill(); R('#d9b48a',0,170,320,70); E(rug,160,205,120,24); }",
    "x.fillStyle='rgba(255,236,170,.45)'; x.beginPath(); x.moveTo(202,112); x.lineTo(288,112); x.lineTo(250,205); x.lineTo(140,205); x.fill(); E(rug,160,205,120,24); }")
rep("  else if(scene==='window'){ R(wall,0,0,320,240);", "  else if(scene==='window'){ R(wall,0,0,320,240); roomBits(x,R,E,198,{wall:false});")

# foregrounds
rep("  // foreground props\n", "  // foreground props\n  if(CARD2[scene]&&CARD2[scene].fg)CARD2[scene].fg(x,R,E);\n")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
