"""v346: at least 10 s of free play between any two lessons, tips or guided hints
(the belly and butt-tap tips and the first few hints used to skip the breather)."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("function teachOk(){ return W.time-PACE.end>=clamp(20/pace(),10,40); }",
    "function teachOk(){ return W.time-PACE.end>=clamp(20/pace(),10,40); }\nfunction lessonGap(){ return W.time-PACE.end>=10; } // never two lessons within 10 s: some free play in between")
rep("function bellyTipFree(){ return !SF.on&&","function bellyTipFree(){ return lessonGap()&&!SF.on&&")
rep("if(!W.stat.buttTip&&W.time>240&&!W.stat.butt&&W.tool==='hand'){","if(lessonGap()&&!W.stat.buttTip&&W.time>240&&!W.stat.butt&&W.tool==='hand'){")
rep("if(!teachOk()&&!['pet','find','roof','show0'].includes(h.id))continue;","if(!teachOk()&&!['pet','find','roof','show0'].includes(h.id))continue; if(!lessonGap())continue;")
p.write_text(s,encoding='utf-8'); print('patched v346 gap')
# petting lesson cards: in any wide window put them at the left and right edges, vertically centred,
# so the cat in the middle stays clear (they sat side by side at the top and covered half of Mochi)
s=p.read_text(encoding='utf-8')
A="body.demoOn #pips{top:calc(76px + min(300px,46vw)*.75 + env(safe-area-inset-top,0px))}"
rep(A,A+"@media (min-aspect-ratio:5/4){ #demo .dp{width:min(300px,23vw);top:calc(50% - min(300px,23vw)*.375)} #demo .bad{right:auto;left:calc(8px + env(safe-area-inset-left,0px));transform-origin:0 30%} #demo .good{left:auto;right:calc(8px + env(safe-area-inset-right,0px))} body.demoOn #pips{top:calc(62px + env(safe-area-inset-top,0px))} }"
  "@media (orientation:landscape) and (max-height:560px){ #demo .dp{width:min(230px,27vw);top:calc(56px + env(safe-area-inset-top,0px))} body.demoOn #pips{top:calc(58px + env(safe-area-inset-top,0px))} }")
p.write_text(s,encoding='utf-8'); print('patched v346 cards')
