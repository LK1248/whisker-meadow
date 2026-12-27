# v479: cat card photos in the meadow, posed by character and always the same; friendships always mutual; stats window on the right
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
def line(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); i=s.index(a); j=s.index("\n",i); s=s[:i]+b+s[j:]
# --- one pairing for everything: strongest friendships first, each cat in one pair at most, so it always goes both ways
line("function oakPal(c){","""const DUO={t:-99,n:0};
function pairUp(){ DUO.t=W.time; DUO.n=W.cats.length; const L=W.cats.filter(c=>!c.leaving), Q=[]; for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){ const a=L[i], b=L[j], v=getBond(a,b)+(a.duoId===b.id&&b.duoId===a.id?15:0); if(v>=65)Q.push([v,a,b]); } /* a pair stays together through small ups and downs */
  Q.sort((x,y)=>y[0]-x[0]||x[1].id-y[1].id||x[2].id-y[2].id); for(const c of W.cats)c.duo=null; for(const [,a,b] of Q)if(!a.duo&&!b.duo){ a.duo=b; b.duo=a; } for(const c of W.cats)c.duoId=c.duo?c.duo.id:0; }
function oakPal(c){ if(W.time-DUO.t>2||W.time<DUO.t||W.cats.length!==DUO.n)pairUp(); const o=c.duo; return o&&!o.leaving&&W.cats.includes(o)?o:null; } /* the other half of a bonded pair: always mutual */""")
line("function cardPal(c){","function cardPal(c){ pairUp(); return oakPal(c); }")
rep("const [fr,bv]=bestFriend(c); f.mate=fr&&bv>=65&&homeNow(fr)","const fr=oakPal(c); f.mate=fr&&homeNow(fr)")
rep("arrivedAt:c.arrivedAt,love0:c.love0,","arrivedAt:c.arrivedAt,duo:c.duoId||0,love0:c.love0,")
rep("Object.assign(c,{id:s.id,","Object.assign(c,{id:s.id,duoId:s.duo||0,")
# --- the photos
rep("/* ---- the cat's card:",open('tools/meadowpic.js',encoding='utf-8').read()+"/* ---- the cat's card:")
rep("pic=portrait(c), pp=pal&&portrait(pal)","pic=catPhoto(c), pp=pal&&catPhoto(pal)")
# --- stats window on the right
rep("#tag{position:fixed;left:calc(10px + env(safe-area-inset-left,0px));","#tag{position:fixed;right:calc(10px + env(safe-area-inset-right,0px));")
rep("@keyframes tagIn{from{opacity:0;transform:translateX(-14px)}}","@keyframes tagIn{from{opacity:0;transform:translateX(14px)}}")
rep("/* one fixed place on the left:","/* one fixed place on the right:")
rep("window.__wm={","window.__wm={catPhoto,picPose,pairUp,")
if crlf: s=s.replace('\n','\r\n')
open(p,'w',encoding='utf-8',newline='').write(s); print('ok 479')
