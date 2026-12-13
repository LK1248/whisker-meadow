import re
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("#demo .dp{width:min(250px,20vw);top:calc(50% - min(250px,20vw)*.375)}","#demo .dp{width:min(360px,22vw,40vh);top:calc(50% - min(360px,22vw,40vh)*.375)}")
open(p,'w',encoding='utf-8').write(s)
