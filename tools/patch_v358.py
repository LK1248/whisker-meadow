"""v358: top-right buttons: Badges and Snapshot show icons only (star, camera), and all right-side buttons are 10% bigger"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("@media (max-width:640px){\n","#bBadges .lbl,#bSnap .lbl{display:none}#bSnap{width:44px;padding:0;justify-content:center}.hud-r{transform:scale(1.1);transform-origin:100% 0}\n@media (max-width:640px){\n")
open(p,'w',encoding='utf-8').write(s); print('patched v358')
