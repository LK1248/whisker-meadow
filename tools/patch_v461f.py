# v461f: a cat going home lines up with the opening before it heads out, and lines up again if it was nudged aside
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("g=Math.abs(p.x-gx)<0.6&&Math.abs(p.z+h)<1; if(","g=Math.abs(p.x-gx)<(c.pathEnd==='out'&&p.z>-h+0.5?0.3:0.6)&&Math.abs(p.z+h)<1; if(")
rep("if(away&&c.pathEnd==='out'&&inn&&wp.z<-h-1.5){","if(away&&c.pathEnd==='out'&&inn&&wp.z<-h-0.3&&p.z>-h+0.6&&Math.abs(p.x-gx)>0.45){ c.path.unshift(new V3(gx+0.05,0,-h+1.15)); break; } if(away&&c.pathEnd==='out'&&inn&&wp.z<-h-1.5){")
open(p,'w',encoding='utf-8',newline='').write(s)
