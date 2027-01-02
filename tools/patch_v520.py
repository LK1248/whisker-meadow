import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v520: no two rains alike: from a light drizzle to a downpour (weather.p, 0..1; 0.5 is the rain as it was)
rep("const RN=1700,","const RN=3100, rainMix=(a,b,c)=>{ const p=weather.p; return p<0.5?lerp(a,b,p*2):lerp(b,c,p*2-1); },")
rep("  for(let i=0;i<RN;i++){ const f=RAINF[i], o=i*6, len=0.35*py*e[5]/(D*f),","  const N=Math.round(rainMix(750,1700,RN)), LN=rainMix(0.2,0.35,0.52), V=rainMix(8.5,14,20); rainGeo.setDrawRange(0,N*2);\n  for(let i=0;i<N;i++){ const f=RAINF[i], o=i*6, len=LN*py*e[5]/(D*f),")
rep("w=RAINW[i]-my/f-14*dt*py*e[5]/(D*f);","w=RAINW[i]-my/f-V*dt*py*e[5]/(D*f);")
rep("weather={t:rand(150,210),raining:false,rainT:0,bowT:0,k:0};","weather={t:rand(150,210),raining:false,rainT:0,bowT:0,k:0,p:0.5,kind:1,n:0};\n/* drizzle, rain or downpour: never the same kind twice running; the first is plain rain */\nfunction rainKind(){ weather.kind=weather.n++?pick([0,1,2].filter(q=>q!==weather.kind)):1; weather.p=[rand(0,0.14),rand(0.4,0.6),rand(0.86,1)][weather.kind]; }")
rep("weather.raining=true; weather.rainT=26; seedRain();","weather.raining=true; weather.rainT=26; weather.on=0; rainKind(); seedRain();")
rep("weather.k=lerp(weather.k,weather.raining?1:0,Math.min(1,dt*0.6));","weather.k=lerp(weather.k,weather.raining?rainMix(0.6,1,1.2):0,Math.min(1,dt*0.6)); /* how dark the sky gets */ weather.on=lerp(weather.on||0,weather.raining?1:0,Math.min(1,dt*0.6));")
rep("weather.raining?Math.max(weather.k,(weather.o||0)-dt)","weather.raining?Math.max(weather.on,(weather.o||0)-dt)")
rep("rain.material.opacity=0.55*weather.o;","rain.material.opacity=rainMix(0.62,0.55,0.64)*weather.o;")
rep("lerp(rainy,weather.k)","lerp(rainy,Math.min(1,weather.k))")
rep("stars.material.opacity=n*(1-weather.k);","stars.material.opacity=n*Math.max(0,1-weather.k);")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
