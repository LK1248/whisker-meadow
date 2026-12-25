import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("function leapClear(it,a,b){","""function perchCatClear(it,a,b){ /* and no cat sitting on another perch along the arc */ if(!it.occ)return true; const lo=a.y<b.y?a:b, hi=a.y<b.y?b:a, near=(q,e)=>Math.hypot(q.x-e.x,q.z-e.z)<0.2&&Math.abs(q.y-e.y)<0.4; for(let i=0;i<it.spots.length;i++){ if(!it.occ[i]||!it.occ[i].g)continue; const S=spotW(it,i); if(near(S,a)||near(S,b))continue; for(let k=0;k<=8;k++){ const m=k/8, y=lo.y+(hi.y-lo.y)*(1-Math.pow(1-Math.pow(m,0.6),2)); if(Math.hypot(lo.x+(hi.x-lo.x)*m-S.x,lo.z+(hi.z-lo.z)*m-S.z)<0.85&&Math.abs(y-S.y)<0.75)return false; } } return true; }
function leapClear(it,a,b){ if(!perchCatClear(it,a,b))return false;""")
rep("...(W.trunkIts||[])].filter(i=>!i.occupant&&dist2(i.pos,p)<8)","...(W.trunkIts||[])].filter(i=>!i.occupant&&!(i.occ||[]).some(Boolean)&&dist2(i.pos,p)<8)")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
