import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
o="m=c.state==='flop'?0.96*c.g.scale.x:"; assert s.count(o)==1
s=s.replace(o,"m=c.state==='flop'?0.96*c.g.scale.x:c.state==='nip'?0.8*c.g.scale.x:")
io.open(P,'w',encoding='utf-8',newline='').write(s)
