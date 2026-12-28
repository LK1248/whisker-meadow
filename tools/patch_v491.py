"""v491: gazebos (and other wide things) keep clear of ponds; one already crowding a pond moves aside"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("function placeFor(kind){","""function pondGap(kind,x,z){ /* from the edge of a thing to the nearest water */ let g=99; for(const [px,pz,r] of ponds()){ const dx=px-x, dz=pz-z; g=Math.min(g,kind==='shelter'?Math.hypot(Math.max(0,Math.abs(dx)-1.4),Math.max(0,Math.abs(dz)-1.42))-r:Math.hypot(dx,dz)-r-footR(kind)); } return g; }
function roofsOffPond(){ /* a gazebo crowding a pond moves over to the nearest good spot */ for(const it of items.filter(i=>i.kind==='shelter'&&pondGap('shelter',i.pos.x,i.pos.z)<0.35)){ const k=items.indexOf(it), X=it.pos.x, Z=it.pos.z; let to=null; items.splice(k,1);
    for(let R=0.3;R<=9&&!to;R+=0.3)for(let i=0;i<24;i++){ const a=i*Math.PI/12, x=X+Math.sin(a)*R, z=Z+Math.cos(a)*R; if(!inB(x,z,1.5)||roofAtGate(x,z)||pondGap('shelter',x,z)<0.7||gapAt('shelter',x,z)<0||(W.decoObst||[]).some(o=>Math.hypot(o[0]-x,o[1]-z)<o[2]+1.65)||(W.lures||[]).some(l=>Math.hypot(l.x-x,l.z-z)<l.R+1.5))continue; to=[x,z]; break; }
    items.splice(k,0,it); if(to){ it.pos.x=to[0]; it.pos.z=to[1]; } } }
function placeFor(kind){""")
rep("if(inPond(x,z,1))continue; if((W.decoObst","if(inPond(x,z,1)||kind&&k<1100&&pondGap(kind,x,z)<(roof?0.7:0.4))continue; if((W.decoObst")
rep("  roofsOffGate();\n  for(const s of d.cats)","  roofsOffGate(); roofsOffPond();\n  for(const s of d.cats)")
rep("items.splice(k,0,it); it.pos.copy(q); } freeCats();","items.splice(k,0,it); it.pos.copy(q); } roofsOffPond(); freeCats();")
rep("if(it.kind!=='oak'&&gapAt(it.kind,pos.x,pos.z)<0)bad++;","if(it.kind!=='oak'&&(gapAt(it.kind,pos.x,pos.z)<0||pondGap(it.kind,pos.x,pos.z)<0.35))bad++;")
rep("||gate2()&&gate(GATE2_X)||inPond(x,z,2.7))return false;","||gate2()&&gate(GATE2_X)||inPond(x,z,3.15))return false;")
rep("window.__wm={","window.__wm={pondGap,roofsOffPond,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
