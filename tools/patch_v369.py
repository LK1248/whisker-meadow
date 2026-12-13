"""v369: the belly rub lesson ends after 3 successful rubs (was 5)"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("BELLY_TIPS=5;","BELLY_TIPS=3;")
open(p,'w',encoding='utf-8').write(s); print('patched v369')
