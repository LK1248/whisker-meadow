"""v374: the catch-up bake-sale gift comes after 10 minutes of play (was 20)"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
a="const GIFT_T=1200; /* twice the typical time to the first bigger meadow (bot runs: ~10-12 min) */"
assert s.count(a)==1
s=s.replace(a,"const GIFT_T=600; /* 10 min: a stuck player won't wait longer than that */")
a="/* still on the first meadow after 20 min:"
assert s.count(a)==1
s=s.replace(a,"/* still on the first meadow after 10 min:")
open(p,'w',encoding='utf-8').write(s); print('patched v374')
