"""v368: a held cat's head sits on the front of its upright body (towards you), not tucked behind it"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("/* head level with the body, neck reaching out */","/* head level with the body, neck reaching out */ if(c.carried){ FL_V.y-=0.34; FL_V.z+=0.06; } /* held upright: the head comes forward, in front of the chest */")
open(p,'w',encoding='utf-8').write(s); print('patched v368')
