"""v333: petting lesson - the inactive demo panel's graying is drawn with a gray overlay + transparency (a CSS filter alone
didn't show on phones, the panel holds a WebGL canvas); it turns semi-transparent while it grays."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)
rep("#demo .dp{transition:filter .5s}#demo .dp.dim{filter:grayscale(.5) brightness(.96)}",
    "#demo .dp{transition:filter .5s,opacity .5s}#demo .dp.dim{filter:grayscale(.5);opacity:.55}"
    "#demo .dp:after{content:'';position:absolute;inset:0;z-index:3;pointer-events:none;background:#9a9a9a;opacity:0;transition:opacity .5s}"
    "#demo .dp.dim:after{opacity:.4}")
open(P, 'w', encoding='utf-8').write(s)
print('v333 applied')
