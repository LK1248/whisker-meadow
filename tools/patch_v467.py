p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
# zooming out: the drops used to stay bunched where the closer view had been, so they showed as a column in the middle
rep("function rainSpot(o){ const c=camera.position, v=RAIN_V.set(rand(-1.05,1.05),rand(-1.1,1.05),0.5)",
    "let rainD=0; /* camera distance the drops were last spread for */\nfunction rainSpot(o,hole){ let u=rand(-1.05,1.05), w=rand(-1.1,1.05); if(hole)for(let n=0;n<12&&Math.abs(u)<hole&&Math.abs(w)<hole;n++){ u=rand(-1.05,1.05); w=rand(-1.1,1.05); } const c=camera.position, v=RAIN_V.set(u,w,0.5)")
rep("function seedRain(){ camera.updateMatrixWorld();","function seedRain(){ rainD=cam.dist; camera.updateMatrixWorld();")
rep("if(rain.visible){ const [x0,x1,z0,z1]=rainBox();",
    "if(rain.visible){ const [x0,x1,z0,z1]=rainBox(), hole=Math.min(1,rainD/cam.dist), thin=1-hole*hole; rainD=cam.dist; /* zooming out: part of the drops move into the newly seen edges, so the rain stays even */")
rep("rainPos[o+2]>z1)rainSpot(o); }","rainPos[o+2]>z1)rainSpot(o); else if(thin>0&&Math.random()<thin)rainSpot(o,hole); }")
open(p,'w',encoding='utf-8',newline='').write(s)
