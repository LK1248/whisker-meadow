"""v284: a big Adoption Day banner.
The banner now lies across the whole front slope of the cottage roof (3.5 m wide) in large letters, framed by a
string of Christmas lights in red, green, gold, blue and white. In daylight the bulbs are just colourful; after dark
they glow and twinkle in a chasing pattern, brighter the darker it gets."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# bigger canvas, bigger letters
rep("function adayBanner(){ const cv=document.createElement('canvas'); cv.width=768; cv.height=192;",
    "function adayBannerOld(){ const cv=document.createElement('canvas'); cv.width=768; cv.height=192;")
rep("function adayDecor(on){",
    "function adayBanner(){ const cv=document.createElement('canvas'); cv.width=1024; cv.height=366; const x=cv.getContext('2d');\n"
    "  x.fillStyle='#ff8fb1'; x.beginPath(); x.roundRect?x.roundRect(6,6,1012,354,40):x.rect(6,6,1012,354); x.fill(); x.strokeStyle='#fff'; x.lineWidth=10; x.setLineDash([26,18]); x.beginPath(); x.roundRect?x.roundRect(30,30,964,306,28):x.rect(30,30,964,306); x.stroke(); x.setLineDash([]);\n"
    "  x.fillStyle='#fff'; x.textAlign='center'; x.textBaseline='middle'; x.font='700 150px Fredoka, sans-serif'; x.shadowColor='rgba(150,40,80,.45)'; x.shadowOffsetY=6; x.fillText(T('Adoption Day'),512,190,920);\n"
    "  const t=new THREE.CanvasTexture(cv); t.anisotropy=4; return t; }\n"
    "let adayBulbs=[];\n"
    "function adayDecor(on){")
rep("adayGlows=[]; adayLights=[]; if(!on)return;", "adayGlows=[]; adayLights=[]; adayBulbs=[]; if(!on)return;")
# banner on the roof slope, framed by lights
rep("  const bn=new THREE.Mesh(new THREE.PlaneGeometry(1.5,0.37),new THREE.MeshBasicMaterial({map:adayBanner(),transparent:true})); bn.position.set(0,1.7,hz+1.25); adayG.add(bn);",
    "  { const bg=new THREE.Group(); bg.position.set(0,2.42+0.075*0.814,hz+0.62+0.075*0.581); bg.rotation.x=-0.95; adayG.add(bg); /* lies on the front roof slope */\n"
    "    const BW=3.5, BH=1.25; bg.add(new THREE.Mesh(new THREE.PlaneGeometry(BW,BH),new THREE.MeshBasicMaterial({map:adayBanner(),transparent:true})));\n"
    "    const cols=[0xff4d4d,0x3ccf6e,0xffd23f,0x4d9bff,0xffffff], pts=[], m=0.07, per=2*(BW+BH), step=per/40;\n"
    "    for(let d=0;d<per-1e-6;d+=step){ let x,y; if(d<BW){ x=-BW/2+d; y=BH/2+m; } else if(d<BW+BH){ x=BW/2+m; y=BH/2-(d-BW); } else if(d<2*BW+BH){ x=BW/2-(d-BW-BH); y=-BH/2-m; } else { x=-BW/2-m; y=-BH/2+(d-2*BW-BH); } pts.push(new V3(x,y,0.02)); }\n"
    "    bg.add(new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(pts),new THREE.LineBasicMaterial({color:0x2f5e2f})));\n"
    "    pts.forEach((p,i)=>{ const col=cols[i%cols.length], b=new THREE.Mesh(G.sphLo,new THREE.MeshBasicMaterial({color:col})); b.position.copy(p).setZ(0.05); b.scale.set(0.045,0.06,0.045); bg.add(b);\n"
    "      const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:iconTexture('glowY'),color:col,transparent:true,depthWrite:false,opacity:0,blending:THREE.AdditiveBlending})); sp.position.copy(p).setZ(0.08); sp.scale.setScalar(0.42); bg.add(sp);\n"
    "      adayBulbs.push({b,sp,col:new THREE.Color(col),i}); }); }")
# twinkle at night
rep("for(const L of adayLights)L.intensity=n*1.1; }",
    "for(const L of adayLights)L.intensity=n*1.1;\n"
    "  const tt=W.time; for(const B of adayBulbs){ const ch=(Math.floor(tt*3)+B.i)%4, on=n>0.15?(ch===0?0.25:0.75+0.25*Math.sin(tt*7+B.i*1.7)):0; /* chasing twinkle after dark */\n"
    "    B.sp.material.opacity=n*0.95*on; B.b.material.color.copy(B.col).multiplyScalar(0.55+0.45*Math.max(on,1-n)); } }")
open(P, 'w', encoding='utf-8').write(s)
print('v284 applied')
