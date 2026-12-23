# v435: the jingle ball hint brings the ball into view
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
for old, new in [("if(h.earn&&!camUser()&&(!s.ok", "if((h.earn||h.see)&&!camUser()&&(!s.ok"), ("{id:'ballTap',when:", "{id:'ballTap',see:true,when:")]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
