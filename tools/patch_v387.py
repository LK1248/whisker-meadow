"""v387: petting slowly is never wrong. The ring no longer turns yellow for slow strokes, and the slow limit (half-speed filling)
is about 3x slower than before (log-speed tol+1.1 instead of tol)."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep("""TG.st=TG.x>tolFast(k)?'fast':TG.x<-tol&&!slowOk()?'slow':'on';""","""TG.st=TG.x>tolFast(k)?'fast':'on'; /* slow strokes never colour the ring */""")
rep("""gain=gap*PET_RATE*(x<-tol&&!slowOk()?0.5:1);""","""gain=gap*PET_RATE*(x<-(tol+1.1)&&!slowOk()?0.5:1); /* only a crawl fills slower */""")
open(p,'w',encoding='utf-8').write(s)
print('ok')
