import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
SIDE=" if((c.sideT||0)>W.time&&!c.carried)return want-1.25*((c.sideN||0)%4<2?1:-1);"
rep(SIDE,"")
rep("Math.abs(c.g.position.x-GATE2_X)<0.8))return want;\n","Math.abs(c.g.position.x-GATE2_X)<0.8))return want;"+SIDE.replace("&&!c.carried","&&!c.carried&&!(pth&&Math.abs(c.g.position.z+LV().half)<1.4)")+"\n")
# already past a point of the route: on to the next, never back through the gate
rep("      if(!wp){ pathDone(c); break; }\n","""      if(!wp){ pathDone(c); break; }
      if(c.path.length>1&&c.pathEnd!=='hide'){ const p=c.g.position, n=c.path[1], h=LV().half, gx=gate2Hinge&&Math.abs(p.x-GATE2_X)<Math.abs(p.x)?GATE2_X:0, g=Math.abs(p.x-gx)<0.6&&Math.abs(p.z+h)<1; if((g||c.outside&&p.z>-h-0.9&&inB(p.x,p.z,-0.2))&&(n.z-wp.z)*(p.z-wp.z)>0.02&&Math.abs(n.z+h)<1.2){ c.path.shift(); break; } }
""")
rep("function addItem(kind,pos,o){\n","""/* small things left without walking room beside something new and big: over to a better spot */
function tidyRound(n){ if(!TALL[n.kind]&&n.kind!=='shelter')return; for(const it of items.slice()){ if(it===n||!['bowl','bed','litter','post'].includes(it.kind)||it.moving||itemBusy(it)||Math.hypot(it.pos.x-n.pos.x,it.pos.z-n.pos.z)>3.2)continue; const k=items.indexOf(it); items.splice(k,1); const g=gapAt(it.kind,it.pos.x,it.pos.z); if(g<0){ const q=placeFor(it.kind); if(gapAt(it.kind,q.x,q.z)>g+0.1){ it.pos.x=q.x; it.pos.z=q.z; for(const c of W.cats)if(c.afterData===it&&c.state==='walk')setState(c,'idle',1); } } items.splice(k,0,it); } }
function addItem(kind,pos,o){
""")
rep("scene.add(g); items.push(it); buildItem(it); return it; }","scene.add(g); items.push(it); buildItem(it); if(!pos0)tidyRound(it); return it; }")
rep("  pos=pos||placeFor(kind); const g","  const pos0=pos; pos=pos||placeFor(kind); const g")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
