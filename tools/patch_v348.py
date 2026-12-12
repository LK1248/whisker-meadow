"""v348: the first boop is a real lesson. Until the player has booped a cat once, a cat only starts its
slow-blink stare when the boop lesson can start with it, and the lesson waits until the boop lands
(before, early stares only showed the small boop card and ended on their own after ~10 s).
Later stares keep today's behaviour."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("if(!W.stat.blinkBack&&!bt.c&&!bt.skipped&&!intro.c&&W.started&&!W.paused&&earlyDone())startBlinkTut(c);",
    "if(!W.stat.blinkBack&&!bt.c){ if(!intro.c&&W.started&&!W.paused)startBlinkTut(c); if(!bt.c){ c.gaze=0; c.blinkBackT=0; W.stat.gazes--; c.gazeT=6; } } /* the first boop is always the lesson: no stare that ends on its own */")
p.write_text(s,encoding='utf-8'); print('patched v348')
