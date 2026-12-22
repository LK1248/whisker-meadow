import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
old="why=${famWhy()}`); }"
assert s.count(old)==1
s=s.replace(old,"why=${famWhy()} nr=${W.cats.filter(c=>c.age>=1&&!c.forever).map(c=>c.name.slice(0,4)+':'+[hasKits(c)&&'kits',c.fleas&&'flea',c.away>0&&'away',c.outside&&'out',c.carried&&'carry',c.leaving&&'leave',c.s.aff<50&&'a'+Math.round(c.s.aff),c.s.health<55&&'h'+Math.round(c.s.health),W.time-c.arrivedAt<150&&'new'].filter(Boolean).join('+')||'OK').join(' ')}`); }")
io.open(P,'w',encoding='utf-8').write(s)
