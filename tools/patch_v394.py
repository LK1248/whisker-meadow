# v394: tapping a cat zooms in around the cat itself, so the cat (and its card) stay put on screen
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:70]); s=s.replace(a,b)
# focusClose: keep the cat where it is on screen (zoom about the cat), only nudging it in if it sits near an edge
rep("""  const f=fitFor([c]), far=Math.hypot(f.t.x-cam.target.x,f.t.z-cam.target.z); cam.tapG={c,t:0,dur:1.7*clamp(0.8+far/8,0.8,1.6),x:cam.target.x,z:cam.target.z,w:cam.want,d:cam.dist,gw:Math.min(cam.want,Math.max(3.6,f.d))}; }""",
"""  const f=fitFor([c]), gw=Math.min(cam.want,Math.max(3.6,f.d)), P=c.g.position, sc=gw/Math.max(0.5,cam.dist);
  let fx=cam.target.x-camera.position.x, fz=cam.target.z-camera.position.z; const fl=Math.hypot(fx,fz)||1; fx/=fl; fz/=fl; /* ground forward and right */
  const ox=(cam.target.x-P.x)*sc, oz=(cam.target.z-P.z)*sc, vh=camera.fov*Math.PI/360, th=Math.tan(vh), tw=th*camera.aspect;
  const a=clamp(ox*fx+oz*fz,-gw*th*0.45,gw*th*0.3), b=clamp(ox*-fz+oz*fx,-gw*tw*0.4,gw*tw*0.4); /* cat stays in the middle part of the view */
  cam.close.off={x:a*fx-b*fz,z:a*fz+b*fx}; const far=Math.hypot(P.x+cam.close.off.x-cam.target.x,P.z+cam.close.off.z-cam.target.z);
  cam.tapG={c,t:0,dur:1.7*clamp(0.8+far/8,0.8,1.6),x:cam.target.x,z:cam.target.z,w:cam.want,d:cam.dist,gw}; } /* zooming about the cat keeps it (and its card) still on screen */""")
# tapG glides toward the cat plus that offset
rep("""const k0=Math.min(1,G.t/G.dur), k=k0*k0*(3-2*k0), ft=fitFor([G.c]).t;""",
"""const k0=Math.min(1,G.t/G.dur), k=k0*k0*(3-2*k0), ft=fitFor([G.c]).t, o=cam.close&&cam.close.c===G.c&&cam.close.off; if(o){ ft.x+=o.x; ft.z+=o.z; }""")
# while close, following the cat keeps the same offset instead of re-centring after the zoom
rep("""cam.focusT-=dt; const fp=cam.focus.g.position; cam.target.x=lerp(cam.target.x,fp.x,Math.min(1,dt*4*rk)); cam.target.z=lerp(cam.target.z,fp.z,Math.min(1,dt*4*rk)); }""",
"""cam.focusT-=dt; const fp=cam.focus.g.position, o=cam.close&&cam.close.c===cam.focus&&cam.close.off||{x:0,z:0}; cam.target.x=lerp(cam.target.x,fp.x+o.x,Math.min(1,dt*4*rk)); cam.target.z=lerp(cam.target.z,fp.z+o.z,Math.min(1,dt*4*rk)); }""")
io.open(p,'w',encoding='utf-8').write(s); print('ok')
# --- show-cat card: no prize notice; the cat's type plus every badge it has won
s=io.open(p,encoding='utf-8').read()
rep("""function champAsk(c){ const top=awTop(c,4); tagFor(c,6);""","""function champAsk(c){ const top=awTop(c,9); tagFor(c,6);""")
rep("""  <p class="center sub" style="margin:4px 0 10px">Show cats win bigger prizes with every fair</p>""",
"""  <p class="center sub" style="margin:4px 0 10px">${tsvg(c.trait)} ${c.trait}</p>""")
# --- picking a cat for a family: the hand only points at a cat of the type the family wants (and only early on)
rep("""{id:'pick',when:()=>W.pickHome&&W.cats.some(readyHome),at:()=>headOf(W.cats.find(readyHome)),""",
"""{id:'pick',when:()=>W.pickHome&&W.homes.length<3&&!!pickAim(),at:()=>headOf(pickAim()),""")
rep("""function famWish(c){""","""function pickAim(){ const r=W.cats.filter(readyHome); return W.homes.length?r.find(famWish):r[0]; } /* the cat the hint points at: one the family hopes for, never a mismatch */
function famWish(c){""")
# the wanted kind stands out: bigger, pulsing houses; the others smaller and faded
rep("""(W.pickHome?(famWish(c)?1.65:1.45):1.25)""","""(W.pickHome?(famWish(c)?1.75:W.family&&W.family.want&&W.homes.length?1.2:1.45):1.25)""")
rep("""c.icon.material.opacity=famWish(c)||!W.homes.length?0.75+0.25*Math.cos(W.time*Math.PI*2/0.8):0.7; }""",
"""c.icon.material.opacity=famWish(c)||!W.homes.length?0.75+0.25*Math.cos(W.time*Math.PI*2/0.8):0.45; }""")
io.open(p,'w',encoding='utf-8').write(s); print('ok2')
