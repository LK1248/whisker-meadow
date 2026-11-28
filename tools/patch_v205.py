"""v205: the first petting lesson asks for a quicker stroke: the cat's target stroke speed is 35% higher while the lesson
runs (the ghost hand, the ring band and the rating all follow it). Other cats and later petting are unchanged."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("  return 0.36*Math.pow(c.tempo/0.36,spread)*ext*TEMPO_K; }",
    "  return 0.36*Math.pow(c.tempo/0.36,spread)*ext*TEMPO_K*(intro.c===c?INTRO_TEMPO:1); }\n"
    "const INTRO_TEMPO=1.35; // first petting lesson: a livelier stroke than the calm default")
open(P, 'w', encoding='utf-8').write(s)
print('v205 applied')
