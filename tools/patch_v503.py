import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --- picnic: well clear of water (corners and stones too), and never left behind ---
rep("function actSpot(R,seen){","function actSpot(R,seen,wet=0){")
rep("if(!openGrass(q.x,q.z,R)||(W.lures||[]).some(l=>Math.hypot(l.x-q.x,l.z-q.z)<l.R+R))continue; const sc=","if(!openGrass(q.x,q.z,R)||wet&&inPond(q.x,q.z,wet)||(W.lures||[]).some(l=>Math.hypot(l.x-q.x,l.z-q.z)<l.R+R))continue; const sc=")
rep("q=actSpot(R,seen); if(!q)return false; const g=actProp(kind);","q=actSpot(R,seen,kind==='picnic'?3.5:0); if(!q)return false; const g=actProp(kind);")
rep("const k=ACT.kind; ACT.cur=false; ACT.kind=null; ACT.next=W.time+ACT_GAP;","const k=ACT.kind; ACT.cur=false; ACT.kind=null; for(const o of ACT.objs||[])o.k1=0; ACT.next=W.time+ACT_GAP;")
rep("  for(const g of (ACT.objs||[]).slice()){ g.k=lerp(","  for(const g of (ACT.objs||[]).slice()){ if(!ACT.cur)g.k1=0; /* nothing stays behind once a game is over */ g.k=lerp(")
rep("  if(ACT.lv!==W.level||W.runaway","  if(ACT.lv!==W.level||(ACT.objs||[]).some(g=>g.k1&&g.ob.length&&!W.decoObst.includes(g.ob[0])) /* the meadow was laid out anew */||W.runaway")
rep("if(I.lv!==W.level){ actInvGone(); return; }","if(I.lv!==W.level||!(W.decoObst||[]).includes(I.ob)){ actInvGone(); return; }")
rep("function expand(){ const oh=LV().half;","function expand(){ const oh=LV().half; actInvGone(); if(ACT.cur)actEnd('expand'); for(const g of ACT.objs||[])scene.remove(g); ACT.objs=[];")
# --- cat card: moving on to the friend moves the stats box too ---
rep("if(!ask)openCat(pal); else if(homeNow(pal))champAsk(pal); }; }","if(!ask){ tagFor(pal,6); openCat(pal); } else if(homeNow(pal))champAsk(pal); }; }")
rep("k=c.name+(c.fairs||0); if(m.dataset.k!==k)","k=c.id+'|'+(c.fairs||0)+JSON.stringify(c.aw||0); if(m.dataset.k!==k)")
rep("window.__wm={","window.__wm={openGrass,tag,updateTag,")
# --- bonded pairs never split: they are ready together, stay together, go together ---
rep("function pairUp(){ DUO.t=W.time;","function pairUp(){ DUO.t=W.time; const early=!W.homes.length;")
rep("if(!a.duo&&!b.duo){ a.duo=b; b.duo=a; }","if(!a.duo&&!b.duo&&!(early&&(a.house||b.house))/* the house cat's friends are free to be the first adoption */){ a.duo=b; b.duo=a; if(a.forever||b.forever)a.forever=b.forever=true; /* one stays, both stay */ }")
rep("function homeNow(c){ return readyHome(c)&&!nipWild(c); }","function homeNow(c){ if(!readyHome(c)||nipWild(c))return false; const o=oakPal(c); return !o||!nipWild(o); }")
rep("function readyHome(c){ return c.age>=1","function readyHome(c){ if(!readyOne(c))return false; const o=oakPal(c); return !o||readyOne(o); } /* a bonded pair only goes when both can */\nfunction setStay(c,f){ const o=oakPal(c); c.forever=f; if(o)o.forever=f; return o; }\nfunction readyOne(c){ return c.age>=1")
rep("if(!f&&homeLock(c)){","if(!f&&(homeLock(c)||pal&&homeLock(pal))){")
rep("c.forever=f; Snd.pop(); if(f)c.purr=1; show(); rec('card'","{ const o=setStay(c,f), b=$('#cPal'); if(o&&b){ if(f)o.purr=1; b.querySelectorAll('.cSt').forEach(q=>q.remove()); b.insertAdjacentHTML('beforeend',`<i class=\"cSt\">${f?STAY_SVG:HOME_SVG}</i>`); } } Snd.pop(); if(f)c.purr=1; show(); rec('card'")
rep("if(!champ)return; c.forever=true; spawnFx('heart',c.g.position.clone().setY(0.9),5,0.3); floatWorld(c.g.position.clone().setY(1.3),'Forever home!');","if(!champ)return; for(const k of [c,setStay(c,true)])if(k){ spawnFx('heart',k.g.position.clone().setY(0.9),5,0.3); floatWorld(k.g.position.clone().setY(1.3),'Forever home!'); }")
rep("  if(!readyHome(c)){ floatWorld(","  { const o=oakPal(c); if(o&&readyOne(c)&&!homeNow(c)){ floatWorld(c.g.position.clone().setY(1.3),'Waiting for '+o.name); if(o.away<=0&&!o.outside&&!o.carried)showIcon(o,'h',1.8); tagFor(c,4); return; } }\n  if(!readyHome(c)){ floatWorld(")
rep("f.mate=fr&&homeNow(fr)&&!fr.carried&&fr.state!=='path'?fr:null;","f.mate=fr||null;")
rep("const fr=f.mate&&readyHome(f.mate)&&!(W.stat.aday&&W.cats.filter(k=>!k.leaving).length-2<adayFloor())?f.mate:null; f.cats=[c];","const fr=f.mate&&W.cats.includes(f.mate)&&!f.mate.leaving?f.mate:null; if(fr&&fr.carried&&P.cat===fr)dropCat(fr); f.cats=[c];")
rep("!(W.family&&W.family.cat===c)&&c.away<=0","!(W.family&&(W.family.cat===c||W.family.mate===c))&&c.away<=0")
rep(".cPal svg{width:26px;height:26px}",".cPal svg{width:26px;height:26px}.cPal b{flex:1;min-width:0}.cSt{display:flex;flex:none;margin-right:4px;animation:cSt 1.5s ease-in-out infinite}.cSt svg{width:42px;height:42px}@keyframes cSt{50%{transform:scale(1.13)}}")
# --- photos: tap to zoom, and save ---
rep(".snapBig{","""#mbox img[data-dl]{cursor:zoom-in}.fairpic>:not(img){pointer-events:none}.pcRow{display:flex;gap:12px;justify-content:center}.pcRow .big{margin:14px 0 0;min-width:84px}.big.dl{background:#4b2a7b;display:flex;align-items:center;justify-content:center}.big.dl svg{width:28px;height:28px}
#zoom{position:fixed;inset:0;z-index:60;background:rgba(44,29,21,.94);touch-action:none;overflow:hidden;user-select:none;-webkit-user-select:none;animation:zIn .2s ease-out}@keyframes zIn{from{opacity:0}}#zoom>img{position:absolute;left:50%;top:50%;transform-origin:0 0;border-radius:6px;pointer-events:none;box-shadow:0 8px 40px rgba(0,0,0,.4)}#zoom .pcRow{position:absolute;left:0;right:0;bottom:calc(16px + env(safe-area-inset-bottom,0px));pointer-events:none}#zoom .pcRow .big{margin:0;pointer-events:auto;box-shadow:0 3px 14px rgba(0,0,0,.35)}
.snapBig{""")
rep('<img src="${hm.img}" alt="${whoLives(hm)} in a new home">','<img src="${hm.img}" data-dl="${hm.who||hm.name}" alt="${whoLives(hm)} in a new home">')
rep('<div class="snapBig"><img src="${s.img}" alt="">','<div class="snapBig"><img src="${s.img}" data-dl="photo ${k}" alt="">')
rep('<div class="cTop"><img src="${pic||\'\'}" alt="">','<div class="cTop"><img src="${pic||\'\'}" data-dl="${c.name}" alt="">')
rep('${shot?`<img src="${shot}" alt="">`:\'\'}','${shot?`<img src="${shot}" data-dl="${a.name} fair" alt="">`:\'\'}')
rep('${a.shot?`<img src="${a.shot}" alt="">`:\'\'}','${a.shot?`<img src="${a.shot}" data-dl="${a.name} fair" alt="">`:\'\'}')
rep('<img id="snapimg" alt=','<img id="snapimg" data-dl="my meadow" alt=')
BK='<button class="big" id="pcBack" aria-label="Back to the card wall">↩</button>'
rep("openModal(cardHTML(hm)+`"+BK+"`,true);","openModal(cardHTML(hm)+`<div class=\"pcRow\">"+BK+"${hm.img?DL_BTN:''}</div>`,true);")
rep("</span></div>"+BK,"</span></div><div class=\"pcRow\">"+BK+"${DL_BTN}</div>")
rep("let DL=null; if(window.claude","""const DL_BTN='<button class="big dl" aria-label="Save photo"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v10M7.5 10l4.5 4.5 4.5-4.5M5 19.5h14"/></svg></button>';
async function savePhoto(img,b){ const src=img.src, m=/^data:(image\\/(\\w+));base64,(.*)$/.exec(src); if(!m)return; const raw=atob(m[3]), u=new Uint8Array(raw.length); for(let i=0;i<raw.length;i++)u[i]=raw.charCodeAt(i);
  const blob=new Blob([u],{type:m[1]}), name='whisker-meadow-'+(img.dataset.dl||'photo').split(/ (?:and )?/).map(q=>T(q)).join('-').replace(/[^\\p{L}\\p{N}-]+/gu,'-').toLowerCase()+(m[2]==='png'?'.png':'.jpg');
  try{ if(DL)await DL.save({filename:name,data:blob}); else { const a=document.createElement('a'); a.href=URL.createObjectURL(blob); a.download=name; document.body.appendChild(a); a.click(); setTimeout(()=>{ URL.revokeObjectURL(a.href); a.remove(); },4000); } }catch(e){ rec('photoSave',e&&e.code||'failed'); return; }
  rec('photoSave',name); Snd.ding(); const s=b.querySelector('svg'), h=s.innerHTML; if(s.dataset.ok)return; s.dataset.ok=1; s.innerHTML='<path d="M5 12.5l5 5 9.5-11"/>'; setTimeout(()=>{ s.innerHTML=h; delete s.dataset.ok; },1600); }
/* a photo up close: pinch, wheel or double-tap to zoom, drag to look around */
let ZM=null;
function zoomPut(){ const Z=ZM, w=Z.w*Z.k, h=Z.h*Z.k, mx=Math.max(0,(w-innerWidth)/2+20), my=Math.max(0,(h-innerHeight)/2+90); if(Z.k<=1.001){ Z.x=Z.y=0; } else { Z.x=clamp(Z.x,-mx,mx); Z.y=clamp(Z.y,-my,my); } Z.im.style.transform=`translate(${Z.x-w/2}px,${Z.y-h/2-(Z.k<=1.001?26:0)}px) scale(${Z.k})`; }
function zoomAt(k,px,py){ const Z=ZM, k1=clamp(k,1,5), qx=px-innerWidth/2, qy=py-innerHeight/2, r=k1/Z.k; Z.x=qx-(qx-Z.x)*r; Z.y=qy-(qy-Z.y)*r; Z.k=k1; zoomPut(); }
function zoomFit(){ const Z=ZM, nw=Z.im.naturalWidth||4, nh=Z.im.naturalHeight||3, s=Math.min((innerWidth-20)/nw,(innerHeight-120)/nh,Math.max(1.6,640/nw)); Z.w=nw*s; Z.h=nh*s; Z.im.style.width=Z.w+'px'; Z.im.style.height=Z.h+'px'; zoomPut(); }
function zoomClose(){ if(!ZM)return; removeEventListener('resize',zoomFit); ZM.el.remove(); ZM=null; }
function zoomPhoto(src,dl){ zoomClose(); const el=document.createElement('div'); el.id='zoom'; el.innerHTML='<img alt="" draggable="false"><div class="pcRow"><button class="big" aria-label="Back">↩</button>'+DL_BTN+'</div>'; const im=el.querySelector('img'); im.dataset.dl=dl; document.body.appendChild(el); const Z=ZM={el,im,k:1,x:0,y:0,w:4,h:3,p:new Map(),mv:0,tap:0}; im.onload=()=>{ if(ZM===Z)zoomFit(); }; im.src=src; addEventListener('resize',zoomFit); Snd.pop(); rec('photo','zoom '+dl);
  const [bk,sv]=el.querySelectorAll('button'); bk.onclick=()=>{ Snd.pop(); zoomClose(); }; sv.onclick=()=>savePhoto(im,sv);
  el.addEventListener('wheel',e=>{ e.preventDefault(); zoomAt(Z.k*Math.exp(-clamp(e.deltaY,-120,120)*0.0022),e.clientX,e.clientY); },{passive:false});
  el.onpointerdown=e=>{ if(e.target.closest('button'))return; try{ el.setPointerCapture(e.pointerId); }catch(_){} if(!Z.p.size)Z.mv=0; Z.p.set(e.pointerId,[e.clientX,e.clientY]); if(Z.p.size>1)Z.mv=99; };
  el.onpointermove=e=>{ const o=Z.p.get(e.pointerId); if(!o)return; const q=[...Z.p].find(([i])=>i!==e.pointerId), nx=e.clientX, ny=e.clientY; if(q){ const b=q[1], d0=Math.hypot(o[0]-b[0],o[1]-b[1])||1, d1=Math.hypot(nx-b[0],ny-b[1]); Z.x+=(nx-o[0])/2; Z.y+=(ny-o[1])/2; zoomAt(Z.k*d1/d0,(nx+b[0])/2,(ny+b[1])/2); } else { Z.mv+=Math.hypot(nx-o[0],ny-o[1]); Z.x+=nx-o[0]; Z.y+=ny-o[1]; zoomPut(); } Z.p.set(e.pointerId,[nx,ny]); };
  el.onpointerup=el.onpointercancel=e=>{ if(!Z.p.delete(e.pointerId)||Z.p.size||Z.mv>8||e.type!=='pointerup')return; const n=performance.now(); if(n-Z.tap<340){ Z.tap=0; if(Z.k>1.05){ Z.k=1; zoomPut(); } else zoomAt(2.5,e.clientX,e.clientY); } else Z.tap=n; }; }
document.addEventListener('click',e=>{ const q=e.target.closest&&e.target; if(!q)return; const b=q.closest('#mbox .dl'), im=b?document.querySelector('#mbox img[data-dl]'):q.closest('#mbox img[data-dl]'); if(!im||!/^data:/.test(im.src))return; if(b)savePhoto(im,b); else zoomPhoto(im.src,im.dataset.dl); });
window.addEventListener('keydown',e=>{ if(ZM&&e.key==='Escape'){ e.stopImmediatePropagation(); zoomClose(); } },true);
let DL=null; if(window.claude""")
rep('const I18N={','const I18N={"Waiting for {0}": ["מחכים ל{0}", "On attend {0}", "Ждём: {0}", "Aspettiamo {0}", "{0} 기다리는 중", "{0}を待っているよ"], "Save photo": ["שמירת התמונה", "Enregistrer la photo", "Сохранить фото", "Salva la foto", "사진 저장", "写真を保存"], ')
# --- sharper pictures, now that they can be seen up close ---
rep("cv.width=320; cv.height=240; const x=cv.getContext('2d'), R=(col,a,b,w,h)=>","cv.width=640; cv.height=480; const x=cv.getContext('2d'), R=(col,a,b,w,h)=>")
rep("  const wall=pick(['#f6e3c8','#e8eef6','#f3e0e6','#e6f0df']), rug=","  x.scale(2,2); x.imageSmoothingQuality='high'; const wall=pick(['#f6e3c8','#e8eef6','#f3e0e6','#e6f0df']), rug=")
rep("out.width=400; out.height=300; const x=out.getContext('2d'); x.filter=","out.width=640; out.height=480; const x=out.getContext('2d'); x.scale(1.6,1.6); x.imageSmoothingQuality='high'; x.filter=")
rep("  W.homes.push(homeOf(c,f));","  W.homes.push(homeOf(c,f)); cardTrim();")
rep("function homeOf(c,f){","""function cardTrim(){ for(const h of W.homes.slice(0,-20)){ if(!h.hi||!h.img)continue; h.hi=0; const im=new Image(); im.onload=()=>{ const cv=document.createElement('canvas'); cv.width=320; cv.height=240; const x=cv.getContext('2d'); x.imageSmoothingQuality='high'; x.drawImage(im,0,0,320,240); h.img=cv.toDataURL('image/jpeg',0.8); }; im.src=h.img; } } /* older cards are kept smaller, so the save never outgrows its space */
function homeOf(c,f){""")
rep("return {name:c.name,coat:coatName(c.coat),img:c.img||null,","return {hi:pc?1:0,name:c.name,coat:coatName(c.coat),img:c.img||null,")
rep("window.__wm={","window.__wm={postcard,snapTake,openSnap,openCard,cardTrim,oakPal,setStay,pairUp,SNAPS,openModal,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
