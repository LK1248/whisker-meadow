import re,io
P='whisker-meadow.html'
s=io.open(P,encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,old[:60]); s=s.replace(old,new)
# a rainbow only after rain that ends while the sun is up (with time left before dusk)
rep("weather.bowT=16; rainbow.visible=true; }",
    "if(!(W.night>0)&&dayLeft()>20){ weather.bowT=16; rainbow.visible=true; } }")
# and it fades out if dusk comes while it's showing
rep("const op=clamp(Math.min(weather.bowT,16-weather.bowT)/3,0,0.55);",
    "const op=clamp(Math.min(weather.bowT,16-weather.bowT)/3,0,0.55)*(1-clamp((W.night||0)*4,0,1));")
s=re.sub(r"v406(?=[^0-9])","v407",s) if False else s
io.open(P,'w',encoding='utf-8').write(s)
print('ok')
