"""v332: petting lesson - while one demo panel is lit (red warning / green pulse), the other fades halfway to gray."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("function demoWarn(){ const b=document.querySelector('#demo:not([hidden]) .bad'); if(!b)return; b.classList.add('warn'); clearTimeout(demoWarn.t); demoWarn.t=setTimeout(()=>b.classList.remove('warn'),1800); }",
    "function demoWarn(){ const b=document.querySelector('#demo:not([hidden]) .bad'), g=document.querySelector('#demo:not([hidden]) .good'); if(!b)return; b.classList.add('warn'); b.classList.remove('dim');\n"
    "  if(g){ g.classList.remove('ok'); g.classList.add('dim'); clearTimeout(demoOk.t); } clearTimeout(demoWarn.t); demoWarn.t=setTimeout(()=>{ b.classList.remove('warn'); g&&g.classList.remove('dim'); },1800); }")
rep("function demoOk(){ const g=document.querySelector('#demo:not([hidden]) .good'); if(!g)return; g.classList.add('ok'); clearTimeout(demoOk.t); demoOk.t=setTimeout(()=>g.classList.remove('ok'),1500); }",
    "function demoOk(){ const g=document.querySelector('#demo:not([hidden]) .good'), b=document.querySelector('#demo:not([hidden]) .bad'); if(!g||(b&&b.classList.contains('warn')))return; g.classList.add('ok'); g.classList.remove('dim'); b&&b.classList.add('dim');\n"
    "  clearTimeout(demoOk.t); demoOk.t=setTimeout(()=>{ g.classList.remove('ok'); b&&b.classList.remove('dim'); },1500); }")
rep("#demo .bad.warn:before{animation:dRed .85s ease-in-out infinite}",
    "#demo .bad.warn:before{animation:dRed .85s ease-in-out infinite}#demo .dp{transition:filter .5s}#demo .dp.dim{filter:grayscale(.5) brightness(.96)}")
open(P, 'w', encoding='utf-8').write(s)
print('v332 applied')
