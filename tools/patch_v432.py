# v432: a wordless hint on the jingle ball until the player has tapped one: ball -> running paws
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("  {id:'helper',when:()=>!paidN()", "  {id:'ballTap',when:()=>!W.stat.ballTaps&&W.tool==='hand'&&!!restBall()&&W.cats.some(c=>!c.outside&&c.away<=0&&!c.carried&&c.state!=='sleep'),at:()=>{ const b=restBall(); return b&&b.pos.clone().setY(0.2); },g:'tap',label:()=>hIco(IC.ball)+HARR+sized(PAWS_SVG,34,26),done:()=>W.stat.ballTaps>0}, /* the ball can be tapped, and the cats come running */\n  {id:'helper',when:()=>!paidN()")
rep("function toyBought(id){", "function restBall(){ const L=items.filter(i=>i.kind==='ball'&&!i.moving); return L.sort((a,b)=>dist2(a.pos,cam.target)-dist2(b.pos,cam.target))[0]; }\nfunction toyBought(id){")
rep("  else if(it.kind==='ball'){ if(it.tier>1)it.spin=7;", "  else if(it.kind==='ball'){ W.stat.ballTaps=(W.stat.ballTaps||0)+1; if(it.tier>1)it.spin=7;")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
