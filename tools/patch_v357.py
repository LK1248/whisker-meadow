"""v357: people get knees: kneeling is a proper one-knee kneel (front foot planted, back knee on the grass) instead of an L-squat; slight knee bend when walking"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("hips.add(L); L.add(mesh(G.cyl,pants,{p:[0,-0.3,0],s:[0.085,0.6,0.085]})); L.add(mesh(G.sph,0x5a4033,{p:[0,-0.6,0.05],s:[0.1,0.06,0.14]})); return L; });",
    "hips.add(L); L.add(mesh(G.cyl,pants,{p:[0,-0.15,0],s:[0.085,0.3,0.085]})); const K=new THREE.Group(); K.position.y=-0.3; L.add(K); L.knee=K; K.add(mesh(G.sph,pants,{s:[0.044,0.044,0.044]})); K.add(mesh(G.cyl,pants,{p:[0,-0.15,0],s:[0.085,0.3,0.085]})); K.add(mesh(G.sph,0x5a4033,{p:[0,-0.3,0.05],s:[0.1,0.06,0.14]})); return L; });")
rep("function personMesh(o={}){",
    "function legPose(m,kneel,sw,kk){ const A=m.legs[0], B=m.legs[1]; /* front leg: thigh level, shin down; back leg: knee on the grass, shin behind */\n"
    "  A.rotation.x=kneel?lerp(A.rotation.x,-1.5,kk):sw; B.rotation.x=kneel?lerp(B.rotation.x,-0.15,kk):-sw;\n"
    "  if(A.knee)A.knee.rotation.x=kneel?lerp(A.knee.rotation.x,1.5,kk):Math.max(0,A.rotation.x)*0.9; if(B.knee)B.knee.rotation.x=kneel?lerp(B.knee.rotation.x,1.6,kk):Math.max(0,B.rotation.x)*0.9; }\n"
    "function personMesh(o={}){")
rep("hp.legs[0].rotation.x=kneel?lerp(hp.legs[0].rotation.x,-1.5,kk):sw; hp.legs[1].rotation.x=kneel?lerp(hp.legs[1].rotation.x,-0.2,kk):-sw;","legPose(hp,kneel,sw,kk);")
rep("m.legs[0].rotation.x=m.kneel?lerp(m.legs[0].rotation.x,-1.5,kk):sw; m.legs[1].rotation.x=m.kneel?lerp(m.legs[1].rotation.x,-0.2,kk):-sw;","legPose(m,m.kneel,sw,kk);")
open(p,'w',encoding='utf-8').write(s); print('patched v357')
