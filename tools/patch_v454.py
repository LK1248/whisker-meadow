import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:80]); s=s.replace(o,n)
rep("function placeSpot(minD=1.4,","""/* a rain roof here would hide a gate: right in front of it, or in the camera's line of sight to it (the view comes from the lower right) */
function roofAtGate(x,z){ const h=LV().half, D=Math.min(5.2,2*h-2.1); return z<-h+D&&(gate2()?[0,GATE2_X]:[0]).some(X=>x>X-2.5&&x<X+4); }
function roofsOffGate(){ /* older games: a roof already at the gate moves aside */ for(const it of items.filter(i=>i.kind==='shelter'&&roofAtGate(i.pos.x,i.pos.z))){ const k=items.indexOf(it); items.splice(k,1); const q=placeSpot(2.3,1.5,true); items.splice(k,0,it); if(!roofAtGate(q.x,q.z)){ it.pos.x=q.x; it.pos.z=q.z; } } }
function placeSpot(minD=1.4,""")
rep("if(Math.abs(x)<1&&z<-LV().half+1.2)continue; if(inPond(x,z,1))continue;","if(Math.abs(x)<1&&z<-LV().half+1.2)continue; if(roof&&roofAtGate(x,z))continue; if(inPond(x,z,1))continue;")
rep("if(Math.abs(x)<1.1&&z<-LV().half+1.3)return false;","if(Math.abs(x)<1.1&&z<-LV().half+1.3)return false; if(it.kind==='shelter'&&roofAtGate(x,z))return false;")
rep("if(i.dirt!=null){ it.dirt=i.dirt; updateLitter(it); } }","if(i.dirt!=null){ it.dirt=i.dirt; updateLitter(it); } }\n  roofsOffGate();")
rep("window.__wm={","window.__wm={roofAtGate,roofsOffGate,itemSpotOk,")
rep("W.stat.gate2=1; buildEnclosure(); buildDecor(); Snd.chime();","W.stat.gate2=1; buildEnclosure(); buildDecor(); roofsOffGate(); Snd.chime();")
io.open(P,'w',encoding='utf-8',newline='').write(s)
