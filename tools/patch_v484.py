"""v484: treehouse taps call cats like cat trees do; the rest of the text in all six languages (tools/i18n_v484.txt)"""
import re,json,os
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# the treehouse is wide and has nine places: call from as far beyond its edge as a cat tree does, and let a few be on their way at once
rep("function treeTap(it){ if(weather.raining&&it.kind!=='oak'||perchFree(it)<0||W.cats.some(c=>c.state==='walk'&&c.after==='perch'&&c.afterData===it))return null;","function treeTap(it){ const oak=it.kind==='oak', going=W.cats.filter(c=>c.state==='walk'&&c.after==='perch'&&c.afterData===it).length; if(weather.raining&&!oak||perchFree(it)<0||going>=(oak?Math.min(3,it.occ.slice(0,9).filter(o=>!o).length):1))return null;")
rep("&&!(c.petT>0&&handOn(c))&&dist2(c.g.position,it.pos)<7).sort((a,b)=>dist2(a.g.position,it.pos)-dist2(b.g.position,it.pos))[0]; if(!c)return null;\n  const [x,z]=perchStand(c,it); if(!c.perchGo)return null;","&&!(c.petT>0&&handOn(c))&&dist2(c.g.position,it.pos)<(oak?18:7)).sort((a,b)=>dist2(a.g.position,it.pos)-dist2(b.g.position,it.pos)).slice(0,5).find(c=>{ go=perchStand(c,it); return !!c.perchGo; }); if(!c)return null; /* the nearest one with a free way up */\n  const [x,z]=go;")
rep("  const ok=['idle','walk','sit','watch','groom','flop','pondwatch'], c=W.cats.filter(c=>c.age>0.2&&!c.carried&&c.away<=0","  let go=null; const ok=['idle','walk','sit','watch','groom','flop','pondwatch'], c=W.cats.filter(c=>c.age>0.2&&!c.carried&&c.away<=0")
rep("window.__wm={","window.__wm={pickAt,useItem,REC,")
# adoptions: the camera goes along for the first five only
rep("Snd.chime(); cam.focus=c; cam.focusT=4; }\nfunction familyLeave","Snd.chime(); if(W.homes.length<5){ cam.focus=c; cam.focusT=4; } else if(cam.focus===c||f.cats.includes(cam.focus))cam.focus=null; /* seen it five times: the view stays where the player has it */ }\nfunction familyLeave")
# "a · b · c · 1/2": split at the last " · "
rep(".replace(/\\{(\\d)\\}/g,'(?<g$1>[\\\\s\\\\S]+?)')",".replace(/\\{(\\d)\\}( · )?/g,(m,i,t)=>'(?<g'+i+'>[\\\\s\\\\S]+'+(t?')'+t:'?)'))")
a=s.index('const I18N={')+len('const I18N='); d,n=json.JSONDecoder().raw_decode(s[a:]); add={}
for ln in open('tools/i18n_v484.txt',encoding='utf-8').read().splitlines():
    q=ln.split('|'); assert len(q)==7,(len(q),ln);
    if q[0] in d: print('already there:',q[0]); continue
    want=sorted(re.findall(r'\{\d\}',q[0]))
    for v in q[1:]: assert v and sorted(re.findall(r'\{\d\}',v))==want,(q[0],v)
    add[q[0]]=[v.replace('·','・').replace(' ・ ','・') if j==5 else v for j,v in enumerate(q[1:])]
add['{0} · {1}']=['{0} · {1}']*5+['{0}・{1}']
out={'{0} · {1}':add.pop('{0} · {1}')}; out.update(d); out.update(add); s=s[:a]+json.dumps(out,ensure_ascii=False)+s[a+n:] # the general rule first, so it wins over a + b and a & b
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s); print('ok 484')
