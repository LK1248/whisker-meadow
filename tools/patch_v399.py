# v399: tapping Love / Groom / Health on the cat card shows how to raise it: the tool's icon pops over the stat,
# glides onto the cat and does the motion (stroke / brush / play), and the matching tool button glows
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:70]); s=s.replace(a,b)
rep(""".ic svg{width:40px;height:40px;""","""#tag .ic{pointer-events:auto;cursor:pointer;touch-action:none}
#statHint{position:fixed;left:0;top:0;width:44px;height:44px;margin:-22px 0 0 -22px;z-index:8;pointer-events:none;color:var(--pinkd);background:#fff;border-radius:50%;display:grid;place-items:center;box-shadow:0 3px 10px rgba(74,52,38,.25);opacity:0;transition:opacity .2s}
#statHint svg{width:28px;height:28px}
.tool.hint{animation:toolHint .55s ease-in-out 4;background:#fff3c4;box-shadow:0 0 0 3px #ffd23f,0 0 16px rgba(255,200,40,.8)}
#bShop.hint{animation:toolHint .55s ease-in-out 4;box-shadow:0 0 0 3px #ffd23f,0 0 16px rgba(255,200,40,.8)}
@keyframes toolHint{50%{transform:scale(1.12)}}
.ic svg{width:40px;height:40px;""")
rep("""<div id="tag" hidden></div>""","""<div id="tag" hidden></div><div id="statHint"></div>""")
rep("""for(const id of ['#tShow','#tStay'])$(id).addEventListener('pointerdown',e=>e.stopPropagation());""",
"""for(const id of ['#tShow','#tStay'])$(id).addEventListener('pointerdown',e=>e.stopPropagation());
/* tapping a stat shows how to raise it */
const sHint={t:0,c:null,kind:'',x0:0,y0:0};
function statHintTool(kind){ if(kind==='a')return $('.tool[data-tool="hand"]'); if(kind==='t')return $('.tool[data-tool="brush"]'); return W.laser?$('.tool[data-tool="laser"]'):$('#bShop'); }
function statHint(kind,e){ const c=tag.c; if(!c)return; const b=statHintTool(kind); if(!b)return; rec('hint','stat '+kind);
  document.querySelectorAll('.tool.hint,#bShop.hint').forEach(x=>x.classList.remove('hint')); void b.offsetWidth; b.classList.add('hint'); clearTimeout(sHint.to); sHint.to=setTimeout(()=>b.classList.remove('hint'),2300);
  const sv=b.querySelector('svg'); const el=$('#statHint'); el.innerHTML=sv?sv.outerHTML:''; el.style.color=kind==='t'?'#8a6a4a':kind==='h'?'#e2557f':'var(--pinkd)';
  const r=e.currentTarget.getBoundingClientRect(); Object.assign(sHint,{t:0,c,kind,x0:r.left+r.width/2,y0:r.top+4,moveOn:kind!=='h'||!!W.laser}); }
for(const [id,k] of [['rA','a'],['rT','t'],['rH','h']])$('#'+id).addEventListener('pointerdown',e=>{ e.stopPropagation(); e.preventDefault(); statHint(k,e); });
function statHintTick(dt){ const el=$('#statHint'); if(!sHint.c){ return; } sHint.t+=dt; const t=sHint.t, c=sHint.c; const D=sHint.moveOn?2.6:1.4;
  if(t>D||!c.g.parent){ el.style.opacity=0; sHint.c=null; return; }
  let x=sHint.x0, y=sHint.y0-26, rot=0, sc=1;
  if(t<0.25){ const u=t/0.25; sc=0.4+0.6*(1+2.7*Math.pow(u-1,3)+1.7*Math.pow(u-1,2)); } else if(t<0.6)y-=6*Math.sin((t-0.25)/0.35*Math.PI);
  if(sHint.moveOn&&t>0.6){ const ch=c.g.scale.x, a=toScreen(c.g.position.clone().setY(0.62*ch)), u=Math.min(1,(t-0.6)/0.5), e=u*u*(3-2*u);
    const tx=a.x, ty=a.y-6; let px=x+(tx-x)*e, py=y+(ty-y)*e;
    if(t>1.1){ const w=(t-1.1); const sw=Math.min(36,26*ch+14); px+=Math.sin(w*Math.PI*1.8)*sw*(sHint.kind==='h'?1.4:1); py+=sHint.kind==='h'?-Math.abs(Math.sin(w*Math.PI*3.6))*10:Math.cos(w*Math.PI*3.6)*3; rot=sHint.kind==='t'?-25+12*Math.sin(w*Math.PI*3.6):sHint.kind==='a'?8*Math.sin(w*Math.PI*1.8):0; }
    x=px; y=py; }
  const fade=Math.min(1,t/0.15,(D-t)/0.3); el.style.opacity=fade.toFixed(2); el.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) rotate(${rot.toFixed(1)}deg) scale(${sc.toFixed(3)})`; }""")
rep("""  updateTag(dt);""","""  updateTag(dt); statHintTick(dt);""")
io.open(p,'w',encoding='utf-8').write(s); print('ok')
