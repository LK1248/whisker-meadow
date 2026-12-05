"""v271: postcards no longer blow pale cats out to flat white.
- The postcard studio lights were brighter than the meadow's (sky 0.62 + sun 0.98), so white, cream and pale bellies
  facing the light clipped to pure white with no shading. They now match the meadow's light balance.
- The 'Sunday mornings' belly shot looked straight down from close up, so the belly filled the whole card. The camera
  now sits further back at a three-quarter angle, so you see the face, paws and coat pattern too."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("pScene=new THREE.Scene(); pScene.add(new THREE.HemisphereLight(0xfff8ee,0xc9a27a,0.62)); const d=new THREE.DirectionalLight(0xffe6c4,0.98);",
    "pScene=new THREE.Scene(); pScene.add(new THREE.HemisphereLight(0xfff8ee,0xc9a27a,HEMI_K)); const d=new THREE.DirectionalLight(0xffe6c4,SUN_K);", 2)
rep("function postcard(cats){ try{", "const HEMI_K=0.5, SUN_K=0.72;\nfunction postcard(cats){ try{")
rep("else if(scene==='belly'){ cardPose(a,'flop',false,0.3); camAt([0.2,2.3,1.1],[0,0.25,0]); rect=[20,10,280,210]; }",
    "else if(scene==='belly'){ cardPose(a,'flop',false,0.3); camAt(BELLY_CAM,[0,0.15,0.3]); rect=[20,10,280,210]; }")
rep("const HEMI_K=0.5, SUN_K=0.72;", "const HEMI_K=0.5, SUN_K=0.72, BELLY_CAM=[0.5,2.0,2.6];")
open(P, 'w', encoding='utf-8').write(s)
print('v271 applied')
