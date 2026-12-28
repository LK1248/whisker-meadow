"""v494: calicos are nearly always female, and don't get the masculine names"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("function uniqueName(){ const here=new Set(W.cats.map(c=>c.name)); const fresh=NAMES.filter(","const BOYISH=new Set(['Basil','Chip','Hopper','Huckleberry','Jasper','Nacho','Pip','Ziggy']); /* the few names that sound like a boy's */\nfunction uniqueName(calico){ const here=new Set(W.cats.map(c=>c.name)), list=calico?NAMES.filter(n=>!BOYISH.has(n)):NAMES; const fresh=list.filter(")
rep("back=NAMES.filter(n=>!here.has(n)); const n=fresh.length?pick(fresh):back.length?pick(back):pick(NAMES)+","back=list.filter(n=>!here.has(n)); const n=fresh.length?pick(fresh):back.length?pick(back):pick(list)+")
rep("  const cat={id:++catId,name:o.name||uniqueName(),sex:o.sex||pick(['f','m']),","  const cali=o.coat.pattern==='calico'&&!BREEDS[o.coat.base], sex=o.sex||(cali?(Math.random()<0.02?'m':'f'):pick(['f','m'])); /* a male calico is a rarity */\n  const cat={id:++catId,name:o.name||uniqueName(cali&&sex==='f'),sex,")
rep("window.__wm={","window.__wm={uniqueName,BOYISH,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
