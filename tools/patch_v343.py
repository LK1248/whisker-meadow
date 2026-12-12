"""v343: wake the game's sound whenever the phone has paused it (app switch, lock screen, a call),
on any touch or key and when the page comes back into view. Before, it was woken only once, at the
first touch after loading, so music and sounds could stay silent until a reload."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("Snd.init(); if(Snd.ac&&Snd.ac.state!=='running'){ const EV=['pointerdown','keydown','touchend'], wake=()=>{ Snd.ac.resume(); for(const ev of EV)removeEventListener(ev,wake,true); }; for(const ev of EV)addEventListener(ev,wake,true); }",
    "Snd.init(); if(Snd.ac){ const wake=()=>{ if(Snd.ac.state!=='running'){ try{ Snd.ac.resume().catch(()=>{}); }catch(e){} } }; for(const ev of ['pointerdown','keydown','touchend'])addEventListener(ev,wake,true); document.addEventListener('visibilitychange',()=>{ if(!document.hidden)wake(); }); addEventListener('pageshow',wake); }")
p.write_text(s,encoding='utf-8'); print('patched v343')
# litter scoop: two soft sand swishes that fade in and out (was one loud, instant noise burst), then a quieter chime
s=p.read_text(encoding='utf-8')
rep("""  scoop(){ if(!this.ac)return; const ac=this.ac,t=ac.currentTime; const s=ac.createBufferSource(); s.buffer=this.noise; const f=ac.createBiquadFilter(); f.type='bandpass'; f.frequency.value=900; f.Q.value=1.5; const g=ac.createGain();
    g.gain.setValueAtTime(0.3,t); g.gain.exponentialRampToValueAtTime(0.001,t+0.3); s.connect(f); f.connect(g); g.connect(this.sfx); s.start(t); s.stop(t+0.32); this.note(880,t+0.25,0.1,0.25,'sine'); },""",
"""  scoop(){ if(!this.ac)return; const ac=this.ac,t=ac.currentTime;
    const swish=(t0,vol,len,f0,f1)=>{ const s=ac.createBufferSource(); s.buffer=this.noise; const f=ac.createBiquadFilter(); f.type='lowpass'; f.Q.value=0.4;
      f.frequency.setValueAtTime(f0,t0); f.frequency.exponentialRampToValueAtTime(f1,t0+len); const g=ac.createGain();
      g.gain.setValueAtTime(0.0001,t0); g.gain.exponentialRampToValueAtTime(vol,t0+len*0.35); g.gain.exponentialRampToValueAtTime(0.0001,t0+len);
      s.connect(f); f.connect(g); g.connect(this.sfx); s.start(t0,Math.random()*1.5); s.stop(t0+len+0.02); };
    swish(t,0.17,0.32,1500,650); swish(t+0.26,0.11,0.26,1200,550); this.note(784,t+0.5,0.045,0.5,'sine'); this.note(1175,t+0.56,0.025,0.45,'sine'); },""")
p.write_text(s,encoding='utf-8'); print('patched scoop')
