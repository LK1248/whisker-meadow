"""v359: the four top-right buttons another 20% bigger"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep(".hud-r{transform:scale(1.1);transform-origin:100% 0}",".hud-r{transform:scale(1.32);transform-origin:100% 0}")
open(p,'w',encoding='utf-8').write(s); print('patched v359')
s=open(p,encoding='utf-8').read()
rep(".hud-r{transform:scale(1.32);transform-origin:100% 0}",".hud-r{transform:scale(1.32);transform-origin:100% 0}@media (max-width:480px){.hud-r{max-width:100px}}")
open(p,'w',encoding='utf-8').write(s); print('phone 2x2')
