"""v362: runaway meows start a little louder and swell together with their rate (peak +2 dB after the soft knee); petting ring no longer flashes orange at the start of each stroke"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("let RUN_MEOW0=0.3, RUN_PEAK=2.3,","let RUN_MEOW0=0.33, RUN_PEAK=3.07,")
rep("*RUN_MEOW0*(1+(RUN_PEAK-1)*swell);","*RUN_MEOW0*(1+(RUN_PEAK-1)*k*k*(3-2*k)); /* louder as the meows come faster, eased */")
# tempo gauge: a new stroke starts from its own reading instead of sliding up from 'way too slow'
rep("if(on){ TG.shown=0.8; TG.c=c; } else TG.shown-=dt;","if(on){ if(TG.shown<0.7||TG.c!==c){ const vP0=2.5*Math.max(60,Math.min(400,catScreenH(c)))*tempoOf(c); TG.x=S.v==null?0:Math.log(Math.max(1,S.v)/vP0); } TG.shown=0.8; TG.c=c; } else TG.shown-=dt;")
open(p,'w',encoding='utf-8').write(s); print('patched v362')
s=open(p,encoding='utf-8').read()
rep("p>=1||(bt&&c.buttLike)||st==='on'||st==='fast'||ag>0?'#5fb35a':'#f0a13a'","st==='slow'&&!(p>=1||(bt&&c.buttLike)||ag>0)?'#f0a13a':'#5fb35a'")
open(p,'w',encoding='utf-8').write(s); print('ring: orange only when too slow')
