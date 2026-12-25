import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("if(sprint&&jumpable){ if(","if(sprint&&jumpable&&landFree(c,ux,uz,along,along+o[2]+1.5)){ if(")
rep("function steerAround(c,dx,dz,d){","""/* nobody (nor where they'll be in a moment) along a jump or where it comes down */
function landFree(c,ux,uz,a,b){ const p=c.g.position; return W.cats.every(o=>{ if(o===c||o.away>0||!o.g.visible)return true; const q=o.g.position, v=(o.speed||0)*0.5; for(const k of [0,1]){ const rx=q.x+Math.sin(o.heading)*v*k-p.x, rz=q.z+Math.cos(o.heading)*v*k-p.z, t=clamp(rx*ux+rz*uz,0,b); if(t>0&&Math.hypot(rx-ux*t,rz-uz*t)<0.75)return false; } return true; }); }
function steerAround(c,dx,dz,d){""")
io.open(P,'w',encoding='utf-8',newline='').write(s); print('ok')
