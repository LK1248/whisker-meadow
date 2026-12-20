# v405: both gates in use: families alternate when the lines are equal, strays get dropped off at either gate
P='whisker-meadow.html'
s=open(P,encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,old[:80]); s=s.replace(old,new)

# lines count a drop-off too; equal lines alternate
rep("function pickLine(){ if(!gate2())return 0; return lineLen(GATE2_X)<lineLen(0)?GATE2_X:0; }",
    "function pickLine(){ if(!gate2())return 0; const a=lineLen(0)+dropAt(0), b=lineLen(GATE2_X)+dropAt(GATE2_X); if(a!==b)return b<a?GATE2_X:0; W.stat.lineFlip=!W.stat.lineFlip; return W.stat.lineFlip?GATE2_X:0; }\n"
    "function dropAt(G){ const D=W.dropoff; return D&&!D.gift&&(D.gx||0)===G?1:0; } let strayGx=0;")

# drop-off at the chosen gate (gifts stay at the first gate)
rep("const h=LV().half; rec('stray',gift?'gift':'dropoff');\n  const per=personMesh(); per.g.visible=false; per.g.position.set(-3.6,0,-h-8.3);",
    "const h=LV().half, Gx=gift||!W.homes.length?0:pickLine(); rec('stray',(gift?'gift':'dropoff')+(Gx?' gate 2':''));\n  const per=personMesh(); per.g.visible=false; per.g.position.set(doorX(Gx),0,-h-8.3);")
rep("const car=carVisit(()=>{ per.g.visible=true; per.route=routeIn(h,1,3).map((v,i)=>i===2?new V3(0.45,0,-h-1.05):v); });\n  W.dropoff={p:per,car,stage:'walkin',t:0,gift:!!gift}; }",
    "const car=carVisit(()=>{ per.g.visible=true; per.route=routeIn(h,1,3,Gx).map((v,i)=>i===2?new V3(Gx+0.45,0,-h-1.05):v); },Gx);\n  W.dropoff={p:per,car,stage:'walkin',t:0,gift:!!gift,gx:Gx}; }")
rep("D.stage='walkout'; D.p.route=routeOut(h,1); }", "D.stage='walkout'; D.p.route=routeOut(h,1,3,D.gx||0); }")
rep("else arriveStray(); }", "else { strayGx=D.gx||0; arriveStray(); strayGx=0; } }")

# the stray(s) wait at that gate and walk in through it
rep("function strayWait(c,wx,wz,ix,iz){ c.outside=true;", "function strayWait(c,wx,wz,ix,iz){ wx+=strayGx; ix+=strayGx; c.gateGx=strayGx; c.g.position.x+=strayGx; c.outside=true;")
rep("const h=LV().half, [ix,iz]=c.inTo||[0,2], x0=c.g.position.x*0.4;\n  walkPath(c,[new V3(x0,0,-h-0.35),new V3(x0*0.5,0,-h+0.6),new V3(ix,0,iz-h)],'home',1); }",
    "const h=LV().half, [ix,iz]=c.inTo||[0,2], gx=c.gateGx||0, x0=(c.g.position.x-gx)*0.4;\n  walkPath(c,[new V3(gx+x0,0,-h-0.35),new V3(gx+x0*0.5,0,-h+0.6),new V3(ix,0,iz-h)],'home',1); }")
open(P,'w',encoding='utf-8').write(s); print('ok')
