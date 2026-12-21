"""Build tools/sim/ux.html: the game with a simulated clock (performance.now, Date.now, setTimeout run on sim time),
a seeded Math.random, no render loop and no saving, plus the persona bot (ux_bot.js) that plays it through real
pointer events and DOM clicks. The shipped game is untouched."""
import sys, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
src = sys.argv[1] if len(sys.argv) > 1 else 'whisker-meadow.html'; dst = sys.argv[2] if len(sys.argv) > 2 else 'tools/sim/ux.html'
s = (root / src).read_text(encoding='utf-8')
def rep(old, new):
    global s
    if s.count(old) != 1: sys.exit(f'match count {s.count(old)} != 1 for: {old[:70]}')
    s = s.replace(old, new)
CLOCK = r"""<script>
(function(){ const q=new URLSearchParams(location.search); let a=(+q.get('seed')||1)>>>0;
  Math.random=function(){ a|=0; a=a+0x6D2B79F5|0; let t=Math.imul(a^a>>>15,1|a); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; };
  let ms=0; const Q=[]; let nid=1; window.__rST=window.setTimeout.bind(window);
  performance.now=()=>ms; Date.now=()=>1795600000000+ms;
  window.setTimeout=(f,d,...x)=>{ const id=nid++; Q.push({t:ms+(+d||0),f,x,id}); return id; };
  window.clearTimeout=id=>{ const i=Q.findIndex(e=>e.id===id); if(i>=0)Q.splice(i,1); };
  window.__simAdv=d=>{ ms+=d; for(let i=0;i<Q.length;){ if(Q[i].t<=ms){ const e=Q.splice(i,1)[0]; try{ typeof e.f==='function'&&e.f(...e.x); }catch(err){ console.error(err); } } else i++; } };
  window.__simMs=()=>ms; })();
</script>
"""
MEM = """<script>window.AudioContext=undefined; window.webkitAudioContext=undefined; /* bot runs are silent */</script><script>(function(){ const m=new Map(); const ls={getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>{m.set(k,String(v));},removeItem:k=>{m.delete(k);},clear:()=>m.clear(),key:i=>[...m.keys()][i]??null,get length(){return m.size;}};
  Object.defineProperty(window,'localStorage',{value:ls,configurable:true}); })();</script>
"""
s = MEM + CLOCK + s
rep("const SAVE='wm_save_v3';", "const SAVE='wm_ux_v1'; try{localStorage.removeItem(SAVE);}catch(e){}")
rep("function frame(now){ recTick();\n  requestAnimationFrame(frame);", "function frame(now){ if(window.__SIMOFF)return; recTick();\n  requestAnimationFrame(frame);")
rep("function saveGame(){ if(!W.started||W.wiped)return;", "function saveGame(){ return; if(!W.started||W.wiped)return;")
rep("const REC={k:'wm_rec',", "const REC={k:'wm_rec_ux',")
rep("try{ REC.L=JSON.parse(localStorage.getItem(REC.k)||'[]');", "try{ REC.L=[];")
rep("function recSave(){ if(!REC.dirty)return;", "function recSave(){ return;")
bot = (root / 'tools/sim/ux_bot.js').read_text(encoding='utf-8')
end = s.rstrip().rfind('})();')
if end < 0: sys.exit('closure end not found')
s = s[:end] + 'window.__SIMOFF=true;\n' + bot + '\n' + s[end:]
(root / dst).write_text(s, encoding='utf-8')
print(dst, 'written')
