import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v519: when the rain stops, the last drops fall and are gone within a second and a half; they used to linger for 6, easiest to see against a roof
rep("function seedRain(){ RAIN_T.copy(cam.target);","function seedRain(){ for(let i=0;i<RN;i++)RAINW[i]=rand(-1.6,1.1); RAIN_T.copy(cam.target);")
rep("if(w<-1.1-len||w>1.1){ w=","if(!weather.raining&&(w<-1.1-len||w>1.1))w=-99; /* the last of it: no new drops */ else if(w<-1.1-len||w>1.1){ w=")
rep("rain.material.opacity=0.55*weather.k;","weather.o=weather.raining?Math.max(weather.k,(weather.o||0)-dt):Math.max(0,(weather.o||0)-dt/1.5); rain.material.opacity=0.55*weather.o;")
rep("if(weather.k<0.02&&!weather.raining)rain.visible=false;","if(!weather.raining&&!(weather.o>0))rain.visible=false;")
# the real culprit: even a faded drop wrote depth, cutting a slit into the see-through roof
rep("color:0xdcecff,transparent:true,opacity:0.55})); rain.visible=false;","color:0xdcecff,transparent:true,opacity:0.55,depthWrite:false})); rain.renderOrder=3; rain.visible=false;")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
