"""v349: bonding lesson, second half: while a cat is held, the ring on the other cat says DROP (not HOLD)."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep('<div class="gRing"></div><div class="gHold">HOLD</div>','<div class="gRing"></div><div class="gHold">HOLD</div><div class="gHold gDrop" style="opacity:0">DROP</div>')
rep("gh.style.transform=`translate(${tgt.x-30}px,${tgt.y-70+bob}px)`; gh.style.opacity=0.8; }",
    "gh.style.transform=`translate(${tgt.x-30}px,${tgt.y-70+bob}px)`; gh.style.opacity=0.8;\n      { const gr=gh.querySelector('.gRing'), gl=gh.querySelector('.gHold:not(.gDrop)'), gd=gh.querySelector('.gDrop'); if(gr){ gr.style.opacity=1; gr.style.setProperty('--p',1); gr.style.transform=''; gr.style.filter=''; } if(gl)gl.style.opacity=0; if(gd){ gd.style.opacity=1; gd.style.transform=''; if(gd.textContent.length>5)gd.style.fontSize='12px'; } } } /* holding one: the other cat's ring says DROP */")
rep("const gl=gh.querySelector('.gHold'); if(gl){ gl.style.opacity=gr.style.opacity; gl.style.transform=gr.style.transform; }",
    "const gl=gh.querySelector('.gHold'); if(gl){ gl.style.opacity=gr.style.opacity; gl.style.transform=gr.style.transform; if(gl.textContent.length>5)gl.style.fontSize='12px'; } const gd=gh.querySelector('.gDrop'); if(gd)gd.style.opacity=0;")
rep('const I18N={','const I18N={"DROP": ["שחרר", "LÂCHE", "ОТПУСТИ", "LASCIA", "놓기", "はなす"], ')
p.write_text(s,encoding='utf-8'); print('patched v349')
