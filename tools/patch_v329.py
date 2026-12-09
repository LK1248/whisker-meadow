"""v329: petting lesson - when stroking too fast, the left demo's inner background also pulses red (not only its frame)."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("#demo .bad.warn{animation:dWarn .6s ease-in-out infinite}",
    "#demo .bad.warn{animation:dWarn .6s ease-in-out infinite}"
    "#demo .bad:before{content:'';position:absolute;inset:0;opacity:0;pointer-events:none;background:radial-gradient(110% 90% at 50% 45%,rgba(255,120,105,.35) 0%,rgba(232,58,48,.75) 100%)}"
    "#demo .bad.warn:before{animation:dRed .85s ease-in-out infinite}"
    "@keyframes dRed{0%,100%{opacity:.25}50%{opacity:1}}")
open(P, 'w', encoding='utf-8').write(s)
print('v329 applied')
