# v421: a calmed runaway picked up on its walk home stays in your hand where it is (it used to snap inside the fence); put down outside, it walks on home
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
a = "if(c.state==='path'&&c.pathEnd==='home'&&!c.leaving&&!c.away){ c.path=null; c.pathEnd=null; c.outside=false;"
assert s.count(a) == 1
s = s.replace(a, "if(c.state==='path'&&c.pathEnd==='home'&&!c.leaving&&!c.away){ c.path=null; c.pathEnd=null; if(!inB(c.g.position.x,c.g.position.z,0.3))c.carryOut=true; c.outside=false;")
io.open(P, 'w', encoding='utf-8').write(s)
