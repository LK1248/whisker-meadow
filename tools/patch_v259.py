"""v259: volunteers wear a cream apron with a pink heart on the front, and the game's cat face (the one in the
notifications, with whiskers) drawn on the back of their shirt, so they read as sanctuary volunteers."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function makeHelper(o={}){",
    "// volunteer look: apron with a heart on the front, the notification cat face with whiskers on the back\n"
    "let volMats=null;\n"
    "function volGear(hp){ if(!volMats){ const tex=(draw)=>{ const cv=document.createElement('canvas'); cv.width=256; cv.height=256; const x=cv.getContext('2d'); draw(x); const t=new THREE.CanvasTexture(cv); t.anisotropy=4; return t; };\n"
    "    const H=new Path2D('M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z'), CF=new Path2D('M3.5 3.5l5 4.2h7l5-4.2.6 9.3a9.1 8 0 0 1-18.2 0z');\n"
    "    const front=tex(x=>{ x.fillStyle='#fff6ea'; x.fillRect(0,0,256,256); x.fillStyle='#f0d9c0'; x.fillRect(0,250,256,6); x.save(); x.translate(128-12*4.4,84-12*4.4); x.scale(4.4,4.4); x.fillStyle='#ff6f96'; x.fill(H); x.restore(); });\n"
    "    const back=tex(x=>{ x.clearRect(0,0,256,256); x.save(); x.translate(128-12*7.6,122-12*7.6); x.scale(7.6,7.6); x.fillStyle='#fffaf2'; x.fill(CF); x.fillStyle='#3a2e28'; x.beginPath(); x.arc(8.7,13,1.3,0,7); x.arc(15.3,13,1.3,0,7); x.fill(); x.beginPath(); x.moveTo(11,16.2); x.lineTo(13,16.2); x.lineTo(12,17.3); x.fill();\n"
    "      x.strokeStyle='#3a2e28'; x.lineWidth=0.45; x.lineCap='round'; x.beginPath(); for(const sx of [1,-1]){ const ox=12+sx*2.6; for(const dy of [-0.9,0.3,1.5]){ x.moveTo(ox,16.4+dy*0.35); x.lineTo(12+sx*11,15.2+dy*1.4); } } x.stroke(); x.restore(); });\n"
    "    volMats={ front:new THREE.MeshToonMaterial({map:front,gradientMap:gradTex,side:THREE.DoubleSide}), back:new THREE.MeshToonMaterial({map:back,gradientMap:gradTex,transparent:true,alphaTest:0.3,side:THREE.DoubleSide}),\n"
    "      tie:new THREE.MeshToonMaterial({color:0xfff6ea,gradientMap:gradTex}), gFront:new THREE.CylinderGeometry(1,1,1,16,1,true,-1.05,2.1), gBack:new THREE.CylinderGeometry(1,1,1,16,1,true,Math.PI-0.95,1.9) }; }\n"
    "  const V=volMats, a=new THREE.Mesh(V.gFront,V.front); a.position.set(0,0.27,0); a.scale.set(0.232,0.5,0.182); hp.hips.add(a); /* apron */\n"
    "  const b=new THREE.Mesh(V.gBack,V.back); b.position.set(0,0.38,0); b.scale.set(0.229,0.34,0.179); hp.hips.add(b); /* cat face on the back */\n"
    "  const tie=new THREE.Mesh(G.cyl,V.tie); tie.position.set(0,0.12,0); tie.scale.set(0.226,0.035,0.176); hp.hips.add(tie); /* apron string round the waist */\n"
    "  for(const sx of [1,-1]){ const st=new THREE.Mesh(G.cyl,V.tie); st.position.set(0.09*sx,0.58,0.06); st.scale.set(0.022,0.16,0.022); st.rotation.x=0.5; hp.hips.add(st); } /* neck straps */\n"
    "  a.castShadow=b.castShadow=false; }\n"
    "function makeHelper(o={}){")
rep("const hp=makeHelper({shirt:0x8fd6c3}); hp.vol=true;", "const hp=makeHelper({shirt:0x8fd6c3}); hp.vol=true; volGear(hp);")
open(P, 'w', encoding='utf-8').write(s)
print('v259 applied')
s = s.replace("window.__wm={", "window.__wm={volGear,", 1)
open(P, 'w', encoding='utf-8').write(s)
# badge counters stay on the badge button on wide screens too (was only position:relative under 640px, so the
# new-badge number jumped to the far right of the bar, on the ? button, once the pulse animation ended)
s = s.replace("#bBadges.pulse{animation:wmPulse .7s ease 2}", "#bBadges{position:relative}#bBadges.pulse{animation:wmPulse .7s ease 2}", 1)
open(P, 'w', encoding='utf-8').write(s)
