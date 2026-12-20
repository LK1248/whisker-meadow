# v406: treat sound: a gentle, pleasant "mew" in place of the rolled trill
import re
P='whisker-meadow.html'
s=open(P,encoding='utf-8').read()
a=s.index("  trill(kit){ if(!this.ac)return;")
b=s.index("  tweet(){", a)
NEW='''  trill(kit){ if(!this.ac)return; /* the treat "mew": soft and round, opens from a closed m, lifts a little, settles down gently; light vibrato, no flutter */
    const ac=this.ac, t=ac.currentTime, f0=(kit?720:500)*(0.95+Math.random()*0.1), d=0.52*(0.92+Math.random()*0.16);
    if(!this.mewW){ const N=16, re=new Float32Array(N), im=new Float32Array(N); for(let n=1;n<N;n++)im[n]=1/Math.pow(n,2.5); this.mewW=ac.createPeriodicWave(re,im); }
    const o=ac.createOscillator(); o.setPeriodicWave(this.mewW);
    o.frequency.setValueAtTime(f0*0.9,t); o.frequency.linearRampToValueAtTime(f0*1.07,t+d*0.32); o.frequency.linearRampToValueAtTime(f0*1.0,t+d*0.62); o.frequency.exponentialRampToValueAtTime(f0*0.8,t+d);
    const vib=ac.createOscillator(); vib.frequency.value=5.2; const vg=ac.createGain(); vg.gain.setValueAtTime(0,t); vg.gain.linearRampToValueAtTime(f0*0.014,t+d*0.5); vib.connect(vg); vg.connect(o.frequency);
    const lp=ac.createBiquadFilter(); lp.type='lowpass'; lp.Q.value=0.7; lp.frequency.setValueAtTime(450,t); lp.frequency.exponentialRampToValueAtTime(2000,t+d*0.25); lp.frequency.exponentialRampToValueAtTime(1100,t+d); /* m -> e -> ow */
    const f1=ac.createBiquadFilter(); f1.type='bandpass'; f1.Q.value=2.2; f1.frequency.setValueAtTime(650,t); f1.frequency.linearRampToValueAtTime(950,t+d*0.35); f1.frequency.linearRampToValueAtTime(700,t+d);
    const fg=ac.createGain(); fg.gain.value=0.9;
    const g=ac.createGain(), pk=0.11; g.gain.setValueAtTime(0.0001,t); g.gain.exponentialRampToValueAtTime(pk,t+0.07); g.gain.setValueAtTime(pk,t+d*0.5); g.gain.exponentialRampToValueAtTime(pk*0.3,t+d*0.85); g.gain.exponentialRampToValueAtTime(0.0001,t+d);
    o.connect(lp); o.connect(f1); f1.connect(fg); lp.connect(g); fg.connect(g); g.connect(this.sfx); const end=t+d+0.05; o.start(t); o.stop(end); vib.start(t); vib.stop(end); },
'''
s=s[:a]+NEW+s[b:]
open(P,'w',encoding='utf-8').write(s); print('ok')
