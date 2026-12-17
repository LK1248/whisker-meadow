"""v393: champion bloodlines and bigger house icons.
- A kitten born to parents who won 1st or Platinum at a fair has a pedigree (one star per champion parent).
  Each star raises its fair ceiling by two fairs' worth and adds a little to its showing: a kitten of two champions
  can place 1st at its very first fair. The stars show next to its name on its tag.
- While picking a cat for a family, the little house icons are a bit bigger."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)
rep("""c.icon.scale.setScalar(0.42*far*(c.iconKind==='house'?(W.pickHome&&famWish(c)?1.45:1.25):1));""","""c.icon.scale.setScalar(0.42*far*(c.iconKind==='house'?(W.pickHome?(famWish(c)?1.65:1.45):1.25):1));""")
# pedigree at birth
rep("""parents:[a.id,b.id],mother:(a.sex==='f'?a:b).id,origin:'born',x:mid.x+rand(-.4,.4),z:mid.z+rand(-.4,.4),s:{aff:55,full:85,fun:75,groom:50,health:85,clean:90}});""",
"""parents:[a.id,b.id],mother:(a.sex==='f'?a:b).id,origin:'born',x:mid.x+rand(-.4,.4),z:mid.z+rand(-.4,.4),s:{aff:55,full:85,fun:75,groom:50,health:85,clean:90}}); k.ped=[a,b].filter(champ).length; /* champion bloodline */""")
rep("""function awTop(c,n){""","""function champ(c){ return Object.values(c.aw||{}).some(r=>r>=3); } /* won 1st or Platinum somewhere */
const PED_SVG='<svg viewBox="0 0 24 24" width="15" height="15" style="vertical-align:-1px;margin-left:1px"><path d="M12 2.5l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17l-5.9 3.3 1.3-6.5-4.9-4.5 6.6-.8z" fill="#ffcf3f" stroke="#c9902a" stroke-width="1.4" stroke-linejoin="round"/></svg>';
function awTop(c,n){""")
rep("""cap=RANK_CAP[Math.min(n,5)];""","""ped=c.ped||0, cap=RANK_CAP[Math.min(n+2*ped,5)]; /* a champion's kitten starts ahead */""")
rep("""const prev=aw[cat]??-1, q=val+""","""const prev=aw[cat]??-1, q=val+ped*5+""")
rep("""$('#tName').innerHTML=`${c.name}${c.age<1?' <small>kitten</small>':''}`;""","""$('#tName').innerHTML=`${c.name}${PED_SVG.repeat(c.ped||0)}${c.age<1?' <small>kitten</small>':''}`;""")
rep("""<h3 class="center" style="margin:4px 0 0">${c.name}</h3>${fairPips(c.fairs)}""","""<h3 class="center" style="margin:4px 0 0">${c.name}${PED_SVG.repeat(c.ped||0)}</h3>${fairPips(c.fairs)}""")
# save
rep("""fairs:c.fairs||0,aw:c.aw||{},plat:!!c.plat,""","""fairs:c.fairs||0,aw:c.aw||{},plat:!!c.plat,ped:c.ped||0,""")
rep("""aw:s.aw||{},plat:!!s.plat,""","""aw:s.aw||{},plat:!!s.plat,ped:s.ped||0,""")
open(p,'w',encoding='utf-8').write(s); print('ok')
s=open(p,encoding='utf-8').read()
rep("""if(prev<0&&q>=64)r=1; /* a well-kept newcomer can place 3rd */""","""if(prev<0&&q>=64)r=1+(q>=70?ped:0); /* a well-kept newcomer can place 3rd; a champion's kitten higher */""")
open(p,'w',encoding='utf-8').write(s); print('ok2')
s=open(p,encoding='utf-8').read()
# a small head start only: the care and the fairs do most of the work
rep("""cap=RANK_CAP[Math.min(n+2*ped,5)];""","""cap=RANK_CAP[Math.min(n+ped,5)];""")
rep("""q=val+ped*5+""","""q=val+ped*3+""")
rep("""r=1+(q>=70?ped:0);""","""r=1+(q>=70&&ped>=2?1:0);""")
open(p,'w',encoding='utf-8').write(s); print('ok3')
s=open(p,encoding='utf-8').read()
rep("""cap=RANK_CAP[Math.min(n+ped,5)];""","""cap=RANK_CAP[Math.min(n+Math.min(ped,1),5)];""")
rep("""r=1+(q>=70&&ped>=2?1:0);""","""r=1+(q>=70&&ped>=2&&n===0?1:0);""")
open(p,'w',encoding='utf-8').write(s); print('ok4')
