# v478: the treehouse shows up early as a goal, the player picks its spot, a party when it's built; the cat card; a shake after the catnip craze
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
crlf='\r\n' in s
if crlf: s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --- catnip: a short pause on its feet, then a good shake
rep("c.nip=null; c.slowBlink=1.9; spawnFx('h',c.g.position.clone().setY(.8),2,.25); setState(c,'idle',rand(4,6)); c.sit=true; return;","c.nip=null; c.slowBlink=0; spawnFx('h',c.g.position.clone().setY(.8),2,.25); setState(c,'idle',rand(4.5,6)); c.sit=false; c.nipEnd=rand(1.3,1.9); return;")
rep("  if(wet&&!c.outside){ c.wetAcc=","  if(c.nipEnd>0){ if(c.state!=='idle'||c.carried)c.nipEnd=0; else { c.sit=false; c.nipEnd-=dt; c.stT=Math.max(c.stT,1.6); if(c.nipEnd<=0){ c.nipEnd=0; c.shake=SH_D; } } }\n  if(wet&&!c.outside){ c.wetAcc=")
# --- the shop: a goal you can see coming
rep("{id:'oak',lv:7,","{id:'oak',lv:7,tease:5,place:()=>oakPlaceStart(),")
rep("return avail&&have<max&&W.money>=it.cost()","return avail&&have<max&&(!it.lv||W.level>=it.lv)&&W.money>=it.cost()")
rep("  const vis=SHOP.filter(it=>!it.lv||W.level>=it.lv),","""  const dream=it=>{ const cost=it.cost(), n=it.cats(), can=shopCan(it)&&shopOk(it.id), lvOk=W.level>=it.lv, C=(ok,ic,tx,f)=>`<div class="dq${ok?' ok':''}"><i>${ic}</i><u><s style="width:${Math.round(clamp(f,0,1)*100)}%"></s></u><em>${ok?'✓':tx}</em></div>`, I=p=>`<svg viewBox="0 0 24 24">${p}</svg>`;
    return `<div class="item dream"><div class="ico"><svg viewBox="0 0 24 24">${icT('oak',1)}</svg></div><div class="dt"><b>${it.name()}</b><span>${it.desc}</span>${C(lvOk,I(IC.expand),LEVELS[it.lv].name,(W.level-3)/(it.lv-3))}${C(W.cats.length>=n,CATF,W.cats.length+' / '+n,W.cats.length/n)}${C(W.money>=cost,'<b>$</b>','$'+Math.floor(W.money)+' / $'+cost,W.money/cost)}</div><button data-buy="oak" ${can?'':'disabled'}>$${cost}</button></div>`; };
  const goal=SHOP.find(it=>it.id==='oak'), showGoal=W.level>=goal.tease&&!countItems('oak');
  const vis=SHOP.filter(it=>it.tease&&!countItems(it.id)?false:!it.lv||W.level>=it.lv),""")
rep('openModal(`<h3>Shop</h3><div class="grid">${cards}</div>','openModal(`<h3>Shop</h3><div class="grid">${showGoal?dream(goal):\'\'}${cards}</div>')
rep("const cost=it.cost(); if(W.money<cost)return; W.money-=cost; it.buy();","const cost=it.cost(); if(W.money<cost)return; if(it.place){ it.place(); return; } W.money-=cost; it.buy();")
# --- pick the spot
js=open('tools/oak2.js',encoding='utf-8').read()+open('tools/catcard.js',encoding='utf-8').read()
rep("const tag={c:null,t:0,el:$('#tag'),prev:{}};",js+"const tag={c:null,t:0,el:$('#tag'),prev:{}};")
rep("  let hit=pickAt(e); if(!(hit&&(hit.cat||","  if(OPL.it){ const p=oakGrab(e)?groundAt(e,tmp):null; if(p){ P.mode='oakDrag'; OPL.to=null; OPL.dx=OPL.it.pos.x-p.x; OPL.dz=OPL.it.pos.z-p.z; } else { P.mode='pan'; groundAt(e,P.grab); } handVis(); return; }\n  let hit=pickAt(e); if(!(hit&&(hit.cat||")
rep("  else if(P.mode==='itemMove'){ const p=groundAt(e,tmp); if(p)moveItemTo","  else if(P.mode==='oakDrag'){ const p=P.moved&&OPL.it&&groundAt(e,tmp); if(p)oakPlaceAt(p.x+OPL.dx,p.z+OPL.dz); }\n  else if(P.mode==='itemMove'){ const p=groundAt(e,tmp); if(p)moveItemTo")
rep("  if(P.mode==='pan'&&!P.moved&&e.pointerType!=='mouse'){ P.tapT=","  if(OPL.it&&(P.mode==='pan'||P.mode==='oakDrag')){ if(P.mode==='pan'&&!P.moved&&e.type==='pointerup'){ const p=groundAt(e,tmp); if(p){ oakPlaceAt(p.x,p.z); Snd.pop(); } } if(P.mode==='oakDrag'||!P.moved)oakSettle(); S.cat=null; P.mode=null; handVis(); return; }\n  if(P.mode==='pan'&&!P.moved&&e.pointerType!=='mouse'){ P.tapT=")
rep("if(e.key==='Escape')userClose(); });","if(e.key==='Escape'){ if(OPL.it)oakPlaceEnd(); userClose(); } });")
rep("function uiUp(){ return ","function uiUp(){ return !!OPL.it||!!OPY||")
rep("function eventOn(){ return ","function eventOn(){ return !!OPL.it||!!OPY||")
rep("  if(W.oakCam){ const k=W.oakCam;","  oakPlaceTick(dt); oakPartyTick(dt);\n  if(W.oakCam){ const k=W.oakCam;")
rep("  chime(){ if(!this.ac)return;","  fanfare(){ if(!this.ac)return; const t=this.ac.currentTime+0.02, N=(f,a,v,d,w='triangle')=>this.note(f,t+a,v,d,w); [[392,0],[523.25,0.14],[659.26,0.28],[783.99,0.42],[659.26,0.7],[783.99,0.86]].forEach(([f,a])=>{ N(f,a,0.2,0.3); N(f/2,a,0.12,0.28,'sine'); }); for(const [f,v] of [[261.63,0.14],[523.25,0.13],[659.26,0.12],[783.99,0.12],[1046.5,0.17]])N(f,1.16,v,2.2); [1568,2093,2637].forEach((f,i)=>N(f,1.3+i*0.12,0.06,0.9,'sine')); },\n  chime(){ if(!this.ac)return;")
rep('<div id="tag" hidden></div>','<div id="tag" hidden></div><div id="oakBar" hidden><button id="oakNo" aria-label="Close">&times;</button><button id="oakGo"></button></div><div id="oakBan" hidden></div>')
# --- the card instead of the house switch
rep('<button id="tStay" hidden aria-label="Home or sanctuary">${HOME_SVG}</button>','<button id="tInfo" aria-label="About this cat">${INFO_SVG}</button>')
i=s.index(" const st=$('#tStay'); st.hidden="); j=s.index("\n",i); s=s[:i]+" $('#tInfo').hidden=tutQuiet()||!!fairForce();"+s[j:]
rep("for(const id of ['#tShow','#tStay'])","for(const id of ['#tShow','#tInfo'])")
i=s.index("$('#tStay').onclick="); j=s.index("\n",i); s=s[:i]+"$('#tInfo').onclick=()=>{ const c=tag.c; if(!c||fairForce())return; Snd.pop(); tag.t=Math.max(tag.t,6); openCat(c); };\n$('#oakNo').onclick=()=>{ Snd.pop(); oakPlaceEnd(); }; $('#oakGo').onclick=oakBuy;"+s[j:]
rep("#tStay svg{width:28px;height:28px}","#tInfo svg{width:30px;height:30px}")
i=s.index("#tStay.on{"); j=s.index("#tStay.nope{"); k=s.index("\n",j); s=s[:i]+""".ccard .cTop{display:flex;gap:14px;align-items:center}.ccard .cTop img{width:46%;max-width:220px;border-radius:18px;display:block;box-shadow:0 3px 10px rgba(74,52,38,.2)}.cWho{flex:1;min-width:0}.cWho h3{margin:0 0 6px!important;font-size:26px!important}.cWho p{display:flex;align-items:center;gap:8px;margin:5px 0;font:700 16px var(--body)}.cWho p svg{width:24px!important;height:24px!important;flex:none}.cWho p i{display:flex}.cWho p span::first-letter{text-transform:uppercase}
.cPal{display:flex;align-items:center;gap:10px;width:100%;margin-top:12px;padding:6px 14px 6px 6px;border-radius:18px;background:#ffe9f0;color:var(--ink);font:600 18px var(--display);text-align:left}.cPal img{width:84px;border-radius:13px;display:block}.cPal svg{width:26px;height:26px}
.cAw{display:flex;flex-wrap:wrap;gap:6px 10px;justify-content:center;margin-top:12px;padding:10px;border-radius:18px;background:#fff6ea}.cAw>div{display:flex;flex-direction:column;align-items:center;gap:2px;font:700 12px var(--body);color:var(--muted);min-width:62px}.cAw .none{flex-direction:row;gap:16px;opacity:.25;filter:grayscale(1)}
.cHome{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}.cHome button{display:flex;flex-direction:column;align-items:center;gap:4px;padding:10px 6px;border-radius:20px;background:#f4ebe0;color:var(--muted);font:700 14px var(--body);border:3px solid transparent;filter:saturate(.35);opacity:.75}.cHome button svg{width:64px;height:64px}.cHome button.on{background:#ffe3ec;border-color:var(--pink);color:var(--ink);filter:none;opacity:1}.cHome button.nope{animation:hgShake .45s}
.item.dream{grid-column:1/-1;display:grid;grid-template-columns:auto 1fr;gap:4px 14px;align-items:center;background:linear-gradient(120deg,#f1e6ff,#ffeefa 55%,#fff3cf);border-color:#b99cf5;box-shadow:0 0 0 3px rgba(185,156,245,.22)}.dream .ico svg{width:84px!important;height:84px!important}.dream .ico{width:auto!important;height:auto!important;background:none!important}.dream .dt{display:flex;flex-direction:column;gap:4px;min-width:0}.dream .dt>b{color:#6b45b8;font-size:19px}.dream>button{grid-column:1/-1}.dream>button:not(:disabled){background:#9a6cf0;color:#fff;animation:pulse 1.2s ease-in-out infinite}.dream>button:disabled{background:#e2d5f7;color:#8a72b8}
.dq{display:flex;align-items:center;gap:8px}.dq i{width:20px;height:20px;flex:none;display:grid;place-items:center;font:800 16px var(--body);color:#c98a1a;font-style:normal}.dq i svg{width:20px;height:20px}.dq u{flex:1;height:8px;border-radius:9px;background:rgba(107,69,184,.15);overflow:hidden;text-decoration:none}.dq s{display:block;height:100%;background:#b99cf5;border-radius:9px}.dq em{font:700 12.5px var(--body);color:#6b45b8;min-width:92px;text-align:right}.dq.ok s{background:#7ccf72}.dq.ok em{color:#3f9a3a;min-width:0}
#oakBar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(18px + env(safe-area-inset-bottom,0px));z-index:8;display:flex;gap:10px;align-items:center}#oakBar[hidden],#oakBan[hidden]{display:none}#oakBar button{min-height:58px;border-radius:29px;font:600 20px var(--display);box-shadow:0 4px 14px rgba(74,52,38,.25)}#oakNo{width:58px;background:#fff;color:var(--ink);font-size:28px!important}#oakGo{padding:0 24px 0 16px;background:#6cc36a;color:#fff;display:flex;align-items:center;gap:8px;white-space:nowrap}#oakGo:disabled{background:#d8d0c6;color:#9c8877}
body.placing #hint,body.placing #ghost,body.placing #tip,body.party #hint,body.party #ghost,body.party #tip,body.placing .dock,body.placing #tag,body.placing #bShop,body.party .dock,body.party #tag,body.party #bShop{opacity:0!important;pointer-events:none!important}
#oakBan{position:fixed;left:50%;top:calc(72px + env(safe-area-inset-top,0px));transform:translateX(-50%);z-index:8;display:flex;align-items:center;gap:12px;padding:10px 26px 10px 16px;border-radius:26px;background:linear-gradient(120deg,#fff3cf,#ffe3f1);border:3px solid #ffcf3f;box-shadow:0 8px 30px rgba(74,52,38,.3);pointer-events:none;animation:oakBan .6s cubic-bezier(.3,1.6,.5,1)}#oakBan b{font:700 clamp(20px,5.4vw,32px)/1.05 var(--display);color:#6b45b8}@keyframes oakBan{from{opacity:0;transform:translateX(-50%) scale(.4)}}"""+s[k:]
rep('const I18N={','const I18N={"Stays here": ["נשאר כאן", "Reste ici", "Остаётся здесь", "Resta qui", "여기 살아요", "ここで暮らす"], "{0} days": ["{0} ימים", "{0} jours", "Дней: {0}", "{0} giorni", "{0}일", "{0}日"], "1 day": ["יום אחד", "1 jour", "1 день", "1 giorno", "1일", "1日"], "Build it here": ["לבנות כאן", "Construire ici", "Построить здесь", "Costruisci qui", "여기에 짓기", "ここに建てる"], "About this cat": ["על החתול", "À propos de ce chat", "Об этом коте", "Su questo gatto", "고양이 정보", "このねこについて"], ')
rep("window.__wm={","window.__wm={openCat,oakPlaceStart,oakPlaceAt,oakBuy,oakOk,OPL,getParty:()=>OPY,cardPal,nipStart,")
if crlf: s=s.replace('\n','\r\n')
open(p,'w',encoding='utf-8',newline='').write(s); print('ok 478')
# --- the cat gym leaves the shop (gyms already bought stay); more cat trees instead: 1 more in small meadows, 2 more from level 5
s=open(p,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
i=s.index("  {id:'gym',lv:4,"); j=s.index("\n",i)+1; s=s[:i]+s[j:]
rep("cost:()=>grow('tree',35),max:()=>W.level+1,","cost:()=>grow('tree',35),max:()=>W.level+(W.level>=5?3:2),")
if crlf: s=s.replace('\n','\r\n')
open(p,'w',encoding='utf-8',newline='').write(s); print('ok gym')
