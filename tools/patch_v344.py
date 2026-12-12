"""v344: bonding lesson, pick-up step: the hold ring is bigger and has HOLD written inside it
(players didn't see that they must keep pressing for a second)."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# bigger ring (58 -> 84 px, thicker band), plus the HOLD label in its middle
rep("#ghost .gRing{position:absolute;left:30px;top:40px;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;--p:0;background:conic-gradient(var(--pink) calc(var(--p)*1turn),rgba(255,255,255,.6) 0);-webkit-mask:radial-gradient(circle,transparent 21px,#000 22px);mask:radial-gradient(circle,transparent 21px,#000 22px);transition:opacity .2s}",
    "#ghost .gRing{position:absolute;left:30px;top:40px;width:84px;height:84px;margin:-42px 0 0 -42px;border-radius:50%;--p:0;background:conic-gradient(var(--pink) calc(var(--p)*1turn),rgba(255,255,255,.7) 0);-webkit-mask:radial-gradient(circle,transparent 30px,#000 31px);mask:radial-gradient(circle,transparent 30px,#000 31px);transition:opacity .2s}\n"
    "#ghost .gHold{position:absolute;left:30px;top:40px;width:60px;margin:-11px 0 0 -30px;text-align:center;font:800 16px/22px var(--display);letter-spacing:.5px;color:#fff;-webkit-text-stroke:0;text-shadow:0 0 3px var(--pinkd),0 0 3px var(--pinkd),0 1px 4px rgba(74,52,38,.6);white-space:nowrap;transition:opacity .2s}")
rep("""gh.insertAdjacentHTML('beforeend','<div class="gRing"></div>');""",
    """gh.insertAdjacentHTML('beforeend','<div class="gRing"></div><div class="gHold">HOLD</div>'); { const gl=gh.querySelector('.gHold'); if(gl&&gl.textContent.length>6)gl.style.fontSize='12px'; }""")
rep("""gr.style.filter=pu?`brightness(${1+0.5*pu}) drop-shadow(0 0 ${12*pu}px #ff7aa8)`:''; }""",
    """gr.style.filter=pu?`brightness(${1+0.5*pu}) drop-shadow(0 0 ${12*pu}px #ff7aa8)`:''; const gl=gh.querySelector('.gHold'); if(gl){ gl.style.opacity=gr.style.opacity; gl.style.transform=gr.style.transform; } }""")
# translations
rep('const I18N={','const I18N={"HOLD": ["החזק", "TIENS", "ДЕРЖИ", "TIENI", "꾹 누르기", "長押し"], ')
p.write_text(s,encoding='utf-8'); print('patched v344')
