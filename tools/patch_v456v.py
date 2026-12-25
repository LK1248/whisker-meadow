import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("for(const it of items)if(inPond(it.pos.x,it.pos.z,0.8)){ const q=placeSpot(); it.pos.copy(q); }","for(const it of items.slice())if(inPond(it.pos.x,it.pos.z,0.8)){ const k=items.indexOf(it); items.splice(k,1); const q=placeFor(it.kind); items.splice(k,0,it); it.pos.copy(q); }")
rep("function placeSpot(minD=1.4,","function placeFor(kind){ return kind==='shelter'?placeSpot(2.3,1.5,true,kind):placeSpot(kind==='gym'?2.4*GYM_K:kind==='nip'?1.4*NIP_K:kind==='tree'||kind==='ball'||kind==='spa'?1.8:1.4,0.9,false,kind); }\nfunction placeSpot(minD=1.4,")
rep("pos=pos||(kind==='shelter'?placeSpot(2.3,1.5,true,kind):placeSpot(kind==='gym'?2.4*GYM_K:kind==='nip'?1.4*NIP_K:kind==='tree'||kind==='ball'||kind==='spa'?1.8:1.4,0.9,false,kind));","pos=pos||placeFor(kind);")
rep("if(v>0)return new V3(x,0,z); if(kind){ const g=gapAt(kind,x,z); v=","if(v>0&&(!kind||gapAt(kind,x,z)>=0))return new V3(x,0,z); if(kind){ const g=gapAt(kind,x,z); v=")
rep("const q=placeSpot(2.3,1.5,true); items.splice(k,0,it);","const q=placeSpot(2.3,1.5,true,'shelter'); items.splice(k,0,it);")
rep("q.kind==='x'","",0)
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
