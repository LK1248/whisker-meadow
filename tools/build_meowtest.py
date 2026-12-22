"""Build meow-test.html: the current game (index.html) with real cat recordings for meows, plus a small
in-game panel to choose which meows play. Test build only, never the production page."""
import io, re, base64, pathlib
root=pathlib.Path(__file__).resolve().parent.parent
s=(root/'index.html').read_text(encoding='utf-8')
lab=(root/'meow-lab.html').read_text(encoding='utf-8')
split=re.search(r"function splitMeows\(buf\)\{.*?\n  return segs\.filter.*?\}\); \}",lab,re.S).group(0)
data=",".join(f"'{n}':'{base64.b64encode((root/'temp/dl_meows'/f'{n}.mp3').read_bytes()).decode()}'" for n in ('1889','1890','1901'))
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); s=s.replace(a,b)
MT=r"""<script>
/* ===== MEOW TEST BUILD: real recordings (public domain, BigSoundBank #1889 #1890 #1901) ===== */
window.MT=(function(){
  const DATA={%DATA%};
  const NAMES={'1889':'Recording 1','1890':'Recording 2','1901':'Recording 3'};
  const st=(()=>{ try{ return Object.assign({off:[],made:false,kitReal:false},JSON.parse(localStorage.getItem('wmMeowTest')||'{}')); }catch(e){ return {off:[],made:false,kitReal:false}; } })();
  const save=()=>{ try{ localStorage.setItem('wmMeowTest',JSON.stringify(st)); }catch(e){} };
  const M=[]; let loading=false;
  %SPLIT%
  function b64(b){ const x=atob(b), u=new Uint8Array(x.length); for(let i=0;i<x.length;i++)u[i]=x.charCodeAt(i); return u.buffer; }
  async function load(S){ if(loading||!S.ac)return; loading=true;
    for(const id of ['1889','1890','1901']){ try{ const buf=await S.ac.decodeAudioData(b64(DATA[id])); splitMeows(buf).forEach((sg,k)=>M.push({key:id+'-'+(k+1),name:NAMES[id]+', meow '+(k+1),buf,...sg,t0:Math.min(sg.t0+0.07,sg.t1-0.1)}) /* skip the first 70 ms: drops the trill (rrr) at the start */); }catch(e){ console.warn('meow test: decode failed',id,e); } }
    draw(); }
  const pool=()=>M.filter(m=>!st.off.includes(m.key));
  function pick(kit){ if(kit&&!st.kitReal)return null; if(st.made&&!kit)return null; const P=pool(); return P.length?P[Math.floor(Math.random()*P.length)]:null; }
  function play(S,m,p,loud,u,t0,kit){ const ac=S.ac, t=ac.currentTime+(t0||0)+0.01;
    const hot=Math.max(0,loud-0.4); if(hot>0)loud=0.4+hot/(1+hot*0.9);
    const rate=Math.pow(Math.max(0.75,Math.min(1.35,p)),0.8)*(kit?1.3:1), len=m.t1-m.t0, cap=(u>0.05?0.75:1.05)*rate, use=Math.min(len,cap), dur=use/rate;
    const src=ac.createBufferSource(); src.buffer=m.buf; src.playbackRate.value=rate; const g=ac.createGain(), v=Math.min(4,0.026*1.6/Math.max(1e-4,m.rms))*loud;
    g.gain.setValueAtTime(0,t); g.gain.linearRampToValueAtTime(v,t+0.025); g.gain.setValueAtTime(v,t+Math.max(0.05,dur-0.14)); g.gain.linearRampToValueAtTime(0,t+dur);
    src.connect(g); g.connect(S.sfx); src.start(t,m.t0,use); src.stop(t+dur+0.03); }
  /* ---- the panel ---- */
  let el=null, open=false;
  function draw(){ if(!el)return; const L=el.querySelector('.ml');
    L.innerHTML=M.map(m=>`<label><input type="checkbox" data-k="${m.key}" ${st.off.includes(m.key)?'':'checked'}> ${m.name} <button data-p="${m.key}">&#9654;</button></label>`).join('')||'<i>Tap the game once to load the meows</i>';
    el.querySelector('[data-o=made]').checked=st.made; el.querySelector('[data-o=kit]').checked=st.kitReal;
    L.querySelectorAll('input').forEach(i=>i.onchange=()=>{ const k=i.dataset.k; st.off=st.off.filter(x=>x!==k); if(!i.checked)st.off.push(k); save(); });
    L.querySelectorAll('[data-p]').forEach(b=>b.onclick=e=>{ e.preventDefault(); const m=M.find(x=>x.key===b.dataset.p), S=window.__MTS; if(m&&S&&S.ac)play(S,m,1,1,0,0,false); }); }
  function ui(){ el=document.createElement('div'); el.id='mtBox';
    el.innerHTML=`<style>#mtBox{position:fixed;left:10px;bottom:calc(10px + env(safe-area-inset-bottom,0px));z-index:30;font:600 14px system-ui,sans-serif;color:#4a3426}
      #mtBox>.b{background:#ffefb8;border:0;border-radius:999px;padding:9px 14px;box-shadow:0 2px 6px rgba(0,0,0,.25);font:inherit;color:inherit}
      #mtBox .p{position:absolute;left:0;bottom:48px;width:260px;max-height:70vh;overflow:auto;background:#fff8ee;border-radius:16px;padding:10px 12px;box-shadow:0 6px 20px rgba(0,0,0,.3)}
      #mtBox label{display:flex;align-items:center;gap:6px;padding:5px 0}#mtBox label button{margin-left:auto;border:0;background:#ff7fa6;color:#fff;border-radius:999px;width:34px;height:30px}
      #mtBox h4{margin:2px 0 4px;font-size:13px;color:#8c7666}#mtBox hr{border:0;border-top:1px solid #ecdcc6;margin:6px 0}</style>
      <button class="b">&#128049; Meows</button><div class="p" hidden><h4>MEOW TEST BUILD - grown cats use the ticked meows</h4><div class="ml"></div><hr>
      <label><input type="checkbox" data-o="made"> Use the old made-up meow instead</label><label><input type="checkbox" data-o="kit"> Kittens use these too (higher)</label><h4>Otherwise kittens keep the kitten mew.</h4></div>`;
    document.body.appendChild(el); const p=el.querySelector('.p');
    el.querySelector('.b').onclick=()=>{ open=!open; p.hidden=!open; draw(); };
    el.querySelector('[data-o=made]').onchange=e=>{ st.made=e.target.checked; save(); };
    el.querySelector('[data-o=kit]').onchange=e=>{ st.kitReal=e.target.checked; save(); };
    for(const ev of ['pointerdown','touchstart'])el.addEventListener(ev,e=>e.stopPropagation()); draw(); }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',ui); else ui();
  return {load,pick,play,M,st};
})();
</script>
""".replace('%DATA%',data).replace('%SPLIT%',split)
# the panel script goes first in <body>
j=s.index('<script'); s=s[:j]+MT+s[j:]
rep("this.ac=new AC(); const ac=this.ac;","this.ac=new AC(); const ac=this.ac; window.__MTS=this; setTimeout(()=>window.MT&&MT.load(this),0);")
rep("if(kit)return this.mew(p,loud,u,t0);","{ const rm=window.MT&&MT.pick(kit); if(rm)return MT.play(this,rm,p,loud,u,t0,kit); } if(kit)return this.mew(p,loud,u,t0);")
s=re.sub(r"<title>[^<]*</title>","<title>Whisker Meadow - meow test</title>",s,count=1)
(root/'meow-test.html').write_text(s,encoding='utf-8'); print('written',len(s)//1024,'KB')
