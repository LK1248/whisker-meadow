"""v360: top-right buttons back to their normal size; only the icons inside are bigger (+32%)"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep(".hud-r{transform:scale(1.32);transform-origin:100% 0}@media (max-width:480px){.hud-r{max-width:100px}}",".hud-r .hbtn svg{width:29px;height:29px}")
open(p,'w',encoding='utf-8').write(s); print('patched v360')
