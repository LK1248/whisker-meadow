"""v498: bigger sunroom gazebo (roomier rows, two glass sides cats walk round); notices when food runs out"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# ---- sunroom size
rep("const footR=k=>","const roofX=()=>(W.tier.shelter||1)>=3?1.5:1.1, roofZ=()=>(W.tier.shelter||1)>=3?1.3:1.1, roofG=()=>roofX()-1.1; /* half the width and depth between a gazebo's posts: the sunroom is bigger */\nconst footR=k=>")
rep("k==='shelter'?1.3:k==='nip'?0.85","k==='shelter'?1.3+roofG()*0.6:k==='nip'?0.85")
rep("shelter:1.65,gym:1.75","shelter:1.65+roofG()*0.7,gym:1.75")
rep("const P=[-1.1,1.1], C=(k,X,Z)=>k==='shelter'?P.flatMap(a=>P.map(b=>[X+a,Z+b,0.1]))","const P=[-1,1], C=(k,X,Z)=>k==='shelter'?P.flatMap(a=>P.map(b=>[X+a*roofX(),Z+b*roofZ(),0.1]))")
rep("it.pos.z-z)-1.75-solidR(","it.pos.z-z)-1.75-roofG()*0.7-solidR(")
rep("Math.abs(dx)-1.4),Math.max(0,Math.abs(dz)-1.42)","Math.abs(dx)-1.4-roofG()),Math.max(0,Math.abs(dz)-1.42-roofZ()+1.1)")
rep("for(const it of items.filter(i=>i.kind==='shelter'&&pondGap('shelter',i.pos.x,i.pos.z)<0.35)){","for(const it of items.filter(i=>i.kind==='shelter'&&(pondGap('shelter',i.pos.x,i.pos.z)<0.35||roofTight(i)))){")
rep("function roofsOffPond(){","function roofTight(it){ /* a sunroom that grew into its neighbours, a tree or the fence */ if(!roofG())return false; const k=items.indexOf(it), x=it.pos.x, z=it.pos.z; items.splice(k,1); const g=gapAt('shelter',x,z); items.splice(k,0,it); return g<-0.3||!inB(x,z,roofX()+0.25)||(W.decoObst||[]).some(o=>Math.hypot(o[0]-x,o[1]-z)<o[2]+1.3+roofG()); }\nfunction roofsOffPond(){")
rep("if(!inB(x,z,1.5)||roofAtGate","if(!inB(x,z,1.5+roofG())||roofAtGate")
rep("<o[2]+1.65)||(W.lures||[]).some(l=>Math.hypot(l.x-x,l.z-z)<l.R+1.5)","<o[2]+1.65+roofG()*0.7)||(W.lures||[]).some(l=>Math.hypot(l.x-x,l.z-z)<l.R+1.5+roofG())")
rep("placeSpot(2.3,1.5,true,","placeSpot(2.3,1.5+roofG(),true,",2)
rep("orr+(roof?1.65:","orr+(roof?1.65+roofG()*0.7:")
rep("[-1.1,1.1].some(a=>[-1.1,1.1].some(b=>","[-roofX(),roofX()].some(a=>[-roofZ(),roofZ()].some(b=>")
rep("it.kind==='shelter'?(roof?3.0:Math.max(minD,2))","it.kind==='shelter'?(roof?3.0+roofG():Math.max(minD,2+roofG()))")
rep("-r-1.6); for(const a of [-1.1,1.1])for(const b of [-1.1,1.1])","-r-1.6-roofG()); for(const a of [-roofX(),roofX()])for(const b of [-roofZ(),roofZ()])")
rep("-F0-1.6); for(const [a,b] of it.posts)","-F0-1.6-roofG()); for(const [a,b] of it.posts)")
rep("it.posts=[]; for(const sx of [-1.1,1.1])for(const sz of [-1.1,1.1]){","it.posts=[]; const RX=T>=3?1.5:1.1, RZ=T>=3?1.3:1.1; for(const sx of [-RX,RX])for(const sz of [-RZ,RZ]){")
rep("r.scale.set(2.8,0.07,1.6); r.position.set(0,1.95,sz*0.66);","r.scale.set(2*RX+0.6,0.07,RZ+0.5); r.position.set(0,1.95,sz*RZ*0.6);")
rep("p:[0,2.27,0],s:[0.07,2.9,0.07]","p:[0,T>=3?2.33:2.27,0],s:[0.07,2*RX+0.7,0.07]")
rep("s:[2.4,0.06,2.4],recv:true","s:[2*RX+0.2,0.06,2*RZ+0.2],recv:true")
rep("[[-0.55,-0.5,0xf4a6b8],[0.55,0.45,0x9ad0ff],[0.5,-0.55,0xffd84d]]","T>=3?[[-0.95,-0.75,0xf4a6b8],[-0.95,0.6,0xffd84d],[0,-0.75,0x9ad0ff],[0,0.6,0xc9b6ff],[0.95,-0.75,0xffd84d],[0.95,0.6,0xf4a6b8]]:[[-0.55,-0.5,0xf4a6b8],[0.55,0.45,0x9ad0ff],[0.5,-0.55,0xffd84d]]")
rep("for(const [x,z,w,d] of [[-1.1,0,0.04,2.2],[1.1,0,0.04,2.2],[0,-1.1,2.2,0.04]]){","for(const [x,z,w,d] of [[-RX,0,0.04,2*RZ],[RX,0,0.04,2*RZ]]){ for(let q=-RZ+0.43;q<RZ-0.2;q+=0.4333)it.posts.push([x,q]); /* glass is solid: cats go round, in and out by the two open sides */")
# ---- places
rep("const SH_X=[0,-0.7,0.7];","const SH_X3=[0,-0.7,0.7], SH_X4=[0,-0.95,0.95], shX=sh=>(sh.tier||W.tier.shelter||1)>=3?SH_X4:SH_X3; /* columns: the sunroom's are further apart */")
rep("T=sh.tier||W.tier.shelter||1, way=","SH_X=shX(sh), way=")
rep("sh.rowS=T<3&&n(-1)>=n(1)?-1:1;","sh.rowS=n(-1)>=n(1)?-1:1;")
rep("for(let i=0;i<3;i++){ if(!way(SH_X[i],S))continue;","for(let i=0;i<SH_X.length;i++){ if(!way(SH_X[i],S))continue;")
rep("way=(x,S)=>shWay(sh,x,S); if(!L.length","way=(x,S)=>shWay(sh,x,S); if(SH_X===SH_X4){ /* open at both ends: the back row comes in from behind, the front row from the front, so nobody is ever in the way */ let b=null, bv=1e9; for(let i=0;i<SH_X.length;i++)for(let j=0;j<2;j++){ const S=j?1:-1; if(L.some(o=>o.shS.i===i&&o.shS.j===j)||!way(SH_X[i],S))continue; let v=rand(0,0.3)+Math.hypot(sh.pos.x+SH_X[i]-c.g.position.x,sh.pos.z+S*1.95-c.g.position.z)*0.9; for(const o of L){ const near=Math.abs(SH_X[o.shS.i]-SH_X[i])<1&&o.shS.j===j; if(near)v-=0.5; if(near||o.shS.i===i)v-=Math.min(1.5,getBond(c,o)/40); } if(v<bv){ bv=v; b={sh,i,j,S,x:SH_X[i],z:j?0.65:-0.8}; } } return b; } if(!L.length")
rep("const out=q.S<0&&q.j===1?-1:1,","const out=shX(q.sh)===SH_X4?q.S:q.S<0&&q.j===1?-1:1,")
rep("shelterLoad(here,c)>=6","shelterLoad(here,c)>=shX(here).length*2")
rep("Math.abs(p.x-i.pos.x)<1.0&&Math.abs(p.z-i.pos.z)<1.0); }","Math.abs(p.x-i.pos.x)<roofX()-0.1&&Math.abs(p.z-i.pos.z)<roofZ()-0.1); }")
rep("x=q.sh.pos.x+q.x*1.6+rand(-0.4,0.4)","x=q.sh.pos.x+(q.sh.tier>=3?q.x+rand(-0.15,0.15):q.x*1.6+rand(-0.4,0.4))")
rep("<1.3:dx<2.1&&dz<2.1)","<1.3:dx<2.1+roofG()&&dz<2.1+roofG())") if s.count("<1.3:dx<2.1&&dz<2.1)") else rep("dx<2.1&&dz<2.1)return true","dx<2.1+roofG()&&dz<2.1+roofG())return true")
rep("by(o.pos.x,o.pos.z,1.9)","by(o.pos.x,o.pos.z,1.9+roofG())")
rep("Math.abs(i.pos.x-x)<1.95&&Math.abs(i.pos.z-z)<1.95)","Math.abs(i.pos.x-x)<1.95+roofG()&&Math.abs(i.pos.z-z)<1.85+roofZ()-1)")
rep("for(const R of [2.1,2.4,2.8]){","for(const R of [2.1,2.4,2.8,3.1]){")
rep("Math.abs(X-k.pos.x)<1.4&&Math.abs(Z-k.pos.z)<1.4","Math.abs(X-k.pos.x)<1.4+roofG()&&Math.abs(Z-k.pos.z)<1.4")
rep("it.kind==='shelter'?1.75:footR(it.kind)+0.25","it.kind==='shelter'?1.75+roofG():footR(it.kind)+0.25")
rep("return it.kind==='shelter'?1.25:","return it.kind==='shelter'?1.25+roofG()*0.7:")
rep("if(k==='wand')buildWandToy(); Snd.chime();","if(k==='shelter'){ for(const c of W.cats)if(c.shS||c.state==='shelter'){ c.shS=null; c.shelterAt=null; if(!c.carried)setState(c,'idle',rand(0.3,1.2)); } for(const it of items)it.rowS=0; roofsOffPond(); freeCats(); } if(k==='wand')buildWandToy(); Snd.chime();")
# ---- food
rep("function helperDecide(hp){","const foodLeft=()=>(W.food||0)+(W.premium||0), foodBuyOk=()=>W.money>=8&&W.foodOutT!=null&&W.time-W.foodOutT>30; /* helpers leave the player half a minute to pick the food themselves */\nfunction helperDecide(hp){")
rep("i.portions<3&&(W.food>0||W.money>=8)&&free(i)","i.portions<3&&(foodLeft()>0||foodBuyOk())&&free(i)")
rep("if(W.food<=0&&W.money>=8){ W.money-=8; W.food+=12; }","if(foodLeft()<=0&&foodBuyOk()){ W.money-=8; W.food+=12; }")
rep("W.food+(W.premium>0?` +${W.premium}★`:'');","W.food+(W.premium>0||W.stat.premOut?` +${W.premium||0}★`:''); $('#hFood').parentElement.classList.toggle('out',!!W.started&&foodLeft()<=0);")
rep("function outOfFood(){","""/* food ran out: a bubble under the shop button, and a mark on it that stays. Premium: until more is bought or the shop is opened; everything: until there's food again */
const FN={k:'',t:0,again:0,seen:null};
function foodTick(dt){ if(!W.started)return; const st=W.stat, pr=W.premium||0, n=foodLeft(), el=$('#foodTip'), bd=$('#bShopN'), open=!$('#modal').hidden; const p0=st.premOut;
  if(pr>0)st.premOut=0; else if(FN.seen>0)st.premOut=1; FN.seen=pr; if(p0!==st.premOut&&(p0||st.premOut))hud();
  if(n>0)W.foodOutT=null; else if(W.foodOutT==null){ W.foodOutT=W.time; hud(); }
  const k=n<=0&&W.stat.buys>0?'food':st.premOut?'premium':''; if(k!==FN.k){ FN.k=k; FN.again=0; FN.t=0; bd.hidden=!k; bd.innerHTML=k?hIco(IC[k],20):''; }
  if(k&&!FN.t&&W.time>=FN.again&&!open&&!W.paused&&!curHint&&hintEl.hidden&&!lessonOn()&&!tutAny()&&!cardUp()&&!cam.meet&&!document.body.classList.contains('placing')){ FN.t=8; FN.again=W.time+120; const b=$('#bShop'), r=b.getBoundingClientRect(); el.innerHTML=hIco(IC[k],34)+'<b>0</b>'; el.style.top=Math.round(r.bottom+10)+'px'; el.style.right=Math.max(6,Math.round(innerWidth-r.right))+'px'; el.style.setProperty('--ax',Math.round(r.width/2-7)+'px'); el.hidden=false; b.classList.remove('nudge'); void b.offsetWidth; b.classList.add('nudge'); Snd.pop(); rec('foodOut',k); }
  if(FN.t>0){ FN.t=Math.max(0,FN.t-dt); if(!k||open||curHint||!FN.t){ FN.t=0; el.hidden=true; $('#bShop').classList.remove('nudge'); } } else if(!el.hidden)el.hidden=true; }
function foodGuide(){ const k=FN.k; if(!k)return null; W.stat.premOut=0; return k==='premium'&&W.money>=22?'premium':'food'; } /* the shop opens at the food that ran out */
function outOfFood(){""")
rep("$('#bShop').onclick=()=>openShop(curHint&&curHint.el==='#bShop'?guidePick(curHint.id):null);","$('#bShop').onclick=()=>{ const f=foodGuide(); openShop(curHint&&curHint.el==='#bShop'?guidePick(curHint.id):f); }; $('#foodTip').onclick=()=>$('#bShop').click();")
rep("fg=!!guide&&FOODS.includes(guide)","fg=guide==='food'")
rep("gd2=!gd&&!!guide&&","gd2=!gd&&!!guide&&guide!=='premium'&&")
rep("function updateHints(dt){","function updateHints(dt){ foodTick(dt);")
rep('<span class="lbl">Shop</span></button>','<span class="lbl">Shop</span><i id="bShopN" hidden></i></button>')
rep("#bShop.hint{","#bShop{position:relative}#bShopN{position:absolute;right:-7px;top:-8px;width:26px;height:26px;border-radius:50%;background:#fff;box-shadow:0 0 0 2.5px #ff5d6c;display:flex;align-items:center;justify-content:center;pointer-events:none}#bShopN[hidden]{display:none}#foodTip{position:fixed;z-index:7;display:flex;align-items:center;gap:6px;padding:7px 13px 7px 10px;border:0;border-radius:18px;background:var(--cream);box-shadow:0 0 0 3px #ff5d6c,0 6px 16px rgba(80,50,30,.25);cursor:pointer;animation:wmNudge .5s ease 2}#foodTip[hidden]{display:none}#foodTip b{font:800 22px var(--body);color:#e0404f}#foodTip::before{content:'';position:absolute;top:-10px;right:var(--ax,16px);border:7px solid transparent;border-top:0;border-bottom-color:#ff5d6c}.chip.out{box-shadow:0 0 0 2.5px #ff5d6c}.chip.out b{color:#e0404f}body.placing #foodTip,body.party #foodTip{display:none}\n#bShop.hint{")
rep('<button class="hbtn pill primary" id="bShop"','<button id="foodTip" aria-label="Shop" hidden></button><button class="hbtn pill primary" id="bShop"')
rep("window.__wm={","window.__wm={foodTick,FN,foodLeft,SH_X4,roofTight,roofsOffPond,shX,shPlan,")
# ---- the log
rep("lg.add(mesh(G.cyl,bark,{p:[0.75,0.18,0.76]","{ const cv=document.createElement('canvas'); cv.width=cv.height=128; const x=cv.getContext('2d'); x.lineCap=x.lineJoin='round'; for(const [o,col] of [[1.6,'rgba(255,236,200,.75)'],[0,'#7a5230']]){ x.setTransform(1,0,0,1,o,o); x.strokeStyle=col; x.lineWidth=4.5; x.stroke(new Path2D('M36 52L30 24L52 36Q64 32 76 36L98 24L92 52Q100 88 64 92Q28 88 36 52M46 60q6-7 12 0M78 56v7M60 70l4 4 4-4M64 74q-6 9-13 3M64 74q6 9 13 3M24 66l-14-3M25 75l-14 4M104 66l14-3M103 75l14 4M64 118q-13-9-7-15 5-3 7 3 2-6 7-3 6 6-7 15')); } const t=new THREE.CanvasTexture(cv), m=new THREE.Mesh(new THREE.PlaneGeometry(0.25,0.25),new THREE.MeshBasicMaterial({map:t,transparent:true,opacity:0.6,depthWrite:false})); m.position.set(-0.93,0.03,-0.532); m.rotation.x=-0.06; m.raycast=()=>{}; lg.add(m); }\n      lg.add(mesh(G.cyl,bark,{p:[0.75,0.18,0.76]")
# ---- about
import re, pathlib
VER=re.search(r'v(\d+)',pathlib.Path(__file__).name).group(1)
rep("const I18N={","const VERSION='"+VER+"', STUDIO='KitForCat studios', YEAR='2027';\nconst I18N={\"About\": [\"אודות\", \"À propos\", \"Об игре\", \"Informazioni\", \"게임 정보\", \"このゲームについて\"], \"Version {0}\": [\"גרסה {0}\", \"Version {0}\", \"Версия {0}\", \"Versione {0}\", \"버전 {0}\", \"バージョン {0}\"], \"Look after a meadow full of cats and find each one a loving home.\": [\"טפלו באחו מלא חתולים ומצאו לכל אחד בית אוהב.\", \"Prenez soin d'un pré rempli de chats et trouvez à chacun un foyer aimant.\", \"Заботьтесь о котиках на лугу и найдите каждому любящий дом.\", \"Prenditi cura di un prato pieno di gatti e trova a ognuno una casa piena d'amore.\", \"고양이로 가득한 초원을 돌보며 모두에게 따뜻한 집을 찾아 주세요.\", \"ねこでいっぱいの草原をお世話して、みんなにやさしいおうちを見つけよう。\"], \"No hurry, no way to lose. The meadow saves itself as you play.\": [\"אין לחץ ואי אפשר להפסיד. האחו נשמר מעצמו בזמן המשחק.\", \"Pas de stress, impossible de perdre. La partie se sauvegarde toute seule.\", \"Никакой спешки, проиграть нельзя. Игра сохраняется сама.\", \"Nessuna fretta, non si può perdere. Il gioco si salva da solo.\", \"서두를 필요도, 질 일도 없어요. 게임은 자동으로 저장돼요.\", \"あせらなくて大丈夫、負けもありません。ゲームは自動で保存されます。\"], ")
rep("""  $('#sGames').onclick=""","""  $('#hAbout').onclick=()=>{ Snd.pop(); openAbout(); };
  $('#sGames').onclick=""")
rep("""<div class="hrow"><span>Play log</span>""","""<div class="hrow"><span>About</span><button id="hAbout" aria-label="About"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="12" cy="12" r="9.5"/><path d="M12 11v6"/><circle cx="12" cy="7.4" r=".7" fill="currentColor"/></svg></button></div><div class="hrow"><span>Play log</span>""")
rep("function closeModal(){","""function openAbout(){ openModal(`<h3>Whisker Meadow</h3><div style="text-align:center;padding:2px 6px 8px">${CATF.replace('<svg ','<svg width="64" height="64" style="color:#f2a65a;width:72px;height:72px;display:block;margin:0 auto 6px" ')}<p style="margin:8px 0">Look after a meadow full of cats and find each one a loving home.</p><p style="margin:8px 0">No hurry, no way to lose. The meadow saves itself as you play.</p><p style="margin:14px 0 2px;font-weight:800" data-notr>${STUDIO} · ${YEAR}</p><p style="margin:0;opacity:.7" id="abVer">Version ${VERSION}</p></div>`); }
function closeModal(){""")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
