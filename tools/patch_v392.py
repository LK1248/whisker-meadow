"""v392: show cats gain experience.
- Five ranks: Taking part, 3rd, 2nd, 1st, Platinum. Each cat remembers its best rank in every category.
- How high a cat can place is capped by how many fairs it has been to: fairs 1-2 at most 3rd, fair 3 at most 2nd,
  fairs 4-5 at most 1st, fair 6 onward Platinum. In a category it climbs one rank per visit if it is in good shape.
- 2nd fair: it tries something new. From the 4th fair on it brings home 2 awards: its specialty and a second one.
- Prizes scale with the rank (0.8x .. 4.5x) and with the fair level, which now rises every 5 fairs, so a player who
  only ever sends new cats still earns more over time.
- The cat's tag shows its ribbons and fair count. Picking a cat with 2+ fairs for adoption asks first: Adopt or Keep."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)

# ---- ranks and ribbons ----
rep("""const AW={list:[],at:0,wait:0,queued:false}, AW_GAP=45;""","""const AW={list:[],at:0,wait:0,queued:false}, AW_GAP=45;
const RANKS=['Taking part','3rd','2nd','1st','Platinum'], RANK_COL=['#ffb3c8','#e1a06a','#c9d3de','#ffcf3f','#e4ecff'], RANK_K=[0.8,1.3,2,3,4.5], RANK_CAP=[1,1,2,3,3,4];
function medalSVG(r,cls,sz){ const lbl=['\\u2665','3rd','2nd','1st','\\u2605'][r], pl=r===4, tail=r>=3?'#5b8def':r===0?'#ff8fb1':'#7fb6e8';
  return `<svg ${cls?`class="${cls}"`:''} viewBox="0 0 100 100" width="${sz}" height="${sz}"><path d="M34 52L20 96l16-8 10 12 8-40zM66 52l14 44-16-8-10 12-8-40z" fill="${pl?'#8a7cf0':tail}"/>${pl?'<circle cx="50" cy="38" r="35" fill="#fff" stroke="#b9a8ff" stroke-width="4" stroke-dasharray="7 5"/>':''}<circle cx="50" cy="38" r="30" fill="${RANK_COL[r]}" stroke="${pl?'#9d8cff':'rgba(0,0,0,.12)'}" stroke-width="4"/><text x="50" y="${r===0||pl?52:47}" text-anchor="middle" font-family="Fredoka,sans-serif" font-weight="700" font-size="${r===0||pl?34:26}" fill="${pl?'#7a68e6':r===0?'#e0457a':'#4a3426'}">${lbl}</text></svg>`; }
function awTop(c,n){ return Object.entries(c.aw||{}).sort((a,b)=>b[1]-a[1]).slice(0,n); }
function fairPips(n){ return `<span class="fpips">${'<i></i>'.repeat(Math.min(n,8))}${n>8?'<b>+'+(n-8)+'</b>':''}</span>`; } /* one dot per fair */""")

# ---- the results ----
rep("""  cats.sort((a,b)=>b[1]-a[1]); const cat=cats[0][0], val=cats[0][1], shiny=s.groom>=85, scruffy=burrCount(c)>0;
  const score=val*0.8+rand(0,28)-W.showTier*4+(s.groom-60)*0.35+(shiny?4:scruffy?-4:0); const place=score>=72?1:score>=55?2:3;
  const base=Math.round(25*(1+W.showTier*0.6)); const prize=Math.round([0,base*3,base*2,base*1.3][place]*(0.7+0.6*s.groom/100));
  if(place===1){ W.wins++; W.streak++; W.bestStreak=Math.max(W.bestStreak||0,W.streak); c.wins++; if(W.wins%2===0&&W.showTier<SHOWS.length-1)W.showTier++; } else W.streak=0;
  c.bestPlace=c.bestPlace?Math.min(c.bestPlace,place):place; W.ribbons++; W.money+=prize; W.earned+=prize; W.stat.showsBack++; s.groom=Math.max(20,s.groom-30); c.showCD=45; Snd.coin(); hud();
  AW.list.push({name:c.name,cat,place,prize,shiny,shot:fairShot(c,place)});""",
"""  cats.sort((a,b)=>b[1]-a[1]); const shiny=s.groom>=85, scruffy=burrCount(c)>0, aw=c.aw||(c.aw={}), n=c.fairs||0, cap=RANK_CAP[Math.min(n,5)];
  const el=cats.filter(x=>x[1]>=35); if(!el.length)el.push(cats[0]);
  const key=x=>{ const r=aw[x[0]]??-1; return (r>=cap?-60:0)+r*22+x[1]; }; /* its specialty first, unless it can't climb there yet */
  let prim=n===1?el.filter(x=>aw[x[0]]==null)[0]:null; prim=prim||el.slice().sort((a,b)=>key(b)-key(a))[0]; /* the 2nd fair: something new */
  const picks=[prim]; if(n>=3){ const rest=el.filter(x=>x!==prim); const sec=rest.filter(x=>aw[x[0]]==null)[0]||rest.sort((a,b)=>key(b)-key(a))[0]; if(sec)picks.push(sec); } /* seasoned cats bring home two */
  const base=Math.round(25*(1+W.showTier*0.6)), gk=0.7+0.6*s.groom/100;
  const res=picks.map(([cat,val])=>{ const prev=aw[cat]??-1, q=val+(shiny?6:scruffy?-10:0)+(s.groom-60)*0.2+rand(-6,6);
    let r=q>=46+9*(prev+1)?prev+1:Math.max(0,prev); if(q<40)r=0; r=Math.min(r,cap); aw[cat]=Math.max(prev,r);
    return {cat,rank:r,up:r>prev&&prev>=0,first:prev<0,prize:Math.round(base*RANK_K[r]*gk)}; });
  const top=Math.max(...res.map(a=>a.rank)), place=top>=3?1:top===2?2:3, prize=res.reduce((t,a)=>t+a.prize,0); c.fairs=n+1;
  if(top>=3){ W.wins++; W.streak++; W.bestStreak=Math.max(W.bestStreak||0,W.streak); c.wins++; } else W.streak=0;
  if(top>=1)c.bestPlace=c.bestPlace?Math.min(c.bestPlace,place):place; if(top===4)c.plat=true;
  W.ribbons+=res.length; W.money+=prize; W.earned+=prize; W.stat.showsBack++; if(W.stat.showsBack%5===0&&W.showTier<SHOWS.length-1)W.showTier++; /* bigger fairs, bigger prizes, for everyone */
  s.groom=Math.max(20,s.groom-30); c.showCD=45; Snd.coin(); hud();
  AW.list.push({name:c.name,cat:res[0].cat,place,rank:top,awards:res,fairs:c.fairs,prize,shiny,shot:fairShot(c,place)});""")

# ---- the results card ----
rep("""  if(L.length===1){ const a=L[0], shot=a.shot;
    openModal(`<div class="${shot?'fairpic':'center'}">${shot?`<img src="${shot}" alt="">`:''}${shot&&a.shiny?SHINE:''}${ribbonSVG(a.place,shot?'fb':'',shot?78:120)}</div>
    <h3 class="center" style="margin:0">${a.name}</h3><div class="center" style="font:600 19px var(--display);color:var(--pinkd)">${a.cat}</div><div class="prize">+$${a.prize}</div><button class="big" id="collect">Collect</button>`,true); }
  else { const tot=L.reduce((t,a)=>t+a.prize,0);
    openModal(`<div class="awards ${L.length>=3?'c3':''}">${L.map(a=>`<div class="aw">${a.shot?`<img src="${a.shot}" alt="">`:''}${ribbonSVG(a.place,'fb',46)}<b>${a.name}</b><span>${a.cat}</span><i>+$${a.prize}</i></div>`).join('')}</div>""",
"""  const rib=(a,cls,sz)=>a.awards?medalSVG(a.rank,cls,sz):ribbonSVG(a.place,cls,sz);
  const rows=(a,sz)=>a.awards?`<div class="awl">${a.awards.map(x=>`<div>${medalSVG(x.rank,'',sz)}<span>${x.cat}</span>${x.up?'<em>\\u25b2</em>':x.first?'<em class="nw">\\u2726</em>':''}</div>`).join('')}</div>${fairPips(a.fairs)}`:`<div class="center" style="font:600 19px var(--display);color:var(--pinkd)">${a.cat}</div>`;
  if(L.length===1){ const a=L[0], shot=a.shot;
    openModal(`<div class="${shot?'fairpic':'center'}">${shot?`<img src="${shot}" alt="">`:''}${shot&&a.shiny?SHINE:''}${rib(a,shot?'fb':'',shot?78:120)}</div>
    <h3 class="center" style="margin:0">${a.name}</h3>${rows(a,30)}<div class="prize">+$${a.prize}</div><button class="big" id="collect">Collect</button>`,true); }
  else { const tot=L.reduce((t,a)=>t+a.prize,0);
    openModal(`<div class="awards ${L.length>=3?'c3':''}">${L.map(a=>`<div class="aw">${a.shot?`<img src="${a.shot}" alt="">`:''}${rib(a,'fb',46)}<b>${a.name}</b>${a.awards?rows(a,20):`<span>${a.cat}</span>`}<i>+$${a.prize}</i></div>`).join('')}</div>""")
rep(""".awards .aw i{""",""".awl{display:flex;flex-direction:column;align-items:center;gap:2px;margin:2px 0}.awl div{display:flex;align-items:center;gap:5px;font:600 17px var(--display);color:var(--pinkd)}.awards .awl div{font-size:13px}.awl em{font-style:normal;color:#3fae5a;font-size:.85em}.awl em.nw{color:#f2a93b}
.fpips{display:flex;justify-content:center;gap:4px;margin:3px 0}.fpips i{width:8px;height:8px;border-radius:50%;background:#5b8def;opacity:.75}.fpips b{font:700 11px var(--display);color:#5b8def}
#tMed{display:flex;align-items:center;justify-content:center;gap:1px;margin-top:3px}#tMed svg{width:22px;height:22px}#tMed b{font:700 12px var(--display);color:#5b8def;margin-left:3px}
.awards .aw i{""")

# ---- the cat's tag: ribbons and fair count ----
rep("""  <div class="tbtns"><button id="tShow" hidden aria-label="Cat fair">""","""  <div id="tMed" hidden></div>
  <div class="tbtns"><button id="tShow" hidden aria-label="Cat fair">""")
rep("""  const ts=$('#tShow'); ts.hidden=!showReady(c);""","""  { const m=$('#tMed'), k=c.name+(c.fairs||0); if(m.dataset.k!==k){ m.dataset.k=k; m.hidden=!c.fairs; if(c.fairs)m.innerHTML=awTop(c,3).map(([,r])=>medalSVG(r,'',22)).join('')+`<b>\\u00d7${c.fairs}</b>`; } } /* ribbons won, fairs visited */
  const ts=$('#tShow'); ts.hidden=!showReady(c);""")
rep("""ts.innerHTML=fairBadge(c.bestPlace||0,46); }""","""ts.innerHTML=fairBadge(c.plat?4:c.bestPlace||0,46); }""")
rep("""function fairBadge(best,w){ const col=['#ff8fb1','#ffcf3f','#c9d3de','#e1a06a'][best]||'#ff8fb1', tail=best?'#5b8def':'#ff6f99';""","""function fairBadge(best,w){ const col=['#ff8fb1','#ffcf3f','#c9d3de','#e1a06a','#e4ecff'][best]||'#ff8fb1', tail=best===4?'#8a7cf0':best?'#5b8def':'#ff6f99';""")
rep("""ts.dataset.b!==String(c.bestPlace||0)){ ts.dataset.b=String(c.bestPlace||0);""","""ts.dataset.b!==String(c.plat?4:c.bestPlace||0)){ ts.dataset.b=String(c.plat?4:c.bestPlace||0);""")

# ---- adoption: a seasoned show cat asks first ----
rep("""  W.pickHome=false; f.state='walking'; f.cat=c; renderFamily('Saying hello…'); tag.c=null;""","""  if((c.fairs||0)>=2&&!champOk){ champAsk(c); return; }
  W.pickHome=false; f.state='walking'; f.cat=c; renderFamily('Saying hello…'); tag.c=null;""")
rep("""function pickForHome(c){""","""let champOk=false;
function champAsk(c){ const top=awTop(c,4); tagFor(c,6);
  openModal(`<div class="center champ">${top.map(([cat,r])=>`<div>${medalSVG(r,'',r>=3?64:48)}<span>${cat}</span></div>`).join('')}</div><h3 class="center" style="margin:4px 0 0">${c.name}</h3>${fairPips(c.fairs)}
  <p class="center sub" style="margin:4px 0 10px">Show cats win bigger prizes with every fair</p><div class="row2"><button id="chKeep">${STAY_SVG}<span>Keep</span></button><button id="chGo">${HOME_SVG}<span>Adopt</span></button></div>`);
  $('#chGo').onclick=()=>{ closeModal(); champOk=true; try{ pickForHome(c); } finally{ champOk=false; } };
  $('#chKeep').onclick=()=>{ closeModal(); c.forever=true; spawnFx('heart',c.g.position.clone().setY(0.9),5,0.3); floatWorld(c.g.position.clone().setY(1.3),'Forever home!'); Snd.chime(); if(W.pickHome&&!W.cats.some(readyHome)){ W.pickHome=false; renderFamily(); } }; }
function pickForHome(c){""")
rep(""".awards .aw i{""",""".champ{display:flex;justify-content:center;align-items:flex-end;gap:8px;flex-wrap:wrap}.champ div{display:flex;flex-direction:column;align-items:center;font:600 13px var(--display);color:var(--pinkd);max-width:84px}
.row2{display:flex;gap:10px}.row2 button{flex:1;display:flex;align-items:center;justify-content:center;gap:6px;font:700 19px var(--display)}.row2 svg{width:34px;height:34px}#chGo{background:var(--pink);color:#fff}
.awards .aw i{""")

# ---- save ----
rep("""wins:c.wins,bestPlace:c.bestPlace||0,""","""wins:c.wins,bestPlace:c.bestPlace||0,fairs:c.fairs||0,aw:c.aw||{},plat:!!c.plat,""")
rep("""wins:s.wins||0,bestPlace:s.bestPlace||0,""","""wins:s.wins||0,bestPlace:s.bestPlace||0,fairs:s.fairs||(s.bestPlace?1:0),aw:s.aw||{},plat:!!s.plat,""")

# ---- words ----
rep("""const I18N={""","""const I18N={"Taking part": ["השתתפות", "Participation", "Участие", "Partecipazione", "참가상", "参加賞"], "Platinum": ["פלטינה", "Platine", "Платина", "Platino", "플래티넘", "プラチナ"], "Keep": ["להשאיר", "Garder", "Оставить", "Tenere", "남기기", "残す"], "Adopt": ["לאימוץ", "Adopter", "Отдать", "Adottare", "입양", "里親へ"], "Forever home!": ["בית לתמיד!", "Chez soi pour toujours !", "Дом навсегда!", "Casa per sempre!", "영원한 집!", "ずっとの家!"], "Show cats win bigger prizes with every fair": ["חתולי תערוכה זוכים בפרסים גדולים יותר בכל יריד", "Les chats de concours gagnent plus à chaque foire", "С каждой ярмаркой призы у кошки больше", "I gatti da mostra vincono di più a ogni fiera", "쇼 고양이는 대회마다 더 큰 상을 받아요", "ショー猫は出るたびに賞が大きくなります"], """)
open(p,'w',encoding='utf-8').write(s); print('ok')
s=open(p,encoding='utf-8').read()
rep("""let r=q>=46+9*(prev+1)?prev+1:Math.max(0,prev); if(q<40)r=0;""","""let r=q>=46+9*(prev+1)?prev+1:Math.max(0,prev); if(prev<0&&q>=64)r=1; /* a well-kept newcomer can place 3rd */ if(q<40)r=0;""")
rep("""  const top=Math.max(...res.map(a=>a.rank)),""","""  res.sort((a,b)=>b.rank-a.rank); const top=res[0].rank,""")
open(p,'w',encoding='utf-8').write(s); print('ok2')
s=open(p,encoding='utf-8').read()
rep("""'<i></i>'.repeat(Math.min(n,8))""","""'<u></u>'.repeat(Math.min(n,8))""")
rep(""".fpips i{width:8px;height:8px;border-radius:50%;background:#5b8def;opacity:.75}""",""".fpips u{display:block;width:8px;height:8px;border-radius:50%;background:#5b8def;opacity:.75}""")
open(p,'w',encoding='utf-8').write(s); print('ok3')
s=open(p,encoding='utf-8').read()
rep("""return `<span class="fpips">${""","""return `<div class="fpips">${""")
rep("""'<b>+'+(n-8)+'</b>':''}</span>`; }""","""'<b>+'+(n-8)+'</b>':''}</div>`; }""")
open(p,'w',encoding='utf-8').write(s); print('ok4')
