"""v378: each good belly rub in a row shows one more heart, like butt taps: 1, 2, 3 ... up to 7"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
a="spawnFx('h',c.g.position.clone().setY(.8),2); if(W.time-(c.bellyT??-99)>BUTT_RESET)c.bellyN=0; c.bellyT=W.time;"
assert s.count(a)==1
s=s.replace(a,"if(W.time-(c.bellyT??-99)>BUTT_RESET)c.bellyN=0; c.bellyT=W.time; spawnFx('h',c.g.position.clone().setY(.8),Math.min(7,(c.bellyN||0)+1),.3); /* one more heart per rub, up to 7 */")
open(p,'w',encoding='utf-8').write(s); print('patched v378')
