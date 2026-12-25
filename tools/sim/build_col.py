"""Build tools/sim/col.html: the game with the collision scanner inside. Same approach as build_sim.py; the shipped game is untouched."""
import sys, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
s = (root / 'whisker-meadow.html').read_text(encoding='utf-8')
def rep(old, new):
    global s
    if s.count(old) != 1: sys.exit(f'match count {s.count(old)} != 1 for: {old[:70]}')
    s = s.replace(old, new)
rep("const SAVE='wm_save_v3';", "const SAVE='wm_col_v1'; try{localStorage.removeItem(SAVE);}catch(e){}")
rep("function frame(now){ recTick();", "function frame(now){ if(window.__SIMOFF)return; recTick();")
bot = (root / 'tools/sim/collide_bot.js').read_text(encoding='utf-8')
end = s.rstrip().rfind('})();')
if end < 0: sys.exit('closure end not found')

names=['planTo','clearSpot','clearAt','collide','laneTick','wayTo','freeSpot','placeSpot','addItem','navCost','updateCat','updateHelper','buildFence','navObst','tallObst','boardGoal','hud','famGreet','iconTexture','openShop','renderShop','refreshShop','buildDecor','rebuildWorld']
prof=''.join("if(typeof %s==='function'){ const f0=%s; %s=function(...a){ const t=Date.now(); const r=f0.apply(this,a); const d=Date.now()-t; if(d>400)(window.SLOW=window.SLOW||[]).push(['%s',d,W.time.toFixed(0)]); const q=(window.CNT=window.CNT||{}); q['%s']=(q['%s']||0)+d; return r; }; }\n"%((n,)*6) for n in names)
s = s[:end] + (prof if 'prof' in sys.argv else '') + 'window.__SIMOFF=true; for(const k in Snd)if(typeof Snd[k]=="function")Snd[k]=()=>{}; renderer.render=()=>{}; saveGame=()=>{}; postcard=()=>null; portrait=()=>""; boxPhoto=()=>""; famPhoto=()=>"";\n' + bot + '\n' + s[end:]
s = s.replace('<meta', '''<style>*,*::before,*::after{animation:none!important;transition:none!important} canvas{visibility:hidden}</style><script>window.addEventListener('error',e=>{ const q=new URLSearchParams(location.search); fetch('http://127.0.0.1:8767/col_'+q.get('run')+'_'+q.get('seed'),{method:'POST',mode:'no-cors',body:JSON.stringify({seed:+q.get('seed'),fatal:e.message+' line '+e.lineno+':'+e.colno})}); });</script><meta''', 1)
s = s.replace('new THREE.WebGLRenderer(', 'window.FakeRen(')
s = s.replace('<meta', '''<script>window.AudioContext=window.webkitAudioContext=undefined; Storage.prototype.setItem=()=>{}; window.FakeRen=()=>{ const cv=document.createElement('canvas'), o={domElement:cv,shadowMap:{},capabilities:{getMaxAnisotropy:()=>1,isWebGL2:true},info:{render:{},memory:{}}}; const nop=()=>nop2; const nop2=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>0:nop2,apply:()=>nop2}); return new Proxy(o,{get:(t,k)=>k in t?t[k]:nop,set:(t,k,v)=>{ t[k]=v; return true; }}); };</script><meta''', 1)
run = sys.argv[1] if len(sys.argv) > 1 else 'x'
(root / f'tools/sim/tmp/col_{run}.html').write_text(s, encoding='utf-8')
print('built', run)
