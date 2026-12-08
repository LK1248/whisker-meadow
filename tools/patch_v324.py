"""v324: cat tag - no trait/status line; the 'Keep' button is now an icon-only toggle that shows a house (looking for a
home) or the sanctuary (stays here); the love / grooming / health icons use the freed space and are bigger. Tag size unchanged."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("const STAY_SVG='<svg viewBox=\"0 0 24 24\"><path d=\"M3 11L12 3l9 8v10H3z\" fill=\"#f3c9a8\"/><path d=\"M12 18.5s-4-2.5-4-5.2a2.2 2.2 0 0 1 4-1.3 2.2 2.2 0 0 1 4 1.3c0 2.7-4 5.2-4 5.2z\" fill=\"#ff6f99\"/></svg>';",
    "const HOME_SVG='<svg viewBox=\"0 0 24 24\"><path d=\"M5.5 10.5V20.5h13V10.5\" fill=\"#fbe3c8\" stroke=\"#c9905a\" stroke-width=\"1.4\" stroke-linejoin=\"round\"/><path d=\"M2.8 12L12 4.2l9.2 7.8\" fill=\"none\" stroke=\"#5b9be6\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><rect x=\"10.2\" y=\"14.3\" width=\"3.6\" height=\"6.2\" rx=\"1\" fill=\"#b07a4f\"/><rect x=\"15\" y=\"12.4\" width=\"2.4\" height=\"2.4\" rx=\".4\" fill=\"#8fc6f0\"/></svg>'; /* a family home */\n"
    "const STAY_SVG='<svg viewBox=\"0 0 24 24\"><path d=\"M1.6 21.2h20.8\" stroke=\"#a5754a\" stroke-width=\"1.6\" stroke-linecap=\"round\"/><path d=\"M1.8 17.5h3M19.2 17.5h3M2.6 15.5v5.6M21.4 15.5v5.6\" stroke=\"#a5754a\" stroke-width=\"1.3\" stroke-linecap=\"round\"/><path d=\"M4.6 11v10.2h14.8V11\" fill=\"#e7b77f\" stroke=\"#a5754a\" stroke-width=\"1.3\" stroke-linejoin=\"round\"/><path d=\"M2.8 11.8L12 4.6l9.2 7.2z\" fill=\"#d9604a\" stroke=\"#b4473a\" stroke-width=\"1.2\" stroke-linejoin=\"round\"/><g fill=\"#ff6f99\"><ellipse cx=\"12\" cy=\"16.9\" rx=\"2.3\" ry=\"1.9\"/><circle cx=\"9.4\" cy=\"14.4\" r=\".95\"/><circle cx=\"11.1\" cy=\"13.2\" r=\".95\"/><circle cx=\"12.9\" cy=\"13.2\" r=\".95\"/><circle cx=\"14.6\" cy=\"14.4\" r=\".95\"/></g></svg>'; /* the sanctuary: barn, fence, paw */")
rep("<button id=\"tStay\" hidden title=\"Keep this cat (not for adoption)\">${STAY_SVG}Keep</button>",
    "<button id=\"tStay\" hidden aria-label=\"Home or sanctuary\">${HOME_SVG}</button>")
rep("st.hidden=!(c.age>=1&&(W.homes.length>0||!!W.family||c.forever)); st.classList.toggle('on',!!c.forever);",
    "st.hidden=!(c.age>=1&&(W.homes.length>0||!!W.family||c.forever)); if(st.dataset.f!==String(!!c.forever)){ st.dataset.f=String(!!c.forever); st.innerHTML=c.forever?STAY_SVG:HOME_SVG; } st.classList.toggle('on',!!c.forever);")
# no trait / status line
rep("$('#tTrait').textContent=c.trait+(c.forever?' · stays here':readyHome(c)?' · ready for a home':'');", "")
rep('<div class="tn" id="tName"></div><div id="tTrait"></div>', '<div class="tn" id="tName"></div>')
# bigger stat icons in the space the line used (tag width and height unchanged)
rep(".ic3{display:flex;justify-content:space-around;align-items:flex-end;margin-top:4px;height:44px}",
    ".ic3{display:flex;justify-content:space-around;align-items:flex-end;margin-top:4px;height:58px}")
rep(".ic{width:36px;display:flex;", ".ic{width:40px;display:flex;")
rep(".ic svg{width:32px;height:32px;", ".ic svg{width:40px;height:40px;")
rep(".tbtns svg{width:18px;height:18px}", ".tbtns svg{width:18px;height:18px} #tStay svg{width:28px;height:28px}")
open(P, 'w', encoding='utf-8').write(s)
print('v324 applied')
