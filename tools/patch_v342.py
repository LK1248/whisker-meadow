# v342: kittens get a softer, lighter "mew" voice (meow lab voice D); grown cats keep today's meow
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# signature: 5th argument says the cat is a kitten
rep("meow(p=1,loud=1,u=0,t0=0){ if(!this.ac)return;","meow(p=1,loud=1,u=0,t0=0,kit=false){ if(!this.ac)return;")
rep("const ac=this.ac,t=ac.currentTime+t0,d=(0.5+Math.random()*0.15)*(1-0.3*u);\n    const hot=Math.max(0,loud-0.4);",
"if(kit)return this.mew(p,loud,u,t0); const ac=this.ac,t=ac.currentTime+t0,d=(0.5+Math.random()*0.15)*(1-0.3*u);\n    const hot=Math.max(0,loud-0.4);")
rep("  chirp(){ if(!this.ac)return;",
"""  mew(p,loud,u,t0){ /* kittens: a round throat tone through moving vowel shapes ("mi-a-ow"), a slight wobble and a breath of air */
    const ac=this.ac, t=ac.currentTime+t0, f0=680*Math.min(1.65,1.45*Math.pow(Math.max(0.75,Math.min(1.3,p)),0.7)), d=0.42*(0.9+Math.random()*0.2)*(1-0.25*u);
    const hot=Math.max(0,loud-0.4); if(hot>0)loud=0.4+hot/(1+hot*0.9);
    if(!this.mewW){ const N=40, re=new Float32Array(N), im=new Float32Array(N); for(let n=1;n<N;n++)im[n]=1/Math.pow(n,1.6); this.mewW=ac.createPeriodicWave(re,im);
      const L=ac.sampleRate*2, b=ac.createBuffer(1,L,ac.sampleRate), x=b.getChannelData(0); for(let i=0;i<L;i++)x[i]=Math.random()*2-1; this.mewN=b; }
    const o=ac.createOscillator(); o.setPeriodicWave(this.mewW); const F=o.frequency; F.setValueAtTime(f0*0.82,t);
    if(u>0.05){ F.linearRampToValueAtTime(f0*(1.25+0.2*u),t+d*0.3); F.linearRampToValueAtTime(f0*(1.12+0.1*u),t+d*0.45); F.linearRampToValueAtTime(f0*(1.3+0.2*u),t+d*0.62); } else F.linearRampToValueAtTime(f0*1.22,t+d*0.38);
    F.linearRampToValueAtTime(f0*0.78,t+d);
    const lfo=ac.createOscillator(), lg=ac.createGain(); lfo.frequency.value=5+Math.random()*1.5; lg.gain.value=f0*0.01; lfo.connect(lg); lg.connect(F);
    const mix=ac.createGain();
    for(const [a,b,c,q,lv] of [[500,780,520,3.5,1],[2300,1800,1300,4.9,0.6],[2900,2900,2600,7,0.18]]){ const bp=ac.createBiquadFilter(); bp.type='bandpass'; bp.Q.value=q;
      bp.frequency.setValueAtTime(a,t); bp.frequency.linearRampToValueAtTime(b,t+d*0.4); bp.frequency.linearRampToValueAtTime(c,t+d); const gg=ac.createGain(); gg.gain.value=lv; o.connect(bp); bp.connect(gg); gg.connect(mix); }
    const ns=ac.createBufferSource(); ns.buffer=this.mewN; const nb=ac.createBiquadFilter(); nb.type='bandpass'; nb.Q.value=1.2;
    nb.frequency.setValueAtTime(2300,t); nb.frequency.linearRampToValueAtTime(1800,t+d*0.4); nb.frequency.linearRampToValueAtTime(1300,t+d); const ng=ac.createGain(); ng.gain.value=0.1; ns.connect(nb); nb.connect(ng); ng.connect(mix);
    const lp=ac.createBiquadFilter(); lp.type='lowpass'; lp.Q.value=0.4; lp.frequency.value=hot>0?Math.max(1800,3600-hot*1800):3400;
    const g=ac.createGain(), pk=0.067*loud; g.gain.setValueAtTime(0.0001,t); g.gain.linearRampToValueAtTime(pk,t+0.05*(1-0.4*u)); g.gain.setValueAtTime(pk,t+d*0.55); g.gain.exponentialRampToValueAtTime(pk*0.25,t+d*0.88); g.gain.linearRampToValueAtTime(0.0001,t+d);
    mix.connect(lp); lp.connect(g); g.connect(this.sfx); const end=t+d+0.05; o.start(t); o.stop(end); lfo.start(t); lfo.stop(end); ns.start(t,Math.random()); ns.stop(end); },
  chirp(){ if(!this.ac)return;""")
# call sites: tell the voice when the cat is a kitten
K=',0,0,c.age<1)'
for a in ["Snd.meow(0.75,1)","Snd.meow(1.05,0.5)","Snd.meow(1,1.2)","Snd.meow(0.95,1)","Snd.meow(1.1,0.6)","Snd.meow(0.8,0.9)","Snd.meow(c.s.aff<40?0.9:1.3,0.4)","Snd.meow(1.45,0.35)","Snd.meow(0.78,0.9)","Snd.meow(0.85,0.35)","Snd.meow(rand(1.05,1.3),0.25)","Snd.meow(0.92-0.045*n+rand(-0.04,0.04),0.55+0.11*n)"]:
    rep(a,a[:-1]+K)
rep("Snd.meow(rand(0.95,1.25)*(adult?1:1.25),0.3)","Snd.meow(rand(0.95,1.25),0.3,0,0,!adult)")
rep("Snd.meow(m.c.age<1?1.45:1.15,0.6)","Snd.meow(m.c.age<1?1:1.15,0.6,0,0,m.c.age<1)")
io.open(p,'w',encoding='utf8').write(s); print('ok')
