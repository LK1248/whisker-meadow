# v461b: nobody crosses over to the other side of the car door
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
a="sx=n<2?-0.85:n===2?(i?0.85:-0.85):[-0.85,0.85,-1.4,1.4][i]??ox,"; assert s.count(a)==1
s=s.replace(a,"sx=(n<2?[-0.85]:n===2?[-0.85,0.85]:[-1.4,-0.85,0.85,1.4])[i]??ox,")
open(p,'w',encoding='utf-8',newline='').write(s)
