# v397: treats get a happy rolled trill ("mrrp?") instead of a high, buzzy meow that sounded cross
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:70]); s=s.replace(a,b)
rep("""  tweet(){ if(!this.ac)return;""","""  trill(kit){ if(!this.ac)return; /* the pleased "mrrp?": a soft round tone, rolled like an r, with an upward lift at the end */
    const ac=this.ac, t=ac.currentTime, f0=(kit?620:390)*(0.94+Math.random()*0.12), d=0.36*(0.9+Math.random()*0.2);
    if(!this.trW){ const N=24, re=new Float32Array(N), im=new Float32Array(N); for(let n=1;n<N;n++)im[n]=1/Math.pow(n,1.9); this.trW=ac.createPeriodicWave(re,im); }
    const o=ac.createOscillator(); o.setPeriodicWave(this.trW); o.frequency.setValueAtTime(f0,t); o.frequency.linearRampToValueAtTime(f0*1.06,t+d*0.55); o.frequency.exponentialRampToValueAtTime(f0*1.42,t+d);
    const lp=ac.createBiquadFilter(); lp.type='lowpass'; lp.frequency.value=2400; lp.Q.value=0.5;
    const bp=ac.createBiquadFilter(); bp.type='bandpass'; bp.frequency.setValueAtTime(700,t); bp.frequency.linearRampToValueAtTime(1100,t+d); bp.Q.value=1.4; const bg=ac.createGain(); bg.gain.value=0.8;
    const am=ac.createGain(); am.gain.value=0.6; const lfo=ac.createOscillator(); lfo.frequency.setValueAtTime(27,t); lfo.frequency.linearRampToValueAtTime(20,t+d); const lg=ac.createGain(); lg.gain.value=0.4; lfo.connect(lg); lg.connect(am.gain);
    const g=ac.createGain(); g.gain.setValueAtTime(0.0001,t); g.gain.exponentialRampToValueAtTime(0.14,t+0.035); g.gain.setValueAtTime(0.14,t+d*0.7); g.gain.exponentialRampToValueAtTime(0.0001,t+d);
    o.connect(lp); o.connect(bp); bp.connect(bg); lp.connect(am); bg.connect(am); am.connect(g); g.connect(this.sfx); const end=t+d+0.05; o.start(t); o.stop(end); lfo.start(t); lfo.stop(end); },
  tweet(){ if(!this.ac)return;""")
rep("""  Snd.meow(1.45,0.35,0,0,c.age<1); spawnFx('h',p.clone().setY(0.9)""","""  Snd.trill(c.age<1); spawnFx('h',p.clone().setY(0.9)""")
io.open(p,'w',encoding='utf-8').write(s); print('ok')
