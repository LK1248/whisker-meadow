"""v379f: no more unexplained volunteers (the helper from the shop is the one who helps); any volunteer in a saved game walks off"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)
rep("volT=6; const n=W.cats.length, want=n>=14?2:n>=8?1:0, vs=helpers.filter(h=>h.vol);","volT=6; const n=W.cats.length, want=0 /* volunteers retired: unexplained, and the shop helper does the job */, vs=helpers.filter(h=>h.vol);")
open(p,'w',encoding='utf-8').write(s); print('patched v379f')
