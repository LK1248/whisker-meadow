# v410: a treat gets a regular meow (the "mew" from v406 is gone from treats)
import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
old="  Snd.trill(c.age<1); spawnFx('h'"
assert s.count(old)==1
s=s.replace(old,"  Snd.meow(1,0.9,0,0,c.age<1); spawnFx('h'")
io.open(P,'w',encoding='utf-8').write(s); print('ok')
