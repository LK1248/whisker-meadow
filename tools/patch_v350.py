"""v350: tapping a cat glides the camera in on it, like the lessons do, at about 70% of their speed
(eased in and out). Before, a tap only zoomed when the cat was tiny on screen, and then with a quick jump in zoom."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# focusClose starts an eased glide instead of setting the zoom at once
rep("if(!cam.close)cam.close={want:cam.want}; cam.close.c=c; cam.close.idle=0; cam.want=Math.min(cam.want,3.8); cam.focus=c; cam.focusT=0.3; tagFor(c,4); Snd.chirp(); }",
    "if(!cam.close)cam.close={want:cam.want}; cam.close.c=c; cam.close.idle=0; cam.focus=c; cam.focusT=0.3; tagFor(c,4); Snd.chirp();\n  const f=fitFor([c]), far=Math.hypot(f.t.x-cam.target.x,f.t.z-cam.target.z); cam.tapG={c,t:0,dur:1.7*clamp(0.8+far/8,0.8,1.6),x:cam.target.x,z:cam.target.z,w:cam.want,d:cam.dist,gw:Math.min(cam.want,Math.max(3.6,f.d))}; } /* lessons settle in ~1.2 s: this is ~70% of that speed */")
rep("function leaveClose(restore){ const k=cam.close; if(!k)return; cam.close=null;","function leaveClose(restore){ const k=cam.close; if(!k)return; cam.close=null; cam.tapG=null;")
# the glide itself: smoothstep from where the camera was to the cat (which may still be moving)
rep("  cam.dist=lerp(cam.dist,cam.want,Math.min(1,dt*4*rk));",
    "  if(cam.tapG){ const G=cam.tapG; if(!W.cats.includes(G.c)||G.c.carried||camUser()||lessonOn()||cam.meet)cam.tapG=null; else { G.t+=dt; const k0=Math.min(1,G.t/G.dur), k=k0*k0*(3-2*k0), ft=fitFor([G.c]).t;\n    cam.target.x=lerp(G.x,ft.x,k); cam.target.z=lerp(G.z,ft.z,k); cam.want=lerp(G.w,G.gw,k); cam.dist=lerp(G.d,G.gw,k); if(k0>=1)cam.tapG=null; } }\n  if(!cam.tapG)cam.dist=lerp(cam.dist,cam.want,Math.min(1,dt*4*rk));")
# any tap on a cat that isn't already big on screen zooms in (was: only tiny cats)
rep("(!cam.close||cam.close.c!==c)&&catScreenH(c)<75)focusClose(c);","(!cam.close||cam.close.c!==c)&&catScreenH(c)<innerHeight*0.3)focusClose(c);")
p.write_text(s,encoding='utf-8'); print('patched v350')
