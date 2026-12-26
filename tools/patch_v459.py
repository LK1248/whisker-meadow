# v459: the opening meow was asked for before the recordings were unpacked, so it was always the synthetic backup
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("cam.theta=0.55; Snd.meow(1.2,0.5);","cam.theta=0.55; setTimeout(()=>Snd.meow(1.2,0.5),0); /* after the recordings are unpacked */")
rep("if(kit)return RealMeow.kit(this,p,loud,u,t0)||","RealMeow.load(this.ac); /* does nothing once unpacked */ if(kit)return RealMeow.kit(this,p,loud,u,t0)||")
open(p,'w',encoding='utf-8',newline='').write(s)
