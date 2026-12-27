# the hollow log reads as a log: walls curl over the top, the floor meets the walls, thick ends, a branch stub, no flowers growing through it
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read().replace('\r\n','\n')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("half=new THREE.CylinderGeometry(0.62,0.62,2.5,18,1,true,Math.PI,Math.PI), inn=new THREE.CylinderGeometry(0.54,0.54,2.5,18,1,true,Math.PI,Math.PI)","CU=0.62, half=new THREE.CylinderGeometry(0.66,0.66,2.5,26,1,true,Math.PI-CU,Math.PI+CU*2), inn=new THREE.CylinderGeometry(0.55,0.55,2.5,26,1,true,Math.PI-CU,Math.PI+CU*2)")
rep("new THREE.RingGeometry(0.54,0.62,18,1,Math.PI,Math.PI),DS(0xc79a6a)","new THREE.RingGeometry(0.55,0.66,26,1,Math.PI-CU,Math.PI+CU*2),DS(0xe6c494)")
rep("for(const sz of [-0.58,0.58])for(let i=-3;","for(const s of [-1,1]){ lg.add(mesh(G.box,0xe6c494,{p:[0,Math.sin(CU)*0.605,s*Math.cos(CU)*0.605],s:[2.5,0.02,0.11],r:[-s*CU,0,0],cast:false})); /* the broken edge along the top */ for(const [a,x,l] of [[0.35,-0.5,1.1],[0.05,0.45,1.3],[-0.25,-0.35,1.5]])lg.add(mesh(G.box,0x74502f,{p:[x,Math.sin(a)*0.66,s*Math.cos(a)*0.66],s:[l,0.035,0.03],r:[-s*a,0,0],cast:false})); } /* bark ridges */\n      lg.add(mesh(G.cyl,bark,{p:[0.75,0.18,0.76],s:[0.1,0.32,0.1],r:[1.15,0,0]})); lg.add(mesh(G.cyl,0xe6c494,{p:[0.75,0.246,0.908],s:[0.08,0.012,0.08],r:[1.15,0,0],cast:false})); /* a sawn-off branch */\n      for(const sz of [-0.58,0.58])for(let i=-3;")
rep("g.add(mesh(G.box,wood,{p:[0,0.03,0],s:[2.4,0.05,0.6],cast:false}))","g.add(mesh(G.box,wood,{p:[0,0.03,0],s:[2.46,0.06,0.94],cast:false,recv:true}))")
rep("[[-0.9,0.42,0.6],[0.5,0.44,-0.62],[1,0.3,0.62]]","[[-0.9,0.62,0.6],[0.5,0.64,-0.6],[-0.3,0.2,0.68]]")
rep("for(const sz of [-0.58,0.58])for(let i=-3;","for(const sz of [-0.61,0.61])for(let i=-3;")
# flowers and grass are sown after the napping spots are placed, and none inside the log
a=s.index("  for(let i=0;i<Math.round(Math.min(area()*0.35,900));i++)"); b=s.index("  IN.build(decorGroup);\n",a)+len("  IN.build(decorGroup);\n"); sow=s[a:b]; s=s[:a]+s[b:]
sow=sow.replace("const q=rIn(0.3);","const q=rIn(0.3); if(inLog(q))continue;").replace("const q=rIn(0), pg=","const q=rIn(0); if(inLog(q))continue; const pg="); assert sow.count("inLog")==2
rep("  outsideDecor(decorGroup,h); bigDecor(decorGroup);\n","  outsideDecor(decorGroup,h); bigDecor(decorGroup); const log=W.lures.find(l=>l.kind==='log'), inLog=q=>log&&Math.abs(q.x-log.x)<1.35&&Math.abs(q.z-log.z)<0.72;\n"+sow)
open(p,'w',encoding='utf-8',newline='').write(s)
