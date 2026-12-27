"""v483: every cat name in every language, by sound (tools/i18n_names.txt); French and Italian share our letters, so names keep their spelling there"""
import re,json
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
names=json.loads('['+re.search(r"const NAMES=\[(.*?)\]",s).group(1).replace("'",'"')+']')
rows=[l.split('|') for l in open('tools/i18n_names.txt',encoding='utf-8').read().split('\n') if l]
assert all(len(r)==5 and all(r) for r in rows); assert [r[0] for r in rows if r[0] not in names]==[] and set(names)=={r[0] for r in rows} and len(rows)==len(names)
for c in range(1,5): 
    v=[r[c] for r in rows]; assert len(set(v))==len(v),[x for x in v if v.count(x)>1]
i=s.index('const I18N={')+len('const I18N='); d,e=json.JSONDecoder().raw_decode(s[i:])
d['Lilac\u200b']=d['Lilac']; d['Blossom\u200b']=d['Blossom']; d['Blossom\u200b collar']=None
for n,he,ru,ko,ja in rows: d.pop(n,None)
d={k:v for k,v in d.items() if v}
d['{0} + {1}']=['{0} + {1}']*6; d.setdefault('{0} & {1}',['{0} ו{1}','{0} et {1}','{0} и {1}','{0} e {1}','{0}와 {1}','{0}と{1}'])
s=s[:i]+json.dumps(d,ensure_ascii=False)+s[i+e:]
tab='|'.join(','.join(r) for r in rows)
rep('const T=(()=>{ const id=s=>s;','''/* cat names by sound: name, Hebrew, Russian, Korean, Japanese. French and Italian use our letters, so a name keeps its spelling there */
const NAME_TR=new Map(`'''+tab+'''`.split('|').map(r=>{ const [n,he,ru,ko,ja]=r.split(','); return [n,{he,fr:n,ru,it:n,ko,ja}[LANG]||n]; }));
/* Korean endings depend on whether the word before them ends in a consonant */
const koEnd=(t,g)=>t.replace(/\\{(\\d)\\}(가|는|를|와)?(?![가-힣])/g,(m,i,p)=>{ const w=g(i); if(!p)return w; const c=w.charCodeAt(w.length-1)-0xac00, b=c>=0&&c<11172&&c%28>0; return w+(b?{가:'이',는:'은',를:'을',와:'과'}[p]:p); }).replace(/\\{(\\d)\\}/g,(_,i)=>g(i));
const T=(()=>{ const id=s=>s;''')
rep("let v=exact.get(core);","let v=exact.get(core); if(v===undefined)v=NAME_TR.get(core); if(v===undefined){ const q=/^(\\S+) (\\d+)$/.exec(core); if(q&&NAME_TR.has(q[1]))v=NAME_TR.get(q[1])+' '+q[2]; }")
rep("v=t.replace(/\\{(\\d)\\}/g,(_,i)=>tr(mm.groups['g'+i])); break;","const g=i=>tr(mm.groups['g'+i]); v=LANG==='ko'?koEnd(t,g):t.replace(/\\{(\\d)\\}/g,(_,i)=>g(i)); break;")
rep("return b+({solid:'',","return b+({solid:b==='Lilac'?'\\u200b':'' /* the coat, not the cat called Lilac */,")
rep("{id:'blossom',name:'Blossom',","{id:'blossom',name:'Blossom\\u200b',")
rep("<h3><span data-notr>${c.name}</span>","<h3><span>${c.name}</span>"); rep("<b data-notr>${pal.name}</b>","<b>${pal.name}</b>")
rep("<em data-notr>${c.name}</em>","<em>${c.name}</em>"); rep("<b data-notr>${c.name}</b>","<b>${c.name}</b>")
rep("window.__wm={","window.__wm={T,NAME_TR,NAMES,LINES,LANG,")
# a pair's card carries both names, everywhere cards are listed
rep("function openWall(){","/* a pair moves in together: both names on the card (older cards look for the partner saved next to them) */\nfunction whoLives(hm){ if(hm.who)return hm.who; if(hm.pair)return hm.name; const i=W.homes.indexOf(hm), o=[W.homes[i+1],W.homes[i-1]].find(h=>h&&h.pair&&h.noCard&&h.fam===hm.fam); return i>=0&&o?hm.name+' and '+o.name:hm.name; }\nfunction openWall(){")
rep('alt="${o.hm.name} at home"><b>${o.hm.name}</b>','alt="${whoLives(o.hm)} at home"><b>${whoLives(o.hm)}</b>')
rep('alt="${hm.name} at home">`:\'<img alt="">\'}<b>${hm.name}</b>','alt="${whoLives(hm)} at home">`:\'<img alt="">\'}<b>${whoLives(hm)}</b>')
rep('alt="${hm.name} in a new home">','alt="${whoLives(hm)} in a new home">'); rep("${hm.who||hm.name}!","${whoLives(hm)}!")
rep("<h3><span>${c.name}</span>","<h3${T(c.name).length>9?' class=\"long\"':''}><span>${c.name}</span>")
rep(".cWho h3{padding-right:38px}",".cWho h3{padding-right:38px}.cWho h3.long{font-size:20px!important}")
rep("window.__wm={T,","window.__wm={openWall,openCard,whoLives,T,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s); print('ok 483',len(rows),'names')
