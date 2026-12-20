# v403: Grand Adoption Day is a permanent upgrade, so it sits in the shop's Upgrades section (hidden once owned)
P='whisker-meadow.html'
s=open(P,encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,old[:80]); s=s.replace(old,new)
rep("{id:'grand',lv:5,", "{id:'grand',lv:5,up:true,")
rep("  const cards=SHOP.filter(it=>!it.lv||W.level>=it.lv).map(it=>{ const avail=",
    "  const mk=it=>{ const avail=")
rep("!avail?(it.id==='laser'||it.id==='gate2'?'Owned':'Maxed')",
    "!avail?(it.id==='grand'&&!W.stat.grand?'Win 1 Adoption Day':it.id==='laser'||it.id==='gate2'?'Owned':'Maxed')")
rep("HAND_SVG.replace(/id=\"h(Scr|Aid)\"/g,'')}</svg>`:''}</div>`; }).join('');",
    "HAND_SVG.replace(/id=\"h(Scr|Aid)\"/g,'')}</svg>`:''}</div>`; };\n"
    "  const vis=SHOP.filter(it=>!it.lv||W.level>=it.lv), cards=vis.filter(it=>!it.up).map(mk).join(''), upItems=vis.filter(it=>it.up&&!(it.id==='grand'&&(W.stat.grand||!W.stat.gate2))).map(mk).join(''); /* permanent upgrades go with the tier upgrades */")
rep("${ups?`<h3 style=\"margin-top:18px\">Upgrades</h3><div class=\"grid\">${ups}</div>`:''}",
    "${ups||upItems?`<h3 style=\"margin-top:18px\">Upgrades</h3><div class=\"grid\">${upItems}${ups}</div>`:''}")
open(P,'w',encoding='utf-8').write(s); print('ok')
