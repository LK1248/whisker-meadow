"""v206: the quicker stroke from the first lesson carries on through the early game. Every cat's target stroke speed
is 35% higher for the first 10 minutes of play, then eases back to the normal calm pace by 20 minutes, so there is
no sudden slow-down right after the lesson."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("*TEMPO_K*(intro.c===c?INTRO_TEMPO:1); }\nconst INTRO_TEMPO=1.35; // first petting lesson: a livelier stroke than the calm default",
    "*TEMPO_K*(1+(EARLY_TEMPO-1)*(1-rPhase(600,1200))); }\nconst EARLY_TEMPO=1.35; // early game (lesson included): a livelier stroke, easing to the calm default from 10 to 20 min")
open(P, 'w', encoding='utf-8').write(s)
print('v206 applied')
