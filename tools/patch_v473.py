# meadow belly rubs: notes 1 dB louder, and the run ends on an 11th note (A, two octaves up), accented and 4 dB louder, with a burst of hearts; then only purring until 10 s without rubs. Butt taps end in the same burst.
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read().replace('\r\n','\n')
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("  bstep(i){ if(!this.ac)return; const AM=[0,3,5,7,10], k=Math.max(0,i|0)%10,","  bstep(i,db=0,last){ if(!this.ac)return; const AM=[0,3,5,7,10], k=Math.max(0,i|0)%11,")
rep("two octaves, then round again */ this.note(f,t,0.15,0.45,'sine'); this.note(f*2,t,0.03,0.3,'sine'); },","two octaves and the A above */ const g=Math.pow(10,db/20); this.note(f,t,0.15*g,last?0.9:0.45,'sine'); this.note(f*2,t,0.03*g*(last?1.6:1),last?0.5:0.3,'sine'); if(last)this.note(f*3,t,0.03,0.14,'sine'); }, /* last: brighter at the start, rings longer */")
rep("function belly(c,frantic){","const BELLY_RUBS=11, heartBurst=c=>spawnFx('h',c.g.position.clone().setY(1),16,0.8,0.5);\nfunction belly(c,frantic){")
rep("  if(bellyOk(c)){ s.aff=Math.min(100,s.aff+5","  if(bellyOk(c)&&(c.bellyN||0)>=BELLY_RUBS&&W.time-(c.bellyT??-99)<=BUTT_RESET){ c.bellyT=W.time; c.purr=1; c.stT=Math.max(c.stT,3); return; } /* had them all: just purrs until 10 s without rubs, like butt taps */\n  if(bellyOk(c)){ s.aff=Math.min(100,s.aff+5")
rep("Snd.bstep(c.bellyN||0); c.bellyN=(c.bellyN||0)+1; return; }","c.bellyN=(c.bellyN||0)+1; { const end=c.bellyN>=BELLY_RUBS; Snd.bstep(c.bellyN-1,end?5:1,end); if(end){ heartBurst(c); c.joy=Math.max(c.joy||0,0.8); } } return; }")
rep("c.buttDone=true; W.stat.butt++;","c.buttDone=true; heartBurst(c); W.stat.butt++;")
open(p,'w',encoding='utf-8',newline='').write(s)
