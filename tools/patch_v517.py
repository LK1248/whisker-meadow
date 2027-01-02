import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v517: photos are kept sharp: a big copy (1600x1200) of every snapshot and family card sits in the browser's own database; the small one stays in the save
rep("function snapHave(k){","""/* big copies of the photos, by key; kept out of the save, which has little room. Without a database they last until the page closes */
const HI={db:null,m:new Map()}, HIW=1600;
function hiDB(){ return HI.db||(HI.db=new Promise((ok,no)=>{ const r=indexedDB.open('wm_photos',1); r.onupgradeneeded=()=>r.result.createObjectStore('p'); r.onsuccess=()=>ok(r.result); r.onerror=r.onblocked=()=>no(r.error); })); }
async function hiDo(mode,f){ try{ const s=(await hiDB()).transaction('p',mode).objectStore('p'); return await new Promise((ok,no)=>{ const r=f(s); r.onsuccess=()=>ok(r.result); r.onerror=()=>no(r.error); s.transaction.onabort=()=>no(s.transaction.error); }); }catch(e){ return null; } }
function hiPut(key,cv){ return new Promise(ok=>{ cv.toBlob(b=>{ if(!b)return ok(); const r=new FileReader(); r.onload=()=>{ HI.m.set(key,r.result); if(HI.m.size>12)HI.m.delete(HI.m.keys().next().value); hiDo('readwrite',s=>s.put(r.result,key)).then(ok); }; r.onerror=()=>ok(); r.readAsDataURL(b); },'image/jpeg',0.88); }); }
async function hiGet(key){ return HI.m.get(key)||await hiDo('readonly',s=>s.get(key)); }
function hiDel(key){ if(!key)return; HI.m.delete(key); hiDo('readwrite',s=>s.delete(key)); }
function hiClear(){ HI.m.clear(); return hiDo('readwrite',s=>s.clear()); }
function hiUp(im,key){ if(!im||!key)return; im.dataset.hk=key; if(im.dataset.hd)return; hiGet(key).then(u=>{ if(u&&im.dataset.hk===key&&!im.dataset.hd){ im.dataset.hd=1; const n=new Image(); n.onload=()=>{ im.src=u; }; n.src=u; } }); }
function snapHave(k){""")
# the snapshot is drawn at full size, whatever the screen and quality level
rep("cv0=renderer.domElement, W0=cv0.width, H0=cv0.height, cw=Math.min(W0,H0*4/3), ch=cw*0.75;\n  const hfFull=2*Math.atan(Math.tan(f.hf/2)*W0/cw); snapCam.aspect=W0/H0; snapCam.fov=2*Math.atan(Math.tan(hfFull/2)/snapCam.aspect)*180/Math.PI;","cv0=renderer.domElement, pr0=renderer.getPixelRatio(), HH=HIW*0.75;\n  snapCam.aspect=4/3; snapCam.fov=2*Math.atan(Math.tan(f.hf/2)*0.75)*180/Math.PI;")
rep("  renderer.render(scene,snapCam); ics.forEach((o,i)=>o.visible=iv[i]);\n  const out=document.createElement('canvas'); out.width=640; out.height=480; const x=out.getContext('2d'); x.scale(1.6,1.6);","  const out=document.createElement('canvas'); out.width=HIW; out.height=HH; const x=out.getContext('2d'); x.scale(HIW/400,HIW/400);")
rep("  x.drawImage(cv0,(W0-cw)/2,(H0-ch)/2,cw,ch,0,0,400,300); x.filter='none';","  try{ renderer.setPixelRatio(1); renderer.setSize(HIW,HH,false); renderer.render(scene,snapCam); x.drawImage(cv0,0,0,400,300); } finally { ics.forEach((o,i)=>o.visible=iv[i]); renderer.setPixelRatio(pr0); resize(); } x.filter='none'; /* the frame itself is drawn right after */")
rep("  const img=out.toDataURL('image/jpeg',0.82), rec=","  const img=shrink(out,640).toDataURL('image/jpeg',0.82), rec=")
rep("function snapTake(k,cats,ach){","function shrink(cv,w){ const o=document.createElement('canvas'); o.width=w; o.height=w*0.75; const x=o.getContext('2d'); x.imageSmoothingQuality='high'; x.drawImage(cv,0,0,w,w*0.75); return o; }\nfunction snapTake(k,cats,ach){")
rep("fresh=i<0; if(i>=0)SNAPS.splice(i,1); SNAPS.unshift(rec); snapSave();","fresh=i<0; if(i>=0){ hiDel('s'+SNAPS[i].id); SNAPS.splice(i,1); } SNAPS.unshift(rec); snapSave(); hiPut('s'+rec.id,out);")
# viewing
rep("<div class=\"snapBig\"><img src=\"${s.img}\" data-dl","<div class=\"snapBig\"><img src=\"${s.img}\" data-hk=\"s${s.id}\" data-dl")
rep("<img src=\"${hm.img}\" data-dl=","<img src=\"${hm.img}\" data-hk=\"${hm.hid||''}\" data-dl=")
rep("else zoomPhoto(im.src,im.dataset.dl); });","else zoomPhoto(im.src,im.dataset.dl,im.dataset.hk); });")
rep("function zoomPhoto(src,dl){","function zoomPhoto(src,dl,hk){")
rep("im.src=src; addEventListener('resize',zoomFit);","im.src=src; hiUp(im,hk); addEventListener('resize',zoomFit);")
rep("Math.max(1.6,640/nw));","nw>=1200?1:Math.max(1.6,640/nw));")
rep("if(x)x.onclick=userClose; }","if(x)x.onclick=userClose; document.querySelectorAll('#mbox img[data-hk]').forEach(im=>hiUp(im,im.dataset.hk)); }")
# family cards
rep("pRen.setSize(rect[2]*2,rect[3]*2,false); pShoot();","{ const q=Math.min(HIW/320,2600/Math.max(rect[2],rect[3])); pRen.setSize(Math.round(rect[2]*q),Math.round(rect[3]*q),false); } pShoot();")
rep("cv.width=640; cv.height=480; const x=cv.getContext('2d'), R=","cv.width=HIW; cv.height=HIW*0.75; const x=cv.getContext('2d'), R=")
rep("  x.scale(2,2); x.imageSmoothingQuality='high'; const wall=","  x.scale(HIW/320,HIW/320); x.imageSmoothingQuality='high'; const wall=")
rep("for(let i=0;i<900;i++){ x.fillStyle=Math.random()<0.5?'rgba(255,255,255,.05)':'rgba(0,0,0,.05)'; x.fillRect(Math.random()*320,Math.random()*240,1,1); }","for(let i=0;i<3600;i++){ x.fillStyle=Math.random()<0.5?'rgba(255,255,255,.03)':'rgba(0,0,0,.022)'; x.fillRect(Math.random()*320,Math.random()*240,0.5,0.5); }")
rep("  return {img:cv.toDataURL('image/jpeg',0.8),scene,","  const hid='c'+Date.now()+'_'+Math.floor(Math.random()*1e6); if(!grumpy)hiPut(hid,cv);\n  return {hid,img:shrink(cv,640).toDataURL('image/jpeg',0.8),scene,")
rep("return {hi:pc?1:0,name","return {hi:pc?1:0,hid:pc&&!pc.noCard&&!c.cardDup?pc.hid:undefined,name")
rep("function cardTrim(){","function cardTrim(){ for(const h of W.homes.slice(0,-80))if(h.hid){ hiDel(h.hid); delete h.hid; }")
rep("localStorage.removeItem(SNAP_KEY); }catch(e){} SNAPS=[]; boardSync(true);","localStorage.removeItem(SNAP_KEY); }catch(e){} hiClear(); SNAPS=[]; boardSync(true);",2)
rep("hiClear(); SNAPS=[]; boardSync(true); location.reload(); }","const wiped=hiClear(); SNAPS=[]; boardSync(true); Promise.race([wiped,new Promise(r=>setTimeout(r,800))]).then(()=>location.reload()); }")
rep("window.__wm={","window.__wm={HI,hiGet,hiDo,hiPut,hiClear,zoomPhoto,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
