# v417: family photos, round 4 (from review round 3): small fixes
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:80])
    s = s.replace(old, new)


# dresser: the cat sits down on the top; door: the cat under the dot; sink: a bigger cat, centred; sofa: sprawled in the middle
rep("dresser:[150,114,1],", "dresser:[150,118,1],")
rep("door:[175,206,1,0],", "door:[164,206,1,0],")
rep("sink:[160,184,1]}", "sink:[150,186,1.2]}")
rep("sofa:[236,150,0.72],", "sofa:[160,152,0.95],")
rep("sofa:{pose:(a,sc,cam)=>{ a.g.position.y=0.42*sc; cardPose(a,'sleep',false,0.6);",
    "sofa:{pose:(a,sc,cam)=>{ a.g.position.y=0.42*sc; cardPose(a,'flop',false,1.57);")
rep("E('rgba(40,30,40,.13)',238,151,40,6); } },", "E('rgba(40,30,40,.13)',160,153,78,7); } },")

# carpet: two cats get the wider render too (ears and tail were clipped)
rep("if(CARD_PAD.has(scene)&&cats.length===1){", "if(CARD_PAD.has(scene)){")
rep("const CARD_PAD=new Set(['sunny',", "const CARD_PAD=new Set(['carpet','sunny',")

# window: the grass outside stays inside the glass
rep("R('#bfe8f7',70,24,200,150); E('#8fd17d',170,170,140,40);",
    "R('#bfe8f7',70,24,200,150); x.save(); x.beginPath(); x.rect(70,24,200,150); x.clip(); E('#8fd17d',170,186,150,30); E('#7fc36e',110,180,60,16); x.restore();")

# dinner: the tablecloth lines run back toward a far point
rep("x.strokeStyle='rgba(200,107,107,.35)'; x.lineWidth=3; for(let i=0;i<8;i++){ x.beginPath(); x.moveTo(i*44,112); x.lineTo(i*44,240); x.stroke(); x.beginPath(); x.moveTo(0,130+i*16); x.lineTo(320,130+i*16); x.stroke(); }",
    "x.strokeStyle='rgba(200,107,107,.35)'; x.lineWidth=3; for(let i=-3;i<11;i++){ const xb=i*44; x.beginPath(); x.moveTo(160+(xb-160)*0.848,112); x.lineTo(xb,240); x.stroke(); } for(let i=0,yy=126;yy<240;i++,yy+=13+i*0.9){ x.lineWidth=2.4+i*0.15; x.beginPath(); x.moveTo(0,yy); x.lineTo(320,yy); x.stroke(); }")

# blanket: no half-hidden lamp behind the headboard
rep("roomBits(x,R,E,120,{k:2,noFloor:false,lampLeft:true});", "roomBits(x,R,E,120,{wall:false,noFloor:false});")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')

# ---- sofa, tuned: sprawled on its side along the seat, seen a little from above ----
s = io.open(P, encoding='utf-8').read()
rep("sofa:[160,152,0.95],", "sofa:[175,126,0.9],")
rep("cardPose(a,'flop',false,1.57); cam([0.9,1.5,2.4],[0,0.55,0]);", "cardPose(a,'flop',false,1.75); cam([0.2,2.2,2.2],[0,0.5,0]);")
rep("E('rgba(40,30,40,.13)',160,153,78,7); } },", "E('rgba(40,30,40,.13)',170,148,82,7); } },")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok2')
