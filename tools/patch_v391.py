"""v391: the 'tap the Brush' hint no longer comes back every time the game starts. Hints that were done are not saved,
so a player who already brushes got the hand over Brush on every launch, and its follow-up (stroke the scruffy cat)
closed at once because they had brushed before. Both now only show until the player has brushed 4 times."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:90]); s=s.replace(a,b)
rep("""{id:'brush',when:()=>LT()>100&&W.tool!=='brush'&&!!scruffiest(),""","""{id:'brush',when:()=>LT()>100&&W.tool!=='brush'&&(W.stat.brush||0)<4&&!!scruffiest(),""")
open(p,'w',encoding='utf-8').write(s); print('ok')
