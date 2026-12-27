p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("c.head.scale.setScalar((1+0.28*(1-a))*(B&&B.round||1)); }",
"c.head.scale.setScalar((1+0.28*(1-a))*headFit(B)); }\n/* big breeds have big bodies, not big heads: every grown cat's head comes out within a few percent of an ordinary cat's */\nfunction headFit(B){ return !B?1:Math.min(B.round||1,1.04/Math.max(1,B.size)*(B.round?1.04:1)); }")
rep("add(e,G.cone,dark,[0,0.25,0],[0.03,0.1,0.025],'head')","add(e,G.cone,dark,[0,0.2,0],[0.03,0.1,0.025],'head')") # ear tufts sit on the tips, not above them
open(p,'w',encoding='utf-8',newline='').write(s)
