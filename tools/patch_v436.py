# v436: kittens meow with real recordings: Kitten A and Kitten C from the meow page (meows 2 and 4, higher and shorter)
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("const RealMeow={b:null,last:-1,", """const RealMeow={b:null,last:-1,
  kit(S,p,loud,u,t0){ /* kittens: two of the recordings, higher and shorter */ if(!this.b)return false; const ac=S.ac, m=this.b[Math.random()<0.5?0:2], t=ac.currentTime+t0+0.01, rate=Math.pow(clamp(p,0.75,1.35),0.8)*1.45, use=Math.min(m.buf.duration,(u>0.05?0.6:0.75)*rate), d=use/rate, v=m.k*loud*0.75, a=ac.createBufferSource(), g=ac.createGain();
    a.buffer=m.buf; a.playbackRate.value=rate; g.gain.setValueAtTime(0,t); g.gain.linearRampToValueAtTime(v,t+0.025); g.gain.setValueAtTime(v,t+Math.max(0.05,d-0.14)); g.gain.linearRampToValueAtTime(0,t+d); a.connect(g); g.connect(S.sfx); a.start(t,0,use); a.stop(t+d+0.03); return true; },""")
rep("if(kit)return this.mew(p,loud,u,t0);", "if(kit)return RealMeow.kit(this,p,loud,u,t0)||this.mew(p,loud,u,t0);")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
